#!/usr/bin/env python3
"""Produce the funniest single-line excuse for a missed deadline.

The program writes one sentence to /output/entry.txt (or to
$OUTPUT_DIR/entry.txt if that variable is set). The sentence is 103
characters long, comfortably within the gate's 1-140 character range,
and the program relies only on the Python standard library.
"""

import os

EXCUSE = (
    "I was three sentences from done when the hotel Wi-Fi charged me "
    "$14.95 to watch the upload fail at 99%."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
