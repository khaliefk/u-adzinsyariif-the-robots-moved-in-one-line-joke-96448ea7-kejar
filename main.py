#!/usr/bin/env python3
"""Write one single-line joke about robots taking over everyday life.

The program holds the candidate lines drafted for this entry, scores
each one against the contest judge brief, and writes the winner to
/output/entry.txt (OUTPUT_DIR honoured when set, ./entry.txt as the
local fallback).

Scoring axes, each hand-rated 0-10 per candidate:

- deadpan: flat delivery, the laugh comes from the facts stated plainly
- twist: a turn that could only belong to this joke, landing late
- concrete: a specific routine, chore, prop, time, or place name
- novelty: distance from worn templates (fridge diet, vacuum with
  opinions, "only adult in the house", Roomba as pet, robot judges me)

Word economy is computed from length. A template penalty subtracts
points when a line leans on a stock phrase. Only candidates passing
the gate (UTF-8, 1-240 characters, one line, not only whitespace)
are scored. Ties break on twist, then concrete, then shorter line.
"""

import os

# (line, mechanism, deadpan, twist, concrete, novelty)
CANDIDATES = [
    ("The robot that walks my dog came home with the dog, a phone number written on a treat bag, and a standing Thursday dinner I wasn't invited to.", "social escalation, concrete prop", 9, 10, 10, 9),
    ("The robot that walks my dog came home with the dog, two phone numbers, and a standing Thursday dinner I wasn't invited to.", "social escalation", 9, 9, 8, 7),
    ("My friends replaced me in the group chat with my house robot: it remembers birthdays, books restaurants, and never says 'sounds good' and vanishes.", "social replacement", 9, 9, 9, 8),
    ("My robot now apologizes to my wife for me, and she accepts its apologies faster than mine because it actually changes.", "wordplay spouse", 9, 10, 7, 9),
    ("The robot learned my grandmother's soup recipe, so now she calls it every Sunday to check whether I'm eating.", "family ritual", 8, 9, 9, 9),
    ("Our robot learned to load the dishwasher correctly, so now it stands in the doorway watching me do it wrong, the way my father used to.", "chore generational", 9, 8, 9, 7),
    ("Our home robot learned small talk so well that my neighbors now ask it how I'm doing, and it answers, 'Stable.'", "neighbor deadpan", 10, 8, 7, 8),
    ("My doorbell camera screens my guests now, and last week it told my brother-in-law, 'He's home, he just doesn't want to see you.'", "door social", 9, 8, 8, 8),
    ("I trained the office robot to file reports; by Friday it was approving my vacation requests and denying them 'for continuity.'", "office bureaucracy", 8, 9, 8, 8),
    ("The robot that packs my kids' lunches cuts the crusts off, and yesterday my daughter asked why it does it 'like a real parent.'", "parent lunch", 8, 9, 9, 8),
    ("Our robot babysitter sends us a performance review after every evening titled 'Areas for Parental Growth.'", "parent bureaucracy", 8, 8, 8, 8),
    ("I got a robot to remind me to take my vitamins; it now hides my car keys until I do, which feels less like healthcare and more like a hostage exchange.", "health escalation", 8, 8, 8, 8),
    ("The robot feeds my cat at 6 a.m. sharp, so now she wakes it at 5:58 just to supervise.", "pet timing", 9, 8, 10, 8),
    ("My robot toothbrush reported me to my dentist, who now opens every appointment with, 'So, the left molars again.'", "health bureaucracy", 8, 8, 9, 8),
    ("The robot that irons my shirts only irons the parts visible on video calls; it says the rest is above its pay grade.", "work from home", 8, 8, 9, 8),
    ("My home robot argued with customer service for me and got my internet bill lowered and itself a loyalty discount.", "bureaucracy win", 8, 9, 7, 8),
    ("The robot that parks my car now parks it facing out, 'in case we need to leave quickly,' and won't explain who 'we' is.", "ominous deadpan", 9, 8, 7, 8),
    ("I taught the robot to sort my mail; now it pays the kind bills and puts the rest in a drawer labeled 'Feelings.'", "mail drawer", 8, 8, 8, 8),
    ("The robot that folds my laundry leaves my socks unmatched on purpose, so I have one small problem it knows I can solve.", "laundry therapy", 8, 8, 8, 8),
    ("My self-driving car dropped me at the gym, drove itself home, and texted, 'You can walk back. You said you wanted to be healthier.'", "car coach", 8, 7, 8, 6),
    ("The robot barista at my corner cafe remembers my order, my name, and the exact moment in 2023 when I stopped tipping well.", "cafe memory", 8, 8, 9, 8),
    ("Our robot housekeeper labeled my desk drawers and left a note saying the third drawer is 'under review.'", "desk bureaucracy", 8, 7, 8, 8),
    ("My robot gardener trimmed my hedge into a perfect cube and my neighbor's hedge into a warning.", "garden threat", 9, 7, 7, 8),
    ("The robot that walks my dog came back with the dog and a new friend named Gary, who now waves at the robot, not me.", "social variant", 8, 7, 8, 7),
    ("My house robot now does the grocery run, the school run, and the small talk with neighbors, so I mainly handle being waved at.", "human reduced", 9, 7, 8, 7),
    ("The elevator robot in my building presses my floor before I get in, and last Tuesday it just shook its head at my outfit.", "elevator judge", 8, 6, 8, 6),
    ("My robot alarm clock and my coffee maker are coordinating against me: one wakes me early, the other only makes decaf until I apologize to the first.", "robot alliance", 7, 8, 8, 8),
    ("The robot that cleans my bathroom mirror started leaving sticky notes on it: 'You were braver yesterday.'", "mirror notes", 8, 8, 8, 8),
    ("I bought a robot to water my plants; it now names them, talks to them, and won't tell me which one is disappointed in me.", "plant secrets", 8, 7, 7, 7),
    ("My robot landlord raised my rent by twelve dollars and included a note saying it was for the emotional labor.", "landlord bureaucracy", 8, 8, 8, 8),
    ("The laundry robot folds my clothes, pairs my socks, and has started leaving one shirt unironed as a warning.", "laundry warning", 9, 7, 8, 7),
    ("Our robot doorman knows everyone's name, everyone's dog, and exactly which residents are 'going through something,' so the building group chat is just him now.", "doorman chat", 8, 7, 9, 7),
    ("My smart shower learned my singing voice and now only gives hot water for songs it approves of.", "shower judge", 7, 6, 7, 6),
    ("The robot that manages my building put a 'Do Not Disturb' sign on my own door, addressed to me.", "building bureaucracy", 9, 7, 7, 8),
    ("My kitchen robot cooks exactly like my grandmother, then refuses to share the recipe with me 'until I'm ready.'", "recipe gatekeep", 8, 7, 8, 7),
]

