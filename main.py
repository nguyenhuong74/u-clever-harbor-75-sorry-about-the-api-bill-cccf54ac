"""Write a one-line 4am apology for a burned API budget.

The gate requires UTF-8 text in /output/entry.txt, 1-140 characters
including the trailing newline, not only whitespace. The brief also
requires 20 words or fewer, so validate() enforces both limits.
"""

import os

LINE = (
    "Sorry, 4am update: I debugged one comma 12,000 times, "
    "spent the month's API budget, and the comma won."
)


def validate(text):
    """Raise ValueError if text would fail the entry gate or brief."""
    if not text.strip():
        raise ValueError("entry must not be blank or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text + "\n") > 140:
        raise ValueError("entry exceeds 140 characters including newline")
    if len(text.split()) > 20:
        raise ValueError("entry exceeds 20 words")
    # Ensure the text round-trips as UTF-8 before it is written.
    text.encode("utf-8")


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
