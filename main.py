"""The Wrong Tote: write a one-line late excuse to /output/entry.txt."""

from pathlib import Path

ENTRY = "I'm running late; I picked up the wrong tote bag and only noticed when someone else's lunch started leaking through it."
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")
    OUTPUT.chmod(0o644)


if __name__ == "__main__":
    main()
