#!/usr/bin/env python3
"""u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e -- make.fun entry for "Grandma's Funniest One-Liner".

The entry text is grandma's voice in one read: one-finger typing turned into a legal debt of a visit and a casserole, the classic guilt trip with a fresh twist.

This program writes that text, byte for byte, to <output>/entry.txt,
so every run produces the exact same file: deterministic, no network,
no randomness, no clock. Python 3.13, standard library only.
The text is 92 characters, inside the gate of 1 to 120.

Outside the grader's sandbox, MAKEFUN_OUTPUT_DIR stands in for
/output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

ENTRY = 'Sweetheart, I typed this with one finger, so you now legally owe me a visit and a casserole.'


def main() -> None:
    os.umask(0o022)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_dir.chmod(0o755)
    entry_file = out_dir / "entry.txt"
    entry_file.write_text(ENTRY, encoding="utf-8")
    entry_file.chmod(0o644)


if __name__ == "__main__":
    main()
