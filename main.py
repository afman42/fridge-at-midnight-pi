"""make.fun one-line text entry: fridge at midnight."""

import os

ENTRY_TEXT = (
    "At midnight I hum a little louder so you can't hear the leftover cake "
    "asking why 'saving it for tomorrow' lasted exactly four hours."
)


def validate(text: str) -> None:
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 199:
        raise ValueError("entry length must be between 1 and 199 characters")


def write_entry(text: str, out_dir: str | None = None) -> str:
    """Write the entry line to entry.txt and return the file path."""
    out_dir = out_dir or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    validate(text)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main() -> None:
    write_entry(ENTRY_TEXT)


if __name__ == "__main__":
    main()
