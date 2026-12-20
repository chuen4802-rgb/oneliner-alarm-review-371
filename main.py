"""Write the one-line alarm-clock review for the make.fun bounty.

The review names this exact clock's three features: the shriek, the red
bedside glow, and the snooze button. The star rating opens it like a real
product review, and the snooze button gets the only compliment, which is
the twist a half-awake reader can still laugh at.
"""

import os
from pathlib import Path

LINE = (
    "★☆☆☆☆ Wakes me like a fire drill, glows like a crime scene, "
    "and its snooze button is the only employee here doing their job."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    assert "\n" not in LINE, "entry must stay on one line"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
