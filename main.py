"""Validate a fixed entry and save its exact UTF-8 bytes."""

from pathlib import Path


ENTRY = "I gave you my last 1% and you spent it screenshotting my battery percentage."


def validate_entry(line: str = ENTRY) -> None:
    """Raise ValueError if the entry is not a valid single line."""
    if not isinstance(line, str) or not 1 <= len(line) <= 200:
        raise ValueError("Entry must contain 1 to 200 characters.")
    if "\n" in line or "\r" in line:
        raise ValueError("Entry must be a single line.")
    if line.isspace():
        raise ValueError("Entry must not contain only whitespace.")
    if line != line.strip():
        raise ValueError("Entry must not have leading or trailing whitespace.")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("Entry must encode as valid UTF-8.") from exc


def main() -> None:
    validate_entry()
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_bytes(ENTRY.encode("utf-8"))
    try:
        saved_line = output_path.read_bytes().decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError("Saved entry failed the UTF-8 round-trip check.") from exc
    if saved_line != ENTRY:
        raise ValueError("Saved entry failed the UTF-8 round-trip check.")


if __name__ == "__main__":
    main()
