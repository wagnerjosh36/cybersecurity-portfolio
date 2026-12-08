"""Print basic local OS, runtime, and network-interface information."""

from __future__ import annotations

import platform
import socket
import sys


def main() -> int:
    print("Local System Inventory")
    print(f"Hostname: {socket.gethostname()}")
    print(f"Platform: {platform.platform()}")
    print(f"Python: {sys.version.split()[0]}")

    try:
        addresses = socket.getaddrinfo(socket.gethostname(), None)
    except socket.gaierror as error:
        print(f"Address lookup failed: {error}")
        return 1

    unique_addresses = sorted({entry[4][0] for entry in addresses})
    print("Resolved local addresses:")
    for address in unique_addresses:
        print(f"  {address}")

    print("\nNote: review this output for sensitive device details before sharing.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
