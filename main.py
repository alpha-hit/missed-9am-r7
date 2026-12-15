"""Round 7 one-line excuse for missing a 9 AM call.

Candidates drafted in-session:
1. Ready at 8:55, I locked my laptop in the safe - code on a sticky
   note on its lid; security opened it at 9:11.
2. Ready at 8:57, I locked my phone in locker 14 to focus; the
   locker key was in my phone case.
   Rejected: tight and self-caused, but a phone in a locker leaves
   the obvious question of borrowing a phone or asking staff, so
   the trap feels escapable and the sting is softer.
3. Ready at 8:56, my desk pass was in the coat I'd checked into the
   cloakroom - which reopens at 9:30.
   Rejected: the 9:30 reopening is a clean deadline twist, but the
   narrator's own "safe" decision is only implied, and a desk pass
   in a checked coat is a familiar lost-access setup.

Winner: candidate 1. Rounds 3-4 scored best with a precise ready
time plus a concrete access/code blocker the narrator caused
themselves; rounds 5-6 (family dispute, furniture chaos) fell back.
This returns to that family in a new setting: his own safekeeping
locks the laptop away with the only copy of the code stuck to its
lid, and security arriving at 9:11 is the self-incriminating sting.
109 characters, inside the 1-120 gate. No alarm, traffic, or
oversleeping.
"""

import os

ENTRY = (
    "Ready at 8:55, I locked my laptop in the safe \u2014 code on a "
    "sticky note on its lid; security opened it at 9:11."
)


def main():
    if not 1 <= len(ENTRY) <= 120:
        raise ValueError(f"entry is {len(ENTRY)} characters, gate is 1-120")
    if "\n" in ENTRY or not ENTRY.strip():
        raise ValueError("entry must be one non-blank line")
    banned = ("alarm", "traffic", "overslept", "snooze")
    lowered = ENTRY.lower()
    if any(word in lowered for word in banned):
        raise ValueError("entry must dodge the usual alarm/traffic lines")
    out_dir = "/output" if os.path.isdir("/output") else os.path.dirname(
        os.path.abspath(__file__)
    )
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY)} characters -> {path})")


if __name__ == "__main__":
    main()
