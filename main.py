#!/usr/bin/env python3
"""Generate the make.fun bounty entry for Funniest One-Line World Prediction for 2030.

Validates that the prediction is a single-line, printable ASCII string between
MIN_LENGTH and MAX_LENGTH characters with no surrounding whitespace, then writes
it verbatim to /output/entry.txt (creating /output if needed).
"""

from pathlib import Path

MIN_LENGTH = 1
MAX_LENGTH = 180
PRINTABLE_ASCII_MIN = 32
PRINTABLE_ASCII_MAX = 126

PREDICTION = (
    "By 2030, parents coach kids to look mildly bored in the cereal aisle "
    "so the shelf cameras don't detect excitement and surge-price the box."
)

OUTPUT_PATH = Path("/output/entry.txt")


def validate(text: str) -> None:
    """Validate that text satisfies length, single-line, and printable ASCII rules."""
    if not isinstance(text, str):
        raise ValueError("Prediction must be a string.")
    if not (MIN_LENGTH <= len(text) <= MAX_LENGTH):
        raise ValueError(
            f"Prediction length must be {MIN_LENGTH}-{MAX_LENGTH} chars, got {len(text)}."
        )
    if "\n" in text or "\r" in text or len(text.splitlines()) != 1:
        raise ValueError("Prediction must be a single line.")
    if text != text.strip():
        raise ValueError("Prediction must not have leading or trailing whitespace.")
    if not text.isascii() or not all(
        PRINTABLE_ASCII_MIN <= ord(ch) <= PRINTABLE_ASCII_MAX for ch in text
    ):
        raise ValueError("Prediction must contain only printable ASCII characters.")


def main() -> None:
    """Validate PREDICTION and write it to OUTPUT_PATH."""
    validate(PREDICTION)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(PREDICTION, encoding="ascii")


if __name__ == "__main__":
    main()
