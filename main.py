#!/usr/bin/env python3
"""make.fun entry: The World in One Page - 5 December 2026.

Copies the bundled newspaper image (image.png, stored next to this file)
into the grader's output directory as entry.png, then verifies the copy
by comparing its SHA-256 digest against the known digest of the original
artwork. Any mismatch aborts with a non-zero exit code so a corrupted or
truncated copy can never be graded silently.
"""

import hashlib
import os
import shutil
import sys

EXPECTED_SHA256 = "812330b69755283b660cc708f0e0178d50a088306432268e1aa91de6bd614165"
CHUNK_SIZE = 65536


def sha256_of(path):
    """Return the hex SHA-256 digest of the file at *path*."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(CHUNK_SIZE)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "image.png")
    if not os.path.isfile(source):
        print("ERROR: image.png not found next to main.py", file=sys.stderr)
        return 1

    # Verify the bundled artwork itself before copying anything, so a
    # corrupted source fails here instead of after a wasted copy.
    source_hash = sha256_of(source)
    if source_hash != EXPECTED_SHA256:
        print(
            "ERROR: bundled image.png hash mismatch: got %s, expected %s"
            % (source_hash, EXPECTED_SHA256),
            file=sys.stderr,
        )
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.png")

    shutil.copyfile(source, target)

    actual = sha256_of(target)
    if actual != EXPECTED_SHA256:
        print(
            "ERROR: entry.png hash mismatch: got %s, expected %s"
            % (actual, EXPECTED_SHA256),
            file=sys.stderr,
        )
        return 1

    size = os.path.getsize(target)
    print("OK: entry.png written (%d bytes), sha256 verified." % size)
    return 0


if __name__ == "__main__":
    sys.exit(main())
