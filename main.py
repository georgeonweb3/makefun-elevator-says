#!/usr/bin/env python3
"""What the Elevator Would Say — make.fun entry.

Writes the tournament-winning one-line elevator monologue to
/output/entry.txt (no trailing newline). Stdlib only, deterministic.
"""

import os

ENTRY = "You take a selfie in my mirror every morning. I see your face more than your mother does. I still don't know your name."
# Tournament winner: candidate B, 5/5 sweep (15 blind pairs, analytical judging).
# Angle (mirror selfie, knows your face better than your mother, still
# doesn't know your name) uses none of the field's dominant angles:
# close-door button mashing, thank-you ledger, weight limit,
# pressed-all-floors, secrets/affair.
# Why it wins (tournament notes):
# - Three beats, one line: the daily ritual (selfie), the impossible
#   intimacy (seen more often than mother), the reversal (still nameless).
# - Concrete anchors throughout: mirror, morning, mother, name.
# - Ends on the punch: the last five words are the reversal.
MAX_CHARS = 120
OUTPUT_PATH = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def main():
    text = ENTRY
    # Gate self-check: UTF-8, 1-120 characters, not only whitespace, one line.
    assert isinstance(text, str)
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}"
    assert text.strip(), "entry is only whitespace"
    assert text == text.strip(), "entry must not carry leading or trailing whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    data = text.encode("utf-8")
    # No trailing newline: the gate is the exact line, nothing after it.
    assert not data.endswith(b"\n"), "entry must not end with a newline"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    # Read-back verification: the bytes on disk must be exactly what we wrote.
    with open(OUTPUT_PATH, "rb") as f:
        back = f.read()
    assert back == data, "read-back bytes differ from what was written"
    decoded = back.decode("utf-8")
    assert decoded == text, "read-back text differs from entry"
    assert 1 <= len(decoded) <= MAX_CHARS
    print(f"Wrote {len(decoded)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
