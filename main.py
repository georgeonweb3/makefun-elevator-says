"""What the Elevator Would Say — make.fun entry.

Writes the winning one-line entry to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Stdlib only, deterministic.
"""

import os

ENTRY = (
    "You take a selfie in my mirror every morning. "
    "I see your face more than your mother does. "
    "I still don't know your name."
)


def main() -> None:
    # Gate: the entry must be 1-120 characters, not only whitespace.
    if not 1 <= len(ENTRY) <= 120 or not ENTRY.strip():
        raise ValueError(f"entry is {len(ENTRY)} chars; must be 1-120")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
