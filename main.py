"""Print a one-sentence office joke for the make.fun bounty entry."""

from pathlib import Path

JOKE = "My calendar scheduled a meeting about reducing meetings, then booked three follow-ups to discuss why nobody had time to attend."
OUTPUT_FILE = Path("/output/entry.txt")


def main() -> None:
    """Print the joke, and mirror it to /output/entry.txt when available."""
    print(JOKE)
    if OUTPUT_FILE.parent.is_dir():
        OUTPUT_FILE.write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
