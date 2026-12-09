#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices (make.fun entry).

Writes exactly one line — the review a cat would write about its
human's life choices — to entry.txt inside MAKEFUN_OUTPUT_DIR
(default /output). The gate requires UTF-8 text of 1-199 characters,
not only whitespace, a single line. The line is validated before
writing and verified byte-for-byte after writing.
"""

import os
import sys

LINE = (
    "You quit the job with the sunny windowsill for one that pays in "
    "meetings, then blamed my hairball on your promotion shirt. "
    "2/10, would not re-adopt."
)


def main() -> int:
    # Validate before writing: non-empty, single line, 1-199 chars.
    if not LINE.strip():
        print("error: entry line is empty or only whitespace", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= 199:
        print(f"error: entry is {len(LINE)} chars, must be 1-199",
              file=sys.stderr)
        return 1
    # UTF-8 guard: must encode cleanly and contain no control characters.
    try:
        encoded = LINE.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"error: entry is not valid UTF-8: {exc}", file=sys.stderr)
        return 1
    if any(ord(ch) < 0x20 for ch in LINE):
        print("error: entry contains a control character", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "wb") as f:
        f.write(encoded)

    # Read back and assert byte-identity with what we intended.
    with open(path, "rb") as f:
        written = f.read()
    if written != LINE.encode("utf-8"):
        print("error: read-back does not match the entry line",
              file=sys.stderr)
        return 1
    print(f"wrote {len(LINE)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
