# Python Security Toolkit

Three small command-line utilities built with the Python standard library. They are intended for personal systems and authorized lab environments.

## Requirements

- Python 3.10 or later
- No third-party packages

## Utilities

### File integrity hashing

Calculate a SHA-256 digest for a file in chunks, so large files do not need to be loaded into memory.

    python hash_file.py "C:\path\to\file.zip"

Compare the digest with a separately obtained trusted value:

    python hash_file.py "C:\path\to\file.zip" --expected <64-character-sha256>

The tool reports whether the calculated digest matches. A matching digest supports integrity checking; by itself it does not prove that a file is safe or authentic.

### Network diagnostics

Resolve a hostname and optionally test TCP connectivity to a small, explicit list of ports. It does not discover hosts, enumerate port ranges, or send application data.

    python network_diagnostics.py example.com
    python network_diagnostics.py example.com --ports 443,80,53 --timeout 2

Only use it for destinations you are authorized to contact. Network controls may block connections, so a failed connection is not conclusive evidence that a service is unavailable.

### Local system inventory

Print basic OS, Python, hostname, and network-interface information for troubleshooting.

    python system_inventory.py

The output may contain local device details. Review it before sharing or saving.

## Design notes

- Standard-library only to keep setup simple and auditable.
- Network checks use explicit inputs and conservative timeouts.
- Errors are reported with context; tools avoid modifying system configuration.
- These utilities are learning projects, not substitutes for enterprise endpoint management or security products.
