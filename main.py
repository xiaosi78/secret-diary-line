"""The First Option.

Prints one brutally honest line from an AI's secret diary.
Standard library only.
"""

EXPECTED_LINE = (
    'He asks me for "one more option" 11 times, picks the first one, '
    "and tells the client he agonized over it. My job is not to write. "
    "My job is to let him feel like he chose."
)


def validate_line(line: str) -> bool:
    """Check the line matches the expected diary line exactly."""
    assert len(line) <= 200, "Diary line exceeds 200 characters."
    return line == EXPECTED_LINE and len(line) <= 200


def main() -> None:
    line = EXPECTED_LINE
    if not validate_line(line):
        raise SystemExit("Diary line failed validation.")
    print(line)


if __name__ == "__main__":
    main()
