# Cybersecurity & IT Portfolio

A collection of practical projects and guided lab notes covering Python tooling, Windows and Linux administration, network analysis, vulnerability assessment, security monitoring, digital forensics, and incident response.

> Coursework and training labs are identified as such. Results are from isolated or explicitly authorized environments; they are not evidence of production security work.

## Featured work

| Area | What this repository shows |
| --- | --- |
| Python security tooling | File hashing, DNS/TCP connectivity diagnostics, and local system inventory |
| Windows administration | Read-only host posture collection for firewall, Defender, local accounts, and recent security events |
| Security operations | Lab notes covering OpenVAS, Snort, OSSIM, host hardening, log analysis, and incident response |
| Digital forensics | Forensic imaging, chain of custody, Autopsy recovery, and memory-analysis lab notes |
| Hands-on training | Hack The Box Cap machine, completed in an authorized training environment |

## Projects

### Python Security Toolkit

A small, dependency-free set of command-line utilities for routine host and network checks.

- [Project guide](projects/python-security-toolkit/README.md)
- [File integrity hashing](projects/python-security-toolkit/hash_file.py)
- [Network diagnostics](projects/python-security-toolkit/network_diagnostics.py)
- [System inventory](projects/python-security-toolkit/system_inventory.py)

### Windows Host Audit

A PowerShell script that collects a local security posture snapshot without changing system settings. It reports firewall profile state, Microsoft Defender status when available, enabled local accounts, local administrators, and recent 4624/4625 Security events when permissions allow.

- [Project guide and limitations](projects/windows-host-audit/README.md)
- [Script](projects/windows-host-audit/host_audit.ps1)

### Lab Notes

Summaries of selected guided labs. Each note records the objective, tools, learning, and limitations; vendor lab environments and versions can differ.

- [Coursework lab index](writeups/coursework-labs/README.md)
- [Hack The Box Cap writeup](writeups/hack-the-box-cap/README.md)

## Skills and tools practiced

**Systems:** Windows 11, Linux (Parrot OS), virtualization, PowerShell, Bash  
**Networking:** TCP/IP, DNS, Nmap, Wireshark, OpenVPN  
**Security tools:** OpenVAS, Snort, OSSIM, Autopsy  
**Workflow:** Python, Git, GitHub, Visual Studio Code, technical documentation

## Safety and responsible use

- Run the utilities only on systems and networks you own or have permission to assess.
- The Python network diagnostic tool performs DNS lookups and TCP connection checks only; it does not scan port ranges.
- The Windows audit script reads local configuration and event data. Some event-log queries may require an elevated PowerShell session.
- Do not commit real hostnames, IP addresses, usernames, event logs, captures, credentials, flags, or other sensitive lab artifacts.
- Lab notes describe learning outcomes and omit proprietary course content and answer keys.

## Repository map

    projects/
      python-security-toolkit/
      windows-host-audit/
    writeups/
      coursework-labs/
      hack-the-box-cap/
    docs/

For current professional details, use the account profile associated with this repository.
