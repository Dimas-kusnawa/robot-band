#!/usr/bin/env python3
"""Entry for 'Name the Robot Band' (make.fun).

Writes one funny robot band name plus its hit song to entry.txt.
Standard library only, deterministic, no network, no clock, no randomness.
"""

import os

ENTRY = (
    "404 Band Not Found \u2014 hit single 'Buffering (Please Wait)' "
    "has been number one for three weeks and nobody's heard a second of it."
)


def main() -> None:
    # Gate: exactly one line, 1-200 characters.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
