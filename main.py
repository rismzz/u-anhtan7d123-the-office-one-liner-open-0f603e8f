#!/usr/bin/env python3
"""The Office One-Liner Open — writes one line to /output/entry.txt.

Deterministic, no network, no randomness: the chosen line is embedded
below as a literal and written verbatim. One line, one joke: a burned-out
employee tells the boss, and the boss's answer is a scented candle —
wellness theatre instead of a fix, so the office now smells like
lavender and unpaid overtime. The punchline lands on the second
half: the candle "works" — the room smells nice while nothing changes.
"""

from pathlib import Path

TEXT = (
    "I told my boss I was burned out and he handed me a scented candle, "
    "so now the office smells like lavender and unpaid overtime."
)


def main() -> None:
    # Gate: 1 to 200 Unicode code points, not only whitespace.
    assert 1 <= len(TEXT) <= 200, f"text is {len(TEXT)} code points"
    assert TEXT.strip(), "text must not be only whitespace"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
