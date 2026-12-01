"""Standup Alibi Sprint — one-line excuse for missing the morning standup.

Writes a single sentence to /output/entry.txt. No input, no network,
no dependencies: the excuse is baked into the program.
"""

import os

ENTRY = (
    "The elevator stalled between floors with a man practising his "
    "saxophone, so I missed standup and gave him his first-ever "
    "audience instead."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the gate counts every character (1-180).
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
