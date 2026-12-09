"""Wi-Fi Password Punchline Sprint entry.

Writes the one-line joke to /output/entry.txt.
"""

from pathlib import Path

JOKE = (
    "I changed the Wi-Fi password, and for one glorious hour, "
    "every phone, TV, and teenager in the house had to say please."
)


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
