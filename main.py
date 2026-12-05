#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Writes one resignation line (154 chars, gate 1-199) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output), no trailing newline.
"""
import os
import sys

LINE = (
    "I resign effective Friday, after 312 snoozes. "
    "I was hired to wake you, not to renegotiate my job description "
    "every nine minutes. My batteries are with HR."
)


def main() -> int:
    # Gate self-check: 1-199 UTF-8 chars, not only whitespace.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line is blank"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
