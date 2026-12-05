#!/usr/bin/env python3
"""The Router's Alibi — make.fun bounty entry.

Writes one funny line, spoken by a WiFi router, to /output/entry.txt:
the excuse it gives for dropping the connection at the worst moment.
"""

LINE = (
    "I dropped you mid-interview because even I couldn't sit through "
    "you calling yourself a team player one more time."
)


def main():
    line = LINE.strip()
    if not line or line.isspace() or len(line) > 140:
        raise SystemExit(
            f"entry line must be 1-140 non-blank characters, got {len(line)}"
        )
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
