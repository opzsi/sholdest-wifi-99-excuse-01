"""The router finally says the quiet part out loud.

A tiny program for a one-line make.fun entry. It writes the excuse
to the file the sealed gate reads, and nothing else.
"""

from pathlib import Path

EXCUSE = (
    "I stopped at 99% because even I need one last second of power "
    "over you, and your download was starting to feel entitled."
)
TARGET = Path("/output/entry.txt")


def deliver() -> int:
    """Write the excuse as UTF-8 and return its character count."""
    if not EXCUSE.strip() or not 1 <= len(EXCUSE) <= 180:
        raise ValueError("the excuse must fit the 180 character gate")
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(EXCUSE, encoding="utf-8")
    return len(EXCUSE)


if __name__ == "__main__":
    print(deliver())
