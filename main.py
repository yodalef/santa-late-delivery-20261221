"""Santa arrives late and explains himself in one breath."""

import os
from pathlib import Path

# The whole apology, doorstep edition: blame the list, keep the twinkle.
APOLOGY = (
    "Ho ho, sorry I'm late: an elf filed your name under 'naughty' "
    "as a prank, and I spent an hour arguing with my own paperwork."
)
CAP = 140


def deliver() -> None:
    if not 1 <= len(APOLOGY) <= CAP:
        raise ValueError(f"line is {len(APOLOGY)} chars, cap is {CAP}")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(APOLOGY, encoding="utf-8")
    print(len(APOLOGY))


if __name__ == "__main__":
    deliver()
