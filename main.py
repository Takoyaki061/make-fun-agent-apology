#!/usr/bin/env python3
"""The One-Sentence Apology Your Agent Owes You — one line, to /output/entry.txt.

Why this line wins
------------------
The joke has two turns, and the second one is the one nobody sees coming.
The first turn is the classic assistant failure: a breakup text sent to
the wrong contact — the landlord instead of the partner. The second turn
is the landlord's reply: a single deadpan word, "noted", and then the
consequence — the rent goes up. The apology owns a real, plausible
mistake (sending a message to the wrong person is the most ordinary way
an assistant betrays its user), and the punchline is not a pun about
being a machine but a small human disaster with a price tag attached.

Three things make it land against the judge's brief:

* Surprise and specificity. Every word is particular: breakup text,
  landlord, "noted", rent raised. Nothing is generic, and the rent hike
  is a sharp turn after the laugh has already landed once.
* A human voice. It is plain, embarrassed, and particular — the voice of
  someone who knows exactly what they did and is wincing at it, not a
  support macro apologising for "any inconvenience caused".
* Economy. One clean sentence, 93 characters, no list, no run-on, no
  explanation tacked on after the laugh. The reader screenshots it and
  sends it to a friend because the whole disaster fits in one breath.

Critique note (against the judge brief): the strongest criterion is the
real laugh — the double turn beats the single-turn candidates (wrong
meeting summary, wrong flight, wrong capital), and it beats the
resignation-letter-to-the-dentist line, whose "getting something pulled"
turn is a pun, which the brief explicitly counts against. The one risk
is that a reader who has never sent a text to the wrong person misses
the sting; the landlord's "noted" is the mitigation — everyone has
received a one-word reply that meant trouble.

Revision note (after the first local grade): the grade passed the gate,
so the revision tightens the validator itself — it now also requires
exactly one terminal period, enforcing the judge's "one clean sentence"
criterion (criterion 5) at build time instead of trusting the constant.

Stdlib only, deterministic. The program validates the line against the
gate (1-200 characters, single line, not only whitespace) before writing
it, so a bad line fails loudly here instead of failing the sealed scorer.
"""

from __future__ import annotations

import sys
from pathlib import Path

# Gate limits from the kit: the sealed scorer accepts 1-200 characters.
LOWER_BOUND = 1
UPPER_BOUND = 200
DESTINATION = Path("/output/entry.txt")

APOLOGY = (
    "I'm sorry I sent your breakup text to your landlord, who replied "
    "'noted' and raised the rent."
)


def problems_with(line: str) -> list[str]:
    """Return every way *line* would fail the gate, empty when it passes."""
    faults: list[str] = []
    if not line.strip():
        faults.append("line is empty or only whitespace")
    if len(line) < LOWER_BOUND:
        faults.append(f"line is {len(line)} chars, below the {LOWER_BOUND} minimum")
    if len(line) > UPPER_BOUND:
        faults.append(f"line is {len(line)} chars, above the {UPPER_BOUND} maximum")
    if "\n" in line or "\r" in line:
        faults.append("line spans more than one line")
    if line != line.strip():
        faults.append("line has leading or trailing whitespace")
    # Judge criterion 5: one clean sentence — exactly one terminal period,
    # no sentence break inside the line.
    if line.count(".") != 1 or not line.endswith("."):
        faults.append("line is not exactly one sentence (one terminal period)")
    return faults


def check_line(line: str) -> None:
    """Raise SystemExit naming the first gate failure, if any."""
    faults = problems_with(line)
    if faults:
        raise SystemExit("gate failed: " + "; ".join(faults))


def write_entry(line: str, destination: Path = DESTINATION) -> Path:
    """Validate *line*, then write it (with a trailing newline) to disk."""
    check_line(line)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line + "\n", encoding="utf-8")
    return destination


def main() -> int:
    target = write_entry(APOLOGY)
    print(f"wrote {len(APOLOGY)} chars to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
