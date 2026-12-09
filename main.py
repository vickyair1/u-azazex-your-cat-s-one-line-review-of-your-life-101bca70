"""Your Cat's One-Line Review of Your Life Choices entry.

Writes the entry's single cat-review line to /output/entry.txt.
The line is 138 characters (inside the 1-199 gate).
"""

import os

REVIEW = (
    "You keep saying 'after this project' like it's a place. "
    "I've slept on your warm laptop through three years of projects. "
    "We never go there."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
