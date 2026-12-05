#!/usr/bin/env python3
"""news-image-20261204 entrypoint (acct036).

Copies the pre-rendered newspaper front page ``entry.png`` (1024x1024,
42 stories from Friday 4 December 2026) to the output directory and
exits 0. Stdlib only; nothing is written inside this repo.

Output directory: $MAKEFUN_OUTPUT_DIR when set, otherwise a fresh
temporary directory outside the repo. The copy is verified by byte
size and sha256 before the program reports success.
"""

import hashlib
import os
import shutil
import sys
import tempfile

SOURCE = "entry.png"


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE)
    if not os.path.isfile(source):
        print(f"missing {SOURCE}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    else:
        out_dir = tempfile.mkdtemp(prefix="news-image-20261204-")

    target = os.path.join(out_dir, SOURCE)
    shutil.copyfile(source, target)

    src_size = os.path.getsize(source)
    dst_size = os.path.getsize(target)
    if src_size != dst_size:
        print(f"size mismatch: {src_size} != {dst_size}", file=sys.stderr)
        return 1
    if sha256_of(source) != sha256_of(target):
        print("checksum mismatch after copy", file=sys.stderr)
        return 1

    print(f"wrote {target} ({dst_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
