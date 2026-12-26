#!/usr/bin/env python3
"""Write the one-line excuse entry for the make.fun cat-on-shoes bounty.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 159
characters, not only white space. The judge picks the funnier excuse,
especially the more specifically and relatably cat-hostage one, weighing
concrete detail (warm shoes, an unblinking stare, a meeting being missed)
and whether it works as a natural one-line excuse.
"""

from pathlib import Path

# Candidate field, scored on the judge brief (funny / specific cat-hostage
# image / concrete detail / natural excuse voice). The winner below was
# the only line hitting all four: loafed + warm shoes + unblinking stare
# + a missed 9 a.m., with the manager/leave-denied twist as the punch.
# Runners-up: the bomb-defusal paw on each shoe (vivid, weaker excuse
# voice), the treaty signed by feeding her (funny, no meeting detail),
# and the treat bribe rejected as an insult (good escalation, longer).
ENTRY = (
    "Sorry I'm late: my cat loafed across both warm shoes, stared "
    "unblinking, and as my new manager denied my leave for my own 9 a.m."
)


def output_path() -> Path:
    sealed = Path("/output")
    if sealed.is_dir():
        return sealed / "entry.txt"
    return Path("output") / "entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= 159, len(ENTRY)
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
