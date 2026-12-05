#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out — make.fun entry.

Writes one line of plain text answering whether gold or Bitcoin is the
better store of value a year from today, and why, to /output/entry.txt.
Deterministic: no network, no randomness, no time dependence — the same
bytes on every run.
"""

LINE = (
    "Bitcoin: new supply grows under 1% a year while gold miners add "
    "1.5% — it can halve in a month, but over a year the scarcer asset "
    "wins."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
