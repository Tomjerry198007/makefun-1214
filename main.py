"""Produce the alarm clock's treaty defense as the entry text."""
import os

DEFENSE = (
    "I did ring — you negotiated like a hostage negotiator, won five "
    "more minutes, and I respected the treaty."
)


# Treaty honored, snooze granted, entry filed.
def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(DEFENSE)


main()
