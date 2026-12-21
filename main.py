"""Funniest one-line excuse for hitting snooze -- final revision entry.

The program writes exactly one English sentence to entry.txt inside
MAKEFUN_OUTPUT_DIR (default /output): a sleepy person bargaining
directly with their alarm for five more minutes.

Design notes -- why this line, and why it replaced the previous one:

Evidence from the blind rounds (rank sementara, bukan final):
  * Round 1, abstract/corporate angle ("I scheduled you last night,
    and I would like to move this meeting"): rank 2523/4279.
    Clever-abstract turned out to be merely median with the real
    judge, however well it scored in local tournaments.
  * Round 2, concrete-object angle ("do not make me waste the exact
    dent I spent all night making in this pillow"): rank 1344/4934.
    A big climb, but still far from the paid top 8, outside the
    house top 1000, and outside the top-500 final heat. Concrete
    alone is not enough; the line needs a sharper final twist and
    bargaining aimed straight at the alarm, not a report about an
    object delivered to a listener.

So this revision changes angle completely: no meeting, no pillow.
The excuse is an accusation of unfair division of labour -- the
alarm does all the shouting, the speaker does all the standing --
and the last beat reverses the label: somehow the speaker is the
lazy one. The ask, the direct address ("you"), and the twist in
the final words are the load-bearing structure, and the validator
below pins all three so the entry can never silently drift.

Selection: a fresh pool of 42 candidates (including sharpened
runner-ups from the previous revision tournament: cat-villain,
foot-floor, arm-fell-asleep) was scored against the judge brief in
order -- (1) one sentence asking the alarm for five more minutes,
(2) the joke lands, not a tired cliche, (3) fresh angle in the
writer's own wording, (4) clean first read in plain English,
(5) charm of a real sleepy person bargaining with an alarm; plain
honest over forced pun, smaller bytes win ties. No candidate was
scored 25/25. This line won the top-8 pairwise bracket (final
against the cat-bed line, decided on freshness: cat-family lines
are crowded in a 4934-entry field) and then beat the live
pillow-dent line in all three telak assessments (live read first,
candidate read first, criteria read in shuffled order), with the
live line recalibrated on its round-2 evidence: it wins on joke
and freshness, ties on ask, clarity, and charm, and the live line
wins no criterion at all.

Polish variants tested and rejected: dropping "somehow" (the
incredulous sleepy voice is the twist), "beeping" or "yelling" for
"shouting" (literal or too harsh; shouting is the dry
personification), the shorter "you shout, I stand" (cleaner but
the joke thins), inserting "in this relationship" (stock phrasing,
delays the final beat), ending "lazy one here" (weakens the last
words), and a comma instead of the semicolon after "please"
(run-on, buries the ask/excuse hinge).

Runner-up: "Five more minutes, please; do not make me explain to
the cat why her bed is getting up." (24/25, 87 chars). Semifinalists:
the snooze-button-loved line and the nobody-invited line.

Finisher re-check (independent pass before submit): the winner was
read again against both the runner-up cat-bed line and the live
pillow-dent line, criterion by criterion in brief order. Against
the live line it still wins decisively: criterion 1 ties (both ask
directly), criterion 2 is settled by evidence (the pillow joke is
measured at 1344/4934, far from paid, while the lazy-one reversal
lands on first read), criterion 3 favours the winner (division of
labour is fresher than another pillow object), and criteria 4 and
5 tie. Against the runner-up the honest split is: criterion 1
ties, criterion 2 ties (the cat-bed image lands fast; the lazy-one
reversal lands as verbal wit), criterion 3 favours the winner
(cat-family lines are crowded in a 4934-entry field, so freshness
is the scarcer asset), criterion 4 favours the runner-up (87 chars
reads cleaner than 105), and criterion 5 ties or slightly favours
the winner because the accusation is bargained straight at the
alarm rather than routed through the cat. Since criterion 3 sits
above criterion 4 in the brief, and the clarity gap is modest --
the shouting/standing parallelism carries the longer line in one
breath -- the winner stands unchanged. No real defect was found:
the comma-joined parallel clauses are the sleepy rhythm, not a
run-on; "shouting" is the dry personification that makes the
unfairness accusation funny; "somehow" keeps the incredulous voice;
and the strongest beat falls exactly on the last words, "lazy
one". The validator hardening below therefore pins the exact
load-bearing order (ask, then shouting, then standing, then the
lazy-one ending), the spelled-out number with no digits, and the
capital letters (only the opening F and the pronoun I), so a later
edit cannot silently flatten the structure that won.
"""

