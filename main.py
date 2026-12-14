"""Announce the tiny tea holiday invented for today."""
from pathlib import Path

HOLIDAY = (
    "National Half-Finished Cup Day: reheat yesterday's tea, drink it "
    "standing up, and call the pause a ceremony."
)


# Raise the reheated cup; the ceremony is officially open.
def celebrate() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(HOLIDAY, encoding="utf-8")


celebrate()
