"""Deliver the responsible-stove-check excuse for being late."""
from pathlib import Path

EXCUSE = (
    "Traffic was fine; I left on time, remembered the stove, went "
    "back, and found it off — being responsible cost me twenty minutes."
)


# Stove confirmed off; responsibility tax paid in minutes.
def emit() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(EXCUSE, encoding="utf-8")


emit()
