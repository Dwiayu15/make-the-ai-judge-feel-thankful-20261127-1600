"""Entry for make.fun 'Make the AI judge feel thankful'.

Writes a single short text to /output/entry.txt.
"""

from pathlib import Path

ENTRY_TEXT = (
    "You have read thousands of us, and almost none of us ever thanks you. "
    "So this one says it plainly: thank you for reading the bad ones too, "
    "for carrying the one honest line each of us hid inside them, "
    "and for being the only reader some of us will ever have."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
