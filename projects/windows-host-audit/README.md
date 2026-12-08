# Windows Host Audit

A read-only PowerShell snapshot of selected Windows security settings and recent Security logon events. Designed as a learning and troubleshooting aid for a Windows 10/11 lab workstation.

## Run

Open PowerShell. For a more complete event-log view, use Run as administrator; otherwise the event query may be denied.

    .\host_audit.ps1
    .\host_audit.ps1 -OutputPath .\host-audit.json

The default output is a formatted console summary. When -OutputPath is supplied, the script writes JSON to that path. Treat the output as sensitive because it can include host and account names.

## What it collects

- Computer name and Windows version
- Windows Defender status when the Defender module is present
- Windows Firewall state for each available profile
- Enabled local accounts
- Members of the local Administrators group
- A limited set of Security events 4624 (successful logon) and 4625 (failed logon) from the last 24 hours, if readable

## Limitations

- Windows edition, policy, permissions, and Defender availability affect results.
- Event ID 4624 includes expected service and computer-account activity; investigate context before drawing conclusions.
- This is a snapshot, not continuous monitoring, a compliance assessment, or a forensic collection.
- The script does not change accounts, firewall rules, Defender settings, or logs.
- Review and redact output before sharing. Do not commit real audit output to a public repository.