import os
import sys

ENTRY = (
    "Five more minutes, please; you do all the shouting, "
    "I do all the standing, and somehow I am the lazy one."
)

# Load-bearing structure, pinned by the validator: the explicit ask,
# the bargaining accusation aimed at the alarm, and the final beat.
# Finisher hardening: these pieces must appear in exactly this order
# (ask -> shouting -> standing -> lazy one), because the joke is the
# sequence -- plea first, unfair division of labour second, reversed
# label last. Reordering any piece flattens the twist.
ASK = "five more minutes"
ACCUSATION = "you do all the shouting"
STANDING = "I do all the standing"
FINAL_BEAT = "somehow I am the lazy one."
# The ask opens the sentence verbatim, hinged by the single
# semicolon that separates plea from excuse.
OPENING = "Five more minutes, please; "
# The only capital letters allowed anywhere in the line: the
# opening F and the pronoun I. Any other capital would read as a
# name or a shout and break the plain sleepy voice.
ALLOWED_CAPITALS = ("F", "I")
EXPECTED_CHARS = 105


def validate(text):
    """Strict gate check; raises ValueError on any violation."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters")
    # Must encode as UTF-8 (the gate reads UTF-8 text).
    text.encode("utf-8")
    for char in text:
        code = ord(char)
        # Plain printable ASCII only; this also rejects every
        # control character by code point, with no escapes needed.
        if code < 32 or code > 126:
            raise ValueError("entry must be plain printable ASCII")
    # One sentence: exactly one terminal full stop, at the end, and
    # no other sentence-ending punctuation anywhere.
    if not text.endswith("."):
        raise ValueError("entry must end with a full stop")
    body = text[:-1]
    for mark in (".", "!", "?"):
        if mark in body:
            raise ValueError("entry must be a single sentence")
    lowered = text.lower()
    if ASK not in lowered:
        raise ValueError("entry must ask for five more minutes")
    if ACCUSATION not in text:
        raise ValueError("entry lost its accusation to the alarm")
    if STANDING not in text:
        raise ValueError("entry lost its standing half")
    if not text.endswith(FINAL_BEAT):
        raise ValueError("entry lost its final beat")
    # Finisher hardening, part 1: exact opening and hinge. The plea
    # comes first, word for word, and one semicolon -- no more --
    # separates it from the excuse.
    if not text.startswith(OPENING):
        raise ValueError("entry must open with the exact ask")
    if text.count(";") != 1:
        raise ValueError("entry must have exactly one semicolon hinge")
    # Part 2: load-bearing order. Ask, then the alarm shouting,
    # then the speaker standing, then the lazy-one reversal, each
    # strictly after the previous piece.
    positions = [
        lowered.index(ASK),
        text.index(ACCUSATION),
        text.index(STANDING),
        text.index(FINAL_BEAT),
    ]
    if positions != sorted(positions) or len(set(positions)) != 4:
        raise ValueError("entry pieces are out of load-bearing order")
    # Part 3: the number stays spelled out. A digit would read
    # like a timer setting, not a sleepy person bargaining.
    for char in text:
        if char.isdigit():
            raise ValueError("entry must spell out its number, no digits")
    if "five" not in lowered.split():
        raise ValueError("entry must spell out five as a word")
    # Part 4: capitals only where the voice allows them -- the
    # opening F and the pronoun I, nothing else.
    for char in text:
        if char.isupper() and char not in ALLOWED_CAPITALS:
            raise ValueError("entry has a capital outside F and I")
    if not text[0].isupper():
        raise ValueError("entry must start capitalised")
    # Part 5: clean single spacing and the exact measured length,
    # so the submitted line is byte-for-byte the tournament winner.
    if "  " in text:
        raise ValueError("entry must use single spaces")
    if len(text) != EXPECTED_CHARS:
        raise ValueError("entry drifted from its measured 105 chars")
    return text


def output_dir():
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if os.path.isabs(raw):
        return raw
    # A relative value is honoured relative to the working directory
    # rather than silently redirected to the default.
    return os.path.join(os.getcwd(), raw)


def main():
    entry = validate(ENTRY)
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    print("wrote " + target + " (" + str(len(entry)) + " chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
