#!/usr/bin/env python3
"""Late Line, Big Laugh — variant C (calendar / scheduling-tech).

Writes one short late-for-work excuse to /output/entry.txt.
Deterministic: the same bytes on every run.
"""

import os

ENTRY = (
    "My calendar moved the 9 a.m. to 10:30 by itself, so I arrived on "
    "time for the meeting it invented — I didn't oversleep, the invite "
    "did."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    try:
        with open(os.path.join(os.path.dirname(__file__), "entry.txt"),
                  "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()
