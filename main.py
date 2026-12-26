"""Nine Minutes, Yesterday's Shirt.

A one-line entry for the alarm-clock bounty: the muttered bargain
struck with a ringing alarm by someone who is not getting up yet.
Standard library only; writes the line to /output/entry.txt.
"""

from pathlib import Path

# The bargain, in the order a half-asleep brain offers it: one snooze,
# the sacrifices that supposedly pay for it, a promise dumped on
# tonight-me, and a closing "Deal?" aimed straight at the clock.
LINE = (
    "Nine more minutes — I'll skip the shower, wear yesterday's "
    "shirt, and tonight-me will go to bed at nine. Deal?"
)


def main() -> None:
    """Write the single line where the grader expects to find it."""
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        # Local runs without a writable /output land beside the script.
        Path(__file__).with_name("entry.txt").write_text(
            LINE + "\n", encoding="utf-8"
        )
    print(LINE)


if __name__ == "__main__":
    main()
