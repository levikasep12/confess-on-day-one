"""Write one honest excuse for missing a deadline.

The excuse is a fixed, deterministic line inside the competition gate
(1 to 280 characters of UTF-8 text). It is written to
/output/entry.txt, the path the competition harness reads, creating
the directory first so the program never depends on the current
working directory.
"""

from pathlib import Path

LINE = (
    "I underestimated it by a day, then spent two more days too "
    "embarrassed to tell you, so the honest delay is three days; "
    "it's nearly done now, and next time I'll confess on day one."
)


def check(line: str) -> str:
    """Fail loudly rather than emit a line outside the gate."""
    if not 1 <= len(line) <= 280 or "\n" in line or not line.strip():
        raise ValueError("line must be 1-280 characters on one line")
    return line


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(check(LINE) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
