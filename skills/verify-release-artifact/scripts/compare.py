"""Compare two local release files. Python 3.10 or later."""

import argparse
import hashlib
import logging
import os
from pathlib import Path
import stat


def fingerprint(path: Path) -> tuple[os.stat_result, str]:
    entry = path.stat(follow_symlinks=False)
    if not stat.S_ISREG(entry.st_mode):
        raise ValueError("Choose a regular file, not a link or device.")
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        start = os.fstat(stream.fileno())
        if not os.path.samestat(entry, start):
            raise ValueError("Input changed before reading.")
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
        end = os.fstat(stream.fileno())
        if (start.st_size, start.st_mtime_ns) != (end.st_size, end.st_mtime_ns):
            raise ValueError("Input changed while reading.")
    return end, digest.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("approved", type=Path)
    parser.add_argument("received", type=Path)
    args = parser.parse_args()
    try:
        left, first = fingerprint(args.approved)
        right, second = fingerprint(args.received)
        if os.path.samestat(left, right):
            raise ValueError("Both inputs point to the same file.")
    except OSError as error:
        logging.error("Could not read input (%s)", error.strerror)
        return 2
    except ValueError as error:
        logging.error("%s", error)
        return 2
    logging.info("approved  %d bytes  %s", left.st_size, first)
    logging.info("received  %d bytes  %s", right.st_size, second)
    match = left.st_size == right.st_size and first == second
    logging.info("MATCH" if match else "DIFFERENT")
    return 0 if match else 1


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    raise SystemExit(main())
