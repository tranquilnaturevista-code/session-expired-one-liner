#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line (1-199 UTF-8 characters) to /output/entry.txt,
or to $OUTPUT_DIR/entry.txt when OUTPUT_DIR is set (local testing).

Candidate selection, judged in the brief's order -- (1) on-subject rewrite
of the session-expired notice, (2) punchline timed on the final word with
no leak in the setup, (3) an original angle rather than a stock computer
gag, (4) economy, no padding or explaining the joke, (5) a sting for
anyone who has lost work to a login screen:

  A. "Please log in again: for your security, we ended your session and
     promoted your unsaved work to a memory."
     Strong final word ("memory") and a fresh promotion angle, but the
     loss stays abstract -- nobody winces at a promotion.
  B. "Your session expired while you were thinking, so the form helpfully
     thought for you: blank."
     Shortest and the last word lands, but "blank form" is the angle half
     the field will take, and it never asks you to log in again.
  C. "Session expired: log in again to start over, now with the confidence
     of someone who has already written it once, perfectly."
     "Perfectly" stings, yet the setup telegraphs the joke halfway and
     the line spends words admiring itself.
  D. "We protected your account by deleting the only copy of your work;
     please log in to grieve it properly."
     Punchline arrives before the final clause, so the timing criterion
     fails, and "grieve" explains the feeling instead of causing it.
  E. "Your session has been evicted for loitering; please log in again to
     collect the unsaved work we threw out."
     Eviction is original, but the last word ("out") is a shrug, and the
     landlord metaphor needs the whole line to set up.
  F. "Please log in again -- we forgot who you are, and helpfully,
     everything you typed."
     Economical, but amnesia is a stock gag and "typed" only restates
     the loss; nothing twists at the end.
  G. WINNER, below. It keeps the notice's own voice ("For your security"
     ... "Please log in again"), states the loss plainly in the middle
     where it cannot spoil the ending, and saves the twist for the final
     word: of everything on that page, the one thing the system bothered
     to autosave was the act of throwing you out. "Autosaved" is the
     specific word every victim was praying to see; attaching it to
     "logout" turns relief into the injury, in 117 characters.
"""

import os
from pathlib import Path

LINE = (
    "For your security, session expired. Please log in again: "
    "everything you typed is gone; we autosaved only your logout."
)


def main() -> None:
    if not 1 <= len(LINE) <= 199:
        raise ValueError(f"line must be 1-199 characters, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE or not LINE.strip():
        raise ValueError("line must be a single non-blank line")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Bytes, UTF-8, no trailing newline: exactly one line.
    (output_dir / "entry.txt").write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
