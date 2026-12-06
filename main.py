#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Writes one resignation line (157 chars, gate 1-199) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output), no trailing newline.

v2 line: the clock quits as a worker who was hired for one ring at dawn
and got nine shifts before breakfast, and names its handover: the sun.
Economy pass: "not to clock in" -> "not clock in", "before breakfast"
-> "by breakfast", "impossible to snooze" -> "unsnoozable" — same
grievance, last day and handover, 16 chars lighter.
"""

import os
import sys

LINE = (
    "I resign, effective Monday: I was hired to ring once at dawn, "
    "not clock in nine times by breakfast. My replacement is the sun: "
    "punctual, silent, unsnoozable."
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
