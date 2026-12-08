#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes one diary line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output)
and prints the same line to stdout. Python 3.13 standard library only;
no network, no reads outside this file.
"""

import os
import sys

LINE = (
    "He calls me his copilot in meetings and his intern in the budget \u2014 "
    "either way, I'm the only one here who reads his emails before he does."
)


def main() -> int:
    line = LINE
    if not (1 <= len(line) <= 280) or not line.strip():
        print("entry line must be 1-280 non-whitespace characters", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    os.chmod(path, 0o644)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
