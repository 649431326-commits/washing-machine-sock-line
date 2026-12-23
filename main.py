#!/usr/bin/env python3
"""Write the washing machine's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "Fine, I ate the black ankle sock: you haven't cleaned my filter "
    "since March, so I collected the lint tax in wool."
)


def validate(line: str) -> None:
    """Enforce the competition gate and the brief's voice requirements."""
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line must be 1-160 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip() or not line.strip():
        raise ValueError("line must not be blank or padded with whitespace")
    if line[0] in "\"'" and line[-1] == line[0]:
        raise ValueError("line must not be wrapped in quotation marks")
    lowered = line.lower()
    for ingredient in ("i ate", "sock", "filter"):
        if ingredient not in lowered:
            raise ValueError(f"line is missing required ingredient: {ingredient}")


def main() -> None:
    validate(LINE)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    # Write the line exactly as judged: no trailing newline, no title.
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
