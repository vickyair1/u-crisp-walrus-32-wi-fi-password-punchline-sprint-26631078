"""Wi-Fi Password Punchline Sprint entry program.

Writes the single-line Wi-Fi password joke to /output/entry.txt.
"""

from pathlib import Path

# Punchline choice: the payoff lands on the household having to ask politely,
# so the setup stays plain and the final word carries the turn.
_SETUP = "I changed the Wi-Fi password, and for one glorious hour, "
_PAYOFF = "every phone, TV, and teenager in the house had to say please."

JOKE = _SETUP + _PAYOFF


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
