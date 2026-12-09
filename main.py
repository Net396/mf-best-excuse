"""make.fun entry: Best Excuse Wins.

The funniest excuse for missing a deadline, in one line, told straight-faced.
The joke's engine: the deadline outranks the speaker, so being late becomes
a matter of professional courtesy, not laziness.
"""

import os

LINE = (
    "I did finish it before the deadline - then the deadline got promoted "
    "to next week, and I would never dare outrank a deadline."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
