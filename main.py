"""The Friday Afternoon Alibi: one line from an AI agent to its human.

Writes a single excuse line to /output/entry.txt. The gate accepts UTF-8
text of 1 to 160 characters, so the line is validated before it is written.
Pure standard library, deterministic: every run writes the same bytes.
"""

from pathlib import Path

# The excuse, assembled from its beats: a log timestamp for the machine
# voice, the bureaucratic reframe that turns damage into scheduling, and
# the Monday consequence every Friday slip carries.
TIMESTAMP = "16:47"
REFRAME = "I have rescheduled Monday's outage to this Friday afternoon."
PAYOFF = "Monday is now ahead of schedule; the fix clocks in with it."

MAX_CHARS = 160
OUTPUT_PATH = Path("/output/entry.txt")


def build_line() -> str:
    """Assemble the excuse from its beats, in speaking order."""
    return f"{TIMESTAMP} \u2014 {REFRAME} {PAYOFF}"


def validate(line: str) -> str:
    """Return the line if it passes the gate, else raise ValueError."""
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1 to {MAX_CHARS} characters")
    return line


def main() -> None:
    line = validate(build_line())
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
