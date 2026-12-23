"""The washing machine excuses eating one sock."""

from pathlib import Path

ENTRY = "I didn't eat your sock; it eloped with the fitted sheet and left no forwarding address."
LIMIT = 160


def validate(entry: str) -> None:
    if "\n" in entry or "\r" in entry:
        raise ValueError("Entry must be exactly one line.")
    if not entry.strip():
        raise ValueError("Entry must not be whitespace only.")
    if len(entry) > LIMIT:
        raise ValueError(f"Entry is {len(entry)} characters; limit is {LIMIT}.")
    entry.encode("utf-8")


def main() -> None:
    validate(ENTRY)
    try:
        target = Path("/output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        target = Path(__file__).resolve().parent / "output" / "entry.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {target}")


if __name__ == "__main__":
    main()
