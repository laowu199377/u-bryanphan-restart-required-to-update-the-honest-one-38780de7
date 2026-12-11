#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes one brutally honest restart popup to /output/entry.txt:
exactly one line, at most 199 characters, and prints it to stdout.

Candidates drafted for the popup, judged on wit, painful realism,
comedic timing, and vivid specificity:

1. "Restart required. Yes, now. Yes, with 40 unsaved tabs open.
   No, 'Remind me later' has never reminded anyone later. Saving
   your work is your problem; restarting is ours."
   Honest voice, but the button joke is the one everyone makes.

2. "Restart now or restart in 10 minutes? Those are the options.
   Your 40 unsaved tabs were not consulted, and neither were you.
   The update thanks you for your cooperation."
   The fake choice is realistic; the ending lands a bit soft.

3. "Restart required to install updates. Your 40 tabs will be
   restored afterward, except the form, the shopping cart, and
   the one tab you actually needed. Restarting in 10 minutes."
   Specific losses sting, but it reads like a warning, not malice.

4. "We could restart at 3 a.m. while you sleep. Instead: now,
   with 40 unsaved tabs open and your deadline in an hour.
   Update's orders. Restarting in 10 minutes."
   Good timing joke; "update's orders" explains nothing, honestly.

The winner keeps the exact popup wording, admits the update sat
ready for days, and confesses it waited for the worst possible
moment on purpose. The sting is saved for the last three words.
Second pass fixed the confession's grammar: the popup did not
wait *for* the tabs, it waited *until you had* them, which is
both correct English and a worse admission.
"""

# Setup: the real popup phrase, word for word.
SETUP = "Restart required to install updates."
# Confession: it was ready days ago and chose this moment anyway,
# with the losses itemised so the interruption feels particular.
CONFESSION = (
    "Ready Tuesday, but we waited until you had 40 unsaved tabs, "
    "a half-filled form, and a deadline in an hour."
)
# Punchline: the countdown, and the motive nobody puts in writing.
PUNCHLINE = "Restarting in 10 minutes, out of pure spite."

LINE = SETUP + " " + CONFESSION + " " + PUNCHLINE


def main():
    import os

    # Gate self-check: one line, 1-199 characters, nothing else.
    assert "\n" not in LINE and 1 <= len(LINE) <= 199, (
        "entry must be one line of 1-199 chars, got %d" % len(LINE)
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
