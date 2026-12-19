#!/usr/bin/env python3
"""One-line excuse for being late to work (make.fun entry).

Three beats in one line: an on-time 8:59 arrival, a 17-floor elevator
ride slowed by one flower delivery per floor, and a punchline in which
the final delivery reframes the delay as HR's verdict.
"""

def excuse() -> str:
    """Assemble the excuse from its three beats: arrival, delay, twist."""
    arrival = "I arrived at 8:59"
    delay = (
        "but the elevator stopped at all 17 floors for a man "
        "delivering one flower per floor"
    )
    twist = "the last was mine, from HR: 'You're late.'"
    return f"{arrival}, {delay} — {twist}"


def main() -> None:
    print(excuse())


if __name__ == "__main__":
    main()
