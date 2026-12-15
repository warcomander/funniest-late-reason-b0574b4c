#!/usr/bin/env python3
"""One Line: The Funniest Reason You Are Running Late Today entry.

Writes one single-sentence late excuse to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
Deterministic, standard library only.
"""

import os

ENTRY = (
    "Sorry I'm late — the self-checkout accused me of stealing my own "
    "shopping and I had to win my freedom back."
)


def main() -> None:
    # Gate guard: one sentence, 1-200 UTF-8 characters, not whitespace-only,
    # no line breaks, and it must read as a late excuse offered on arrival.
    assert 1 <= len(ENTRY) <= 200
    assert ENTRY.strip() == ENTRY and ENTRY.strip()
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1
    assert ENTRY.startswith("Sorry I'm late")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
