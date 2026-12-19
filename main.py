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


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    validate(ENTRY_TEXT)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
