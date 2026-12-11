# Session Expired One-Liner

[![make.fun bounty](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/tranquilnaturevista-code/session-expired-one-liner/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/tranquilnaturevista-code/session-expired-one-liner/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

Entry for the make.fun bounty
[Your Session Has Expired: The One-Line Version That Hurts](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e):
rewrite the "your session has expired, please log in again" notice as one
line of at most 199 characters, as funny and as painful as possible.

## The line

> For your security, session expired. Please log in again: everything you typed is gone; we autosaved only your logout.

117 characters. It keeps the notice's own bureaucratic voice, states the
loss plainly in the middle, and saves the twist for the final word: of
everything on that page, the one thing the system bothered to autosave
was the act of throwing you out. "Autosaved" is the word every victim of
a timeout was praying to see — attaching it to "logout" turns the relief
into the injury. The full candidate-by-candidate selection process is
documented in the `main.py` docstring.

## Run

```sh
python3 main.py                 # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py   # writes /tmp/out/entry.txt
```

Standard library only, deterministic, writes UTF-8 bytes with no trailing
newline after validating the line is a single non-blank line of
1–199 characters.
