[CmdletBinding()]
param(
    [Parameter()]
    [ValidateNotNullOrEmpty()]
    [string]$OutputPath
)

$ErrorActionPreference = 'SilentlyContinue'
$capturedAt = Get-Date
$since = $capturedAt.AddHours(-24)

$os = Get-CimInstance -ClassName Win32_OperatingSystem
$firewall = @()
try {
    $firewall = @(Get-NetFirewallProfile | Select-Object Name, Enabled, DefaultInboundAction, DefaultOutboundAction)
} catch {
    $firewall = @(@{ Error = $_.Exception.Message })
}

$defender = $null
try {
    if (Get-Command Get-MpComputerStatus -ErrorAction SilentlyContinue) {
        $status = Get-MpComputerStatus
        $defender = [ordered]@{
            Available = $true
            AntivirusEnabled = $status.AntivirusEnabled
            RealTimeProtectionEnabled = $status.RealTimeProtectionEnabled
            AntispywareEnabled = $status.AntispywareEnabled
            AntivirusSignatureLastUpdated = $status.AntivirusSignatureLastUpdated
        }
    } else {
        $defender = [ordered]@{ Available = $false; Note = 'Defender status cmdlet is unavailable.' }
    }
} catch {
    $defender = [ordered]@{ Available = $false; Error = $_.Exception.Message }
}

$localUsers = @()
try {
    $localUsers = @(Get-LocalUser | Where-Object Enabled | Select-Object Name, Enabled, LastLogon)
} catch {
    $localUsers = @(@{ Error = 'Could not enumerate local users.' })
}

$administrators = @()
try {
    $administrators = @(Get-LocalGroupMember -Group 'Administrators' |
        Select-Object Name, ObjectClass, PrincipalSource)
} catch {
    $administrators = @(@{ Error = 'Could not enumerate local administrators.' })
}

$logonEvents = @()
$eventLogNote = $null
try {
    $logonEvents = @(Get-WinEvent -FilterHashtable @{
        LogName = 'Security'
        Id = @(4624, 4625)
        StartTime = $since
    } -MaxEvents 50 | ForEach-Object {
        [ordered]@{
            TimeCreated = $_.TimeCreated
            Id = $_.Id
            RecordId = $_.RecordId
            Message = ($_.Message -replace '\r?\n', ' ')
        }
    })
} catch {
    $eventLogNote = 'Security events could not be read. Try an elevated PowerShell session.'
}

$report = [ordered]@{
    CapturedAt = $capturedAt
    ComputerName = $env:COMPUTERNAME
    Windows = [ordered]@{
        Caption = $os.Caption
        Version = $os.Version
        BuildNumber = $os.BuildNumber
    }
    FirewallProfiles = $firewall
    Defender = $defender
    EnabledLocalUsers = $localUsers
    LocalAdministrators = $administrators
    RecentLogonEvents = $logonEvents
    EventLogNote = $eventLogNote
    Scope = 'Read-only snapshot of selected local settings; not a compliance or forensic assessment.'
}

if ($OutputPath) {
    $fullPath = [System.IO.Path]::GetFullPath($OutputPath)
    $parent = Split-Path -Parent $fullPath
    if ($parent -and -not (Test-Path -LiteralPath $parent)) {
        New-Item -ItemType Directory -Force -Path $parent | Out-Null
    }
    $report | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath $fullPath -Encoding UTF8
    Write-Output "Audit snapshot saved to $fullPath"
} else {
    $report | ConvertTo-Json -Depth 6
}
