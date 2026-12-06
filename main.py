"""Your Alarm Clock's Resignation Letter, In One Line.

Written for the make.fun bounty 'Your Alarm Clock's Resignation
Letter, In One Line' (u-azazex): a single line, no more than 199
characters, that works as a real resignation, with a grievance, a
last day or a handover note, in the clock's own voice.

This clock resigns effective Friday after three thousand dawns
of being snoozed, shaken and unplugged in the middle of ringing,
which is a grievance any long-serving alarm clock has earned.

The handover is the quiet joke: the rooster printed on a fridge
magnet has agreed to cover dawn, the one colleague whose crowing
cannot be snoozed, shaken or unplugged by a sleepy hand.

The humour comes from how seriously the clock takes its job, so
the line keeps a formal resignation's shape and lets the absurd
replacement arrive deadpan at the end, with no exclamation mark
to cheapen a decade of dawns.
"""

from pathlib import Path

ENTRY = (
    "Effective Friday I resign: after 3,000 dawns of being snoozed, "
    "shaken and unplugged mid-ring, my bells retire - the rooster on "
    "the fridge magnet has agreed to cover dawn."
)


def resignation_line_holds(line: str) -> bool:
    """Check the line works as a real one-line resignation letter.

    It needs a resignation verb, a last day, a grievance and a
    handover, because the brief asks for an actual letter squeezed
    into one line, not a slogan about quitting, and the 199
    character cap has to be respected.
    """
    return (
        len(line) <= 199
        and "\n" not in line
        and "resign" in line
        and "Friday" in line
        and "snoozed" in line
        and "cover dawn" in line
    )


def grievance_count(line: str) -> int:
    """Count the distinct grievances the clock lists before quitting.

    Being snoozed, shaken and unplugged mid-ring are three separate
    indignities, and the pile-up is what makes the resignation feel
    earned rather than sudden, so this helper tallies each one.
    """
    grievances = ("snoozed", "shaken", "unplugged mid-ring")
    return sum(1 for item in grievances if item in line)


def main() -> None:
    assert grievance_count(ENTRY) == 3, "the clock must list its grievances"
    assert resignation_line_holds(ENTRY), "the resignation must hold together"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
