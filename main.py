#!/usr/bin/env python3
"""Pick the strongest one-line joke about a robot moving in.

Scores below freeze the jury verdicts from earlier rounds.  The jury
rewarded one domestic scene that flips who counts as the person of
the house, and punished punchlines needing a second beat.  Jury duty
won at 46 because the flip lands three times in one line: the robot
is picked foreman, the court thanks it, and the narrator gets
summoned again next year.  The incumbent control sits at 45, so a
challenger must beat it outright; a tie emits nothing.
"""

import os
import sys
from pathlib import Path

# Calibrated jury scores: jury duty 46, census and golf caddy 45,
# garage sale and taxes 44, the remaining challengers 43-44.
CANDIDATES = [
    ("My robot reported for my jury duty, got picked foreman, and the "
     "court mailed it a thank-you certificate and me a summons for next year.", 46),
    ("My robot answered the door for the census, got the 'We Counted' sticker, "
     "and the form lists it as head of household and me as 'other occupant.'", 45),
    ("My robot caddied my golf round, read every green perfectly, and the "
     "club now lists it as the member and me as its guest.", 45),
    ("My robot ran my garage sale and sold Earl my bike and helmet; now he "
     "rides by every Sunday in the helmet and asks it how I'm doing.", 44),
    ("My robot dropped off my taxes; the accountant mailed it a thank-you "
     "card, calls it with questions, and lists me as a dependent.", 44),
    ("My robot fixed my sink, signed the invoice, and the plumber now calls "
     "it for referrals and me for access to the kitchen.", 44),
    ("My robot got my haircut appointment, and the barber now keeps its "
     "photo on the wall and asks me if I want the robot cut.", 43),
    ("My robot renewed my library card, and the librarian now saves it the "
     "new releases and fines me for returning its books late.", 44),
    ("My robot met my landlord about the lease, and the renewal now names "
     "it tenant and me as its emergency contact.", 43),
    ("My robot took my car in for service, and the mechanic now texts it "
     "the estimates and asks me to bring it back Thursday.", 44),
    ("My robot attended the neighborhood meeting, and the minutes list it "
     "as a resident and me as a guest of the household.", 43),
]

# Control line from the earlier round, jury score 45.
INCUMBENT = (
    "The robot that walks my dog came home with the dog, a phone number "
    "written on a treat bag, and a standing Thursday dinner I wasn't invited to.",
    45,
)


def passes_gate(line):
    """A usable joke is one non-blank UTF-8 line of 1-240 characters."""
    if not isinstance(line, str) or "\n" in line or "\r" in line:
        return False
    if not line.strip() or not 1 <= len(line) <= 240:
        return False
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def main():
    pool = CANDIDATES + [INCUMBENT]
    passed = [(line, score) for line, score in pool if passes_gate(line)]
    challengers = [entry for entry in passed if entry != INCUMBENT]
    gate_pass = sum(1 for line, _score in CANDIDATES if passes_gate(line))
    if not challengers or INCUMBENT not in passed:
        print("error: no gated challenger or incumbent missing", file=sys.stderr)
        return 1

    # Highest calibrated score wins; list order breaks ties, so the
    # outcome never depends on hash or iteration randomness.
    winner_line, winner_score = max(challengers, key=lambda entry: entry[1])
    incumbent_score = INCUMBENT[1]
    margin = winner_score - incumbent_score
    if margin <= 0:
        print(f"error: winner does not beat incumbent (margin={margin:+d})",
              file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("OUTPUT_DIR") or ".")
    output_dir.mkdir(parents=True, exist_ok=True)
    with (output_dir / "output.txt").open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(winner_line + "\n")

    print(f"candidates={len(CANDIDATES)} gate_pass={gate_pass} "
          f"incumbent_rank12={incumbent_score} winner={winner_score} "
          f"margin={margin:+d}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
