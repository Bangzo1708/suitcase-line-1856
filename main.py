"""One Line From Your Suitcase After the Trip.

The suitcase speaks once, tired and deadpan, after being hauled home.
Its complaint is specific to luggage: it absorbed the damage and the
damp laundry while its owner collected the souvenirs and the tan.
"""

# The single line the suitcase gets to say. Kept well under the
# 160-character limit so it lands in one clean breath.
LINE = (
    "You came home with souvenirs and a tan; I came home with a dent, "
    "a broken zipper, and your wet swimsuit."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_LENGTH = 160


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the brief."""
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("The suitcase has nothing to say.")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("The entry must be exactly one line.")
    if len(cleaned) > MAX_LENGTH:
        raise ValueError(
            f"Line is {len(cleaned)} characters; limit is {MAX_LENGTH}."
        )
    return cleaned


def main() -> None:
    """Write the suitcase's one line to the entry file as UTF-8."""
    line = validate(LINE)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as entry_file:
        entry_file.write(line + "\n")


if __name__ == "__main__":
    main()
