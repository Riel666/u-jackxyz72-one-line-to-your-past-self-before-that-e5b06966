#!/usr/bin/env python3
"""Write one line to your past self before that trade to /output/entry.txt.

The line is written exactly as given: one line, inside the competition gate
of 1-280 characters. Python 3, standard library only, no network.
"""

import os

TEXT = "Don't ape your rent into that coin at $0.48 at 2:47 a.m. — by Tuesday it's $0.04, and the only thing that pumped was your heart rate."

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(TEXT) <= 280, len(TEXT)
    assert TEXT == TEXT.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
