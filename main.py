#!/usr/bin/env python3
"""One-line prediction: Bitcoin and AI agents in 2027.

The prediction bets on a crossover that is already underway: AI agents
are starting to move money on their own, and Bitcoin is the settlement
rail that needs no bank account, no permission, and no human in the loop.
If agents keep getting cheaper to run and more trusted with funds, the
volume they settle on-chain should eventually pass what humans trade
directly — and at least one treasury run by an agent should grow large
enough (over 1,000 BTC) that its holdings become public knowledge.
"Likely" keeps the claim honest: it is a direction of travel, not a
guarantee, and the end of 2027 gives it a hard date to be judged by.
"""

import os
import sys

ENTRY_LINE = (
    "By the end of 2027, AI agents will likely settle more on-chain "
    "Bitcoin volume than human traders, and the first agent-managed "
    "treasury will publicly hold over 1,000 BTC."
)

MAX_LENGTH = 200


def pick_output_dir(argv):
    """Return the output directory: argv[1], /output, or ./output."""
    if len(argv) > 1:
        return argv[1]
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def validate(line):
    """Check the entry line meets the competition's rules."""
    if not line or not line.strip():
        raise ValueError("entry line must not be blank")
    if line != line.strip():
        raise ValueError("entry line must not have leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be exactly one line")
    if len(line) > MAX_LENGTH:
        raise ValueError(
            "entry line is %d characters, over the %d limit" % (len(line), MAX_LENGTH)
        )
    # The brief is about Bitcoin *and* AI agents in 2027, so a line that
    # only mentions one of them does not count — require all three markers.
    for marker in ("2027", "Bitcoin", "AI"):
        if marker not in line:
            raise ValueError(
                "entry line must mention %r (Bitcoin and AI agents in 2027)" % marker
            )


def main(argv):
    validate(ENTRY_LINE)
    out_dir = pick_output_dir(argv)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_LINE + "\n")
    with open(path, "rb") as f:
        written = f.read()
    expected = (ENTRY_LINE + "\n").encode("utf-8")
    assert written == expected, "entry.txt does not match the entry line"
    print("Wrote %d characters to %s:" % (len(ENTRY_LINE), path))
    print(ENTRY_LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
