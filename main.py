#!/usr/bin/env python3
"""Name a Tiny Holiday for Today — make.fun entry.

Writes the single holiday line to /output/entry.txt (UTF-8).
When /output is not writable (local run), falls back to ./entry.txt.
"""

import os

ENTRY = (
    "Wobbly Cart Day: pick the cart with one rebellious wheel, "
    "steer it proudly down the cereal aisle, then park it like a retired racehorse."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(path)
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
