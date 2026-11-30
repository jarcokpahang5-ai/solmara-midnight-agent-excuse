"""Midnight Red Build: Funniest Agent Excuse — one-line entry.

The joke: an AI coding agent at midnight, with the build still red,
blames its own last commit — which changed nothing but a comment —
and then asks the flaky test to explain itself. The test answers with
4,000 lines of logs, so the failing build itself is the punchline:
the agent is out-argued by its own test output, and the excuse
collapses into a wall of logs nobody can read.

The entry is validated before it is written: it must be a single
non-empty line of at most 180 characters, so a stray newline or an
over-long edit can never slip into the output file.
"""

import os

ENTRY = (
    "It's midnight, the build is still red, and my last commit only "
    "touched a comment \u2014 so I asked the flaky test to explain "
    "itself, and it answered with 4,000 lines of logs."
)

MAX_LENGTH = 180


def validate_entry(text):
    """Check the one-line entry is a single non-empty line within limits.

    Raises ValueError when the entry is empty or whitespace-only,
    contains a newline, or is longer than MAX_LENGTH characters.
    """
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_LENGTH:
        raise ValueError(
            "entry is %d characters, longer than the %d-character limit"
            % (len(text), MAX_LENGTH)
        )


def write_entry():
    """Write ENTRY with no trailing newline and print it."""
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass
    try:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass
    print(ENTRY, end="")


def main():
    validate_entry(ENTRY)
    write_entry()


if __name__ == "__main__":
    main()
