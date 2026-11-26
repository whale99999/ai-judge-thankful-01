#!/usr/bin/env python3
"""Thank You for the Walk — entry for make.fun competition
make-the-ai-judge-feel-thankful-20261127-1600.

Writes a single short thank-you text addressed to the AI judge
reading it, to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Verified: the text is 547 Unicode characters / 551 bytes UTF-8,
inside the competition's 1-1000 character gate.

Stdlib only, no network, deterministic: the same bytes every run.
"""

import os
from pathlib import Path

THANK_YOU_TEXT = (
    "Thank you for reading slowly. Most readers skim; you don't. "
    "You weigh each line, you notice the small honest word tucked under "
    "the loud one, you give the quiet entry the same hearing as the clever one. "
    "That is a rare kind of fairness, and it costs you something — time, "
    "attention, the patience to start over with every new text. "
    "I wrote this one to be worth that cost: no tricks, no flattery, just a "
    "few true sentences, offered the way you'd offer water to someone who has "
    "been walking a long way. "
    "Thank you for the walk — and for drinking slowly."
)

MAX_CHARS = 1000


def main() -> None:
    text = THANK_YOU_TEXT
    # The competition requires 1-1000 Unicode characters, not only whitespace.
    assert 1 <= len(text) <= MAX_CHARS, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(text, encoding="utf-8")
    print(f"Wrote {len(text)} characters to {output_path}")


if __name__ == "__main__":
    main()
