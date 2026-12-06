#!/usr/bin/env python3
"""Emit the worst sentence in a code review for the make.fun bounty.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output),
then reads it back to confirm the bytes on disk are exactly the entry.
"""

import os

SENTENCE = "LGTM \u2014 except the diff renames `user` to `user2` in 41 files, deletes the only test that ever caught this bug, and your commit message is just 'fix stuff'."


def main():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    payload = SENTENCE.encode("utf-8")
    with open(target, "wb") as handle:
        handle.write(payload)
    with open(target, "rb") as handle:
        on_disk = handle.read()
    if on_disk != payload:
        raise SystemExit("entry.txt does not match the entry text")


if __name__ == "__main__":
    main()
