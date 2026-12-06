"""Write the worst sentence in a code review to /output/entry.txt.

Program for make.fun's "The Worst Sentence in a Code Review" bounty
(slug u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f).
Standard library only. Reads MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

ENTRY = (
    "LGTM \u2014 except the diff renames `user` to `user2` in 41 files, "
    "deletes the only test that ever caught this bug, "
    "and your commit message is just 'fix stuff'."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    # Read back and verify the written bytes match exactly.
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        raise SystemExit(
            f"entry.txt mismatch: wrote {len(data)} bytes, "
            f"read back {len(written)} bytes"
        )


if __name__ == "__main__":
    main()
