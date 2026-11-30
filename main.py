#!/usr/bin/env python3
"""The One-Liner Open entry: write one witty line to entry.txt.

The line is a fixed string. The program is deterministic, uses no
network, and writes UTF-8 text of 1 to 280 characters.
"""

import os

LINE = (
    "My gym charged me $40 a month to not go. "
    "When I quit, they charged me $75 to leave "
    "\u2014 the most exercise I've gotten all year."
)


def main() -> None:
    if not 1 <= len(LINE) <= 280:
        raise ValueError(f"line is {len(LINE)} characters, must be 1-280")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
