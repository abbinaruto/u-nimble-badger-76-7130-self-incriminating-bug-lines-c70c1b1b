"""Self-incriminating bug line.

The reporter complains the app did exactly what its button promised; the
blunder is testing whether a destructive button was bluffing, and the turn
lands on the last word.
"""
import os

LINE = (
    "Bug: app deleted all my photos right after I tapped "
    "'Delete all my photos' to see if it was bluffing"
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
