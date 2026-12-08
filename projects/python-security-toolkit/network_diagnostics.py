"""Resolve one hostname and test TCP connectivity to explicitly selected ports."""

from __future__ import annotations

import argparse
import socket
import sys


def parse_ports(value: str) -> list[int]:
    try:
        ports = [int(part.strip()) for part in value.split(",")]
    except ValueError as error:
        raise argparse.ArgumentTypeError("ports must be comma-separated integers") from error

    if not ports or any(port < 1 or port > 65535 for port in ports):
        raise argparse.ArgumentTypeError("each port must be between 1 and 65535")
    if len(ports) > 10:
        raise argparse.ArgumentTypeError("specify no more than 10 ports")
    return list(dict.fromkeys(ports))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("host", help="Hostname or IP address to check")
    parser.add_argument(
        "--ports",
        type=parse_ports,
        default=[],
        help="Optional comma-separated list of up to 10 TCP ports",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=2.0,
        help="Connection timeout in seconds (default: 2; maximum: 10)",
    )
    args = parser.parse_args()

    if args.timeout <= 0 or args.timeout > 10:
        parser.error("--timeout must be greater than 0 and no more than 10 seconds")

    try:
        results = socket.getaddrinfo(args.host, None, type=socket.SOCK_STREAM)
    except socket.gaierror as error:
        print(f"DNS lookup failed for {args.host}: {error}", file=sys.stderr)
        return 2

    addresses = sorted({result[4][0] for result in results})
    print(f"Host: {args.host}")
    print("Resolved addresses:")
    for address in addresses:
        print(f"  {address}")

    if not args.ports:
        print("No TCP checks requested.")
        return 0

    for port in args.ports:
        reachable = False
        last_error = ""
        for address in addresses:
            family = socket.AF_INET6 if ":" in address else socket.AF_INET
            try:
                with socket.socket(family, socket.SOCK_STREAM) as connection:
                    connection.settimeout(args.timeout)
                    connection.connect((address, port, 0, 0) if family == socket.AF_INET6 else (address, port))
                reachable = True
                break
            except OSError as error:
                last_error = str(error)

        status = "reachable" if reachable else f"not reachable ({last_error})"
        print(f"TCP/{port}: {status}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

