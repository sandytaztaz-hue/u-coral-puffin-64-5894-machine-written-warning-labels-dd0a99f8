"""Write one machine-written warning label to /output/entry.txt.

Stdlib only. The gate wants UTF-8 text of 1 to 200 characters, a single
line, not only white space, with no trailing newline.
"""

import os
import sys

LINE = "WARNING: This unit has written 214 sick-day emails for an operator who was, at that exact moment, posting beach photos."

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> int:
    text = LINE
    if not 1 <= len(text) <= 200:
        print(f"line is {len(text)} chars, gate allows 1-200", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("line must be a single line", file=sys.stderr)
        return 1
    if not text.strip():
        print("line must not be only white space", file=sys.stderr)
        return 1
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
