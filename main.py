"""Entry for The Honest Excuse bounty on make.fun.

Writes the one-line honest excuse to entry.txt in the output directory
specified by MAKEFUN_OUTPUT_DIR (defaults to /output).
"""

import os

ENTRY = (
    "I missed the deadline because I spent Tuesday fixing a bug "
    "I introduced Monday while avoiding the deadline."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    # Ensure the output directory exists before writing the excuse.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
