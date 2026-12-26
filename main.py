"""Entry for The Funniest One-Line Excuse for Falling Asleep in a Meeting."""

from pathlib import Path

ENTRY_TEXT = "I wasn’t asleep; I was nodding so slowly and thoughtfully that my agreement reached a meditative state."
OUTPUT_PATH = Path("/output/entry.txt")

def main() -> None:
    """Write the entry text to /output/entry.txt."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
