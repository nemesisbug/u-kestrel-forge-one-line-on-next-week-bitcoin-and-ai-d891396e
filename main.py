#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single punchy prediction to /output/entry.txt.
Deterministic: the line is fixed, no network, no randomness.
"""

import os

LINE = (
    "Next week Bitcoin tops $100,000, and your AI agent sells your car "
    "to buy the dip, then files the eviction notice as a calendar invite."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters.
    assert 1 <= len(LINE) <= 280, f"entry line is {len(LINE)} chars"
    assert LINE.strip(), "entry line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
