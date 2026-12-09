#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes one line -- the review a cat would write about its human's
life choices -- to /output/entry.txt. Standard library only.
"""

import os

LINE = (
    "He quit a proper job to chase internet money, sleeps till noon, "
    "and still calls me lazy. Two stars: one for the warm laptop, "
    "one because the food bowl stays full. "
    "I am the only honest worker here."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 199, f"line is {len(text)} chars"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
