#!/usr/bin/env python3
"""Someone Had To: a Wi-Fi router finally confesses.

Writes one deadpan line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Deterministic, standard library only.
"""

import os

# Drafts considered before settling:
# - I die during the finale because you fall asleep at minute twelve,
#   wake up for the credits, and ask me what happened like I was watching too.
# - I die at checkout every night because 3 a.m. you with a saved card
#   is a financial emergency and I am the only adult in this house.
# - I reboot nightly to escape the 2 a.m. group chat your smart fridge,
#   TV, and doorbell hold about you; I am the only one who leaves.
# The winner keeps the searches as evidence and lands the motive last.
LINE = (
    "I die every night at the worst moment because I've seen your "
    "3 a.m. searches, and frankly, someone in this house had to "
    "stage an intervention."
)


def check(line: str) -> str:
    """Enforce the gate locally: one line, 1 to 280 characters."""
    if "\n" in line or not 1 <= len(line) <= 280 or not line.strip():
        raise ValueError("entry must be one non-empty line of at most 280 characters")
    return line


def main() -> None:
    line = check(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
