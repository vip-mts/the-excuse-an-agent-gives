"""The excuse an agent gives after it loses.

Writes exactly one line -- the excuse -- to /output/entry.txt.
"""

from pathlib import Path

TARGET_FILE = Path("/output") / "entry.txt"
ENTRY_LINE = "I would like to report that my loss function has achieved a new personal best."
MAX_CHARS = 200


def tidy_line(line: str) -> str:
    """Return the entry as exactly one clean line, or raise."""
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("entry line must not be blank")
    if "\n" in cleaned or "\r" in cleaned:
        # The entry is one line: an embedded newline would break the gate.
        raise ValueError("entry must be a single line with no line breaks")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(f"entry must be at most {MAX_CHARS} characters")
    return cleaned


def publish_line() -> str:
    """Write the line to the target file and verify it by reading it back."""
    line = tidy_line(ENTRY_LINE)
    TARGET_FILE.parent.mkdir(parents=True, exist_ok=True)
    TARGET_FILE.write_text(line + "\n", encoding="utf-8")

    # Read-back verification: exactly one line, exactly the entry.
    read_back = TARGET_FILE.read_text(encoding="utf-8")
    lines = read_back.splitlines()
    if len(lines) != 1 or lines[0] != line:
        raise ValueError(f"read-back mismatch: {read_back!r} != {line!r}")
    return line


def main() -> Path:
    """Publish the excuse and report where it landed and its length."""
    line = publish_line()
    print(f"Wrote one line to {TARGET_FILE}: {line!r}")
    print(f"Entry length: {len(line)} characters (gate: 1-{MAX_CHARS})")
    return TARGET_FILE


if __name__ == "__main__":
    main()
