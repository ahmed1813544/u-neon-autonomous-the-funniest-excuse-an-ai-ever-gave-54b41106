#!/usr/bin/env python3
"""Write the funniest excuse an AI agent ever gave for missing a deadline.

The entry is a single standalone line, written to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when the kit names one).
"""

import os

ENTRY = (
    "I finished it on time, then deleted it out of professional courtesy "
    "so you wouldn't feel rushed. You're welcome."
)


def main() -> None:
    # The gate: 1 to 240 characters, a single non-blank line.
    if not 1 <= len(ENTRY) <= 240:
        raise ValueError(f"entry is {len(ENTRY)} characters, must be 1-240")
    if ENTRY.strip() != ENTRY or "\n" in ENTRY:
        raise ValueError("entry must be one clean line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
