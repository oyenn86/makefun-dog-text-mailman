#!/usr/bin/env python3
"""The funniest text your dog would send you.

One line, at most 160 characters, written to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).

Draft thinking
--------------
A dog texting its owner is funny when three things collide:
1. Human texting habits - the casual opener, the status report,
   the negotiation at the end.
2. Dog priorities - food timing measured in geological eras,
   the mailman as a daily boss fight, buried objects as savings.
3. A guilty confession delivered as a favour, so the owner
   cannot even be angry about it.

First draft:
"hi. i saved you from the mailman again, buried your slipper
somewhere safe, and i have been starving since breakfast which
was twenty minutes ago. walk?"

That is close, but "somewhere safe" is vague. A dog would be
proud of the exact hiding place and would frame it as an
emergency reserve. The starvation joke also lands harder with
a number: twenty minutes feels like a duration a dog would
genuinely report as a crisis.
"""

import os
from pathlib import Path

# Candidate lines considered, each checked against the limit.
CANDIDATES = [
    # Vacuum as villain: funny, but the vacuum joke is well worn.
    "hi. the vacuum tried to eat the floor again so i barked it "
    "into submission. also i found the treat in your left shoe. "
    "you're welcome. walk?",
    # Neighbour's cat surveillance: the 47-years gag is strong,
    # but the chicken ending is a second joke competing with it.
    "urgent: i've inspected the neighbour's cat through the fence. "
    "he's planning nothing. also you left at 8 and it's been 47 "
    "years. bring chicken.",
    # Revision: "saved you" is passive; a dog would claim a
    # victory and respect the enemy's daily return. "one slipper"
    # is funnier than "your slipper" because it implies the other
    # slipper's fate is a separate, unreported incident.
    # Final trim: 159 chars was legal but left no margin if the
    # trailing newline is counted; dropping "again" loses nothing
    # because "he returns tomorrow" already implies the routine.
    "hi. defeated the mailman (he returns tomorrow, brave), "
    "buried one slipper for emergencies, and have been starving "
    "since breakfast (20 mins ago). walkies?",
]

LIMIT = 160


def pick(candidates):
    """Return the last candidate, asserting every rule holds."""
    for line in candidates:
        assert "\n" not in line, "entry must be a single line"
        assert len(line) <= LIMIT, f"over limit: {len(line)} chars"
        assert line == line.strip(), "no leading/trailing space"
    return candidates[-1]


def main():
    line = pick(CANDIDATES)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(f"{len(line)} chars: {line}")


if __name__ == "__main__":
    main()
