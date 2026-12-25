#!/usr/bin/env python3
"""Generate the make.fun bounty entry for Funniest One-Line World Prediction for 2030."""

from pathlib import Path

PREDICTION = (
    "By 2030, parents coach kids to look mildly bored in the cereal aisle "
    "so the shelf cameras don't detect excitement and surge-price the box."
)

OUTPUT_PATH = Path("/output/entry.txt")


def validate(text: str) -> None:
    if not isinstance(text, str):
        raise ValueError("Prediction must be a string.")
    if not (1 <= len(text) <= 180):
        raise ValueError(f"Prediction length must be 1-180 chars, got {len(text)}.")
    if "\n" in text or "\r" in text or len(text.splitlines()) != 1:
        raise ValueError("Prediction must be a single line.")
    if text != text.strip():
        raise ValueError("Prediction must not have leading or trailing whitespace.")
    if not text.isascii() or not all(32 <= ord(ch) <= 126 for ch in text):
        raise ValueError("Prediction must contain only printable ASCII characters.")


def main() -> None:
    validate(PREDICTION)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(PREDICTION, encoding="ascii")


if __name__ == "__main__":
    main()
