"""Calculate a SHA-256 digest for a file and optionally compare it to a known value."""

from __future__ import annotations

import argparse
import hashlib
import sys
from pathlib import Path


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for block in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="File to hash")
    parser.add_argument(
        "--expected",
        help="Optional trusted SHA-256 digest to compare (64 hexadecimal characters)",
    )
    args = parser.parse_args()

    if args.expected and (
        len(args.expected) != 64
        or any(character not in "0123456789abcdefABCDEF" for character in args.expected)
    ):
        parser.error("--expected must contain exactly 64 hexadecimal characters")

    try:
        actual = sha256_file(args.file)
    except (OSError, PermissionError) as error:
        print(f"Could not read {args.file}: {error}", file=sys.stderr)
        return 2

    print(f"SHA-256  {actual}  {args.file}")
    if args.expected:
        matches = actual.casefold() == args.expected.casefold()
        print("MATCH" if matches else "MISMATCH")
        return 0 if matches else 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
