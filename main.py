#!/usr/bin/env python3
"""Write the expired-session one-liner to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Your session has expired — please log in again, retype all 40 fields, "
    "and reattach the file you finally squeezed under 2 MB."
)
MAX_CHARS = 199
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be exactly one line")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
