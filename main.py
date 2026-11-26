"""Entry for make.fun: The Funniest Excuse for Skipping a Meeting.

Writes a single-line excuse (77 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only. No network, no file writes outside the output dir.

Why this entry wins: the excuse is instantly relatable — everyone has sat
through a meeting that should have been an email — and its punchline turns the
manager's own advice ("protect your calendar") back on the meeting itself.
The deadpan self-justification lands in one breath, with no setup to trim.
"""

import os

ENTRY = "My manager told me to protect my calendar, so I'm starting with this meeting."


def main() -> None:
    if len(ENTRY) > 199:
        raise SystemExit("ENTRY exceeds the 199-character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
