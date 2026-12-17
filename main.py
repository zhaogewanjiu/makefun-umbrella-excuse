"""The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in the Rain (make.fun entry, Python standard library only).

Writes exactly one line to /output/entry.txt and prints that same line.
The umbrella's own excuse: used as a multi-tool at 7:15 and 7:16, it unionizes at 7:17 when the rain starts and leaves with the taxi driver.
"""
import os

LINE = 'At 7:15 you poked the elevator button with me, at 7:16 you fished your keys out of a drain with my tip, and at 7:17, when the rain started, I unionized: no more multi-tool work, no hazard pay — the taxi driver offered weekends off and a dry trunk.'
CAP = 280


def main() -> None:
    # Final line after helper-team review: 247 of 280 characters, one line.
    assert 1 <= len(LINE) <= CAP, f"line is {len(LINE)} characters, cap is {CAP}"
    assert "\n" not in LINE and LINE.strip() == LINE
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
