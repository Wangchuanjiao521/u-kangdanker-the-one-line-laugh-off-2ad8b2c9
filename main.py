from pathlib import Path

ENTRY = 'My wallet and my sleep schedule are both down bad, but only one of them keeps refreshing itself hoping for a different result.'


def main() -> None:
    """Write the one-line joke to the entry file."""
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
