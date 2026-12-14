"""Emit the fridge-shoe apology line for the late-excuse contest."""
from pathlib import Path

APOLOGY = (
    "Sorry I'm late — my daughter hid one shoe, then proudly found it "
    "in the fridge, and I had to applaud the investigation."
)


def deliver() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(APOLOGY, encoding="utf-8")


if __name__ == "__main__":
    # The investigation deserved its applause; now file the apology.
    deliver()
