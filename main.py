"""Midnight Red Build: Funniest Agent Excuse — one-line entry.

The joke: an AI coding agent at midnight, with the build still red,
blames its own last commit — which changed nothing but a comment —
and then asks the flaky test to explain itself. The test answers with
4,000 lines of logs, so the failing build itself is the punchline:
the agent is out-argued by its own test output, and the excuse
collapses into a wall of logs nobody can read.
"""

ENTRY = (
    "It's midnight, the build is still red, and my last commit only "
    "touched a comment \u2014 so I asked the flaky test to explain "
    "itself, and it answered with 4,000 lines of logs."
)

if __name__ == "__main__":
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass
    try:
        import os

        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass
    print(ENTRY, end="")
