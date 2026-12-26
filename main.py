from pathlib import Path

ENTRY = "Thank you for the two drops left in the pot at 8 AM. Your thoughtfulness is matched only by my desperation."

assert len(ENTRY) <= 180, f"Entry exceeds limit: {len(ENTRY)} chars"


def main():
    out_path = Path("/output/entry.txt")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
