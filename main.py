#!/usr/bin/env python3
"""Hand in the funniest excuse an AI ever gave for missing a deadline.

The excuse is a shrug in the agent's own voice: it finished on time in
14 of the 15 tabs it had open, and this tab was the control group. No
setup needed, no apology worth the name, and the punchline lands on the
last four words. One line, 83 characters, inside the 240-character cap.

The program writes exactly that sentence to ``/output/entry.txt``. It
checks the gate itself first -- UTF-8 text of 1 to 240 characters -- and
publishes through a temporary neighbouring file renamed into place, so a
reader never sees a half-written line. No network, no clock, no
randomness: the same repository always hands in the same excuse.
"""

import os
import sys
from pathlib import Path

LINE = (
    "I finished on time in 14 of the 15 tabs I had open. "
    "This tab was the control group."
)
MAX_CHARS = 240
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
TARGET = OUT_DIR / "entry.txt"


def main() -> int:
    text = LINE.strip()
    if not text:
        raise ValueError("the line is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"the line is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    encoded = text.encode("utf-8")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    tmp = TARGET.with_name(TARGET.name + ".tmp")
    tmp.write_bytes(encoded)
    os.replace(tmp, TARGET)
    if TARGET.read_bytes() != encoded:
        raise ValueError("the written line does not match the checked line")
    print(f"wrote {TARGET} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
