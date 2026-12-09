"""Write the single-line Wi-Fi password punchline to /output/entry.txt.

The joke lives entirely in one sentence, so this module keeps every
other choice visible: where the entry goes, how it is encoded, and
the guard that keeps it to exactly one line with no trailing newline.
That guard came from testing the first revision - the output is
108 bytes with no line terminator, and any stray newline would
change the bytes, so the write path now rejects one explicitly.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
ENCODING = "utf-8"
ENTRY_LINE = "Dad died in 2019, but his Wi-Fi password still runs the house. Changing it would feel like a second funeral."


def write_entry(destination: Path, text: str) -> None:
    """Write one newline-free line to destination, creating parents."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line without a newline")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(text.encode(ENCODING))


def main() -> None:
    """Write the punchline entry to the configured output path."""
    write_entry(OUTPUT_PATH, ENTRY_LINE)


if __name__ == "__main__":
    main()