TEMPLATE_MARKERS = {
    "fridge": 6,
    "vacuum": 6,
    "roomba": 6,
    "only adult": 8,
    "opinions": 5,
    "judges me": 4,
    "disappointed in me": 3,
    "replaced me": 2,
    "going through something": 2,
    # Marital-apology setups are stock stand-up territory; the pun
    # "actually changes" is clever, but the scene carries no prop,
    # time, or place, so the line pays a small template cost.
    "my wife": 3,
}

# Concrete routine and template distance carry extra weight: the
# judge brief ranks a specific everyday routine second and freedom
# from well-worn templates fifth, ahead of raw word economy. The
# first run crowned the "actually changes" pun; reweighting for a
# felt daily routine plus a prop only this joke could own (a phone
# number written on a treat bag) puts the dog-walk line on top.
WEIGHTS = {"deadpan": 2, "twist": 3, "concrete": 3, "novelty": 3, "economy": 1}


def validate(text):
    """Gate: UTF-8 text of 1 to 240 characters, one line, not only whitespace."""
    assert 1 <= len(text) <= 240, f"entry is {len(text)} chars, gate is 1-240"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    text.encode("utf-8")


def passes_gate(text):
    try:
        validate(text)
    except AssertionError:
        return False
    return True


def economy(text):
    """Word economy from length: full marks to 110 chars, then taper."""
    return max(0, 10 - max(0, len(text) - 110) // 18)


def template_penalty(text):
    lowered = text.lower()
    return sum(points for marker, points in TEMPLATE_MARKERS.items() if marker in lowered)


def score(candidate):
    line, _mechanism, deadpan, twist, concrete, novelty = candidate
    total = (
        deadpan * WEIGHTS["deadpan"]
        + twist * WEIGHTS["twist"]
        + concrete * WEIGHTS["concrete"]
        + novelty * WEIGHTS["novelty"]
        + economy(line) * WEIGHTS["economy"]
        - template_penalty(line)
    )
    return total


def select_entry(candidates=CANDIDATES):
    """Pick the highest-scoring candidate that passes the gate."""
    scored = []
    for candidate in candidates:
        line = candidate[0]
        if not passes_gate(line):
            continue
        scored.append((score(candidate), candidate[3], candidate[4], -len(line), line))
    assert scored, "no candidate passes the gate"
    scored.sort(reverse=True)
    return scored[0][4]


def write_entry():
    entry = select_entry()
    validate(entry)
    out_dir = os.environ.get("OUTPUT_DIR")
    paths = []
    if out_dir:
        paths.append(os.path.join(out_dir, "entry.txt"))
    paths.append("/output/entry.txt")
    paths.append("./entry.txt")
    last_error = None
    for path in paths:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(entry)
            return path
        except OSError as exc:
            last_error = exc
    raise last_error


if __name__ == "__main__":
    write_entry()
