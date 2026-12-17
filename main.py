"""The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in the Rain (make.fun entry, Python standard library only).

Writes exactly one line to /output/entry.txt and prints that same line.
The umbrella's own excuse: used as a multi-tool at 7:15 and 7:16, it unionizes at 7:17 when the rain starts and leaves with the taxi driver.
"""
import os

LINE = "I didn't vanish — I'm in the taxi because the driver picked me up, dried my canopy, and asked my name; in nine years you only ever called me 'the black one', and there were four of us in the hall stand, all waiting to be chosen."
CAP = 280


def main() -> None:
    assert 1 <= len(LINE) <= CAP, f"line is {len(LINE)} characters, cap is {CAP}"
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
