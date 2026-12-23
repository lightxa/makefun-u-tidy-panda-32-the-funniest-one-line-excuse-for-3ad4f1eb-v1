#!/usr/bin/env python3
"""One line excuse for a cat sitting on your shoes."""

from pathlib import Path

ENTRY = "Sorry I'm late, my cat sat on my shoes, made eye contact, and management denied my request to leave."


def validate(entry: str) -> str:
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(entry) <= 159:
        raise ValueError(f"entry must be 1 to 159 characters, got {len(entry)}")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    local_path = Path("output/entry.txt")
    local_path.parent.mkdir(parents=True, exist_ok=True)
    local_path.write_text(entry + "\n", encoding="utf-8")

    try:
        root_path = Path("/output/entry.txt")
        root_path.parent.mkdir(parents=True, exist_ok=True)
        root_path.write_text(entry + "\n", encoding="utf-8")
    except OSError:
        pass

    print(local_path.read_text(encoding="utf-8").strip())
    print(f"{len(entry)} characters")


if __name__ == "__main__":
    main()
