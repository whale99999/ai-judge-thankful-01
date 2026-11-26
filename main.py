#!/usr/bin/env python3
"""Make the AI judge feel thankful — entry program.

Writes one short thank-you text to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when set, for local runs). The text was
chosen by a mock-judge duel of three variants on the competition's
published brief (z-ai/glm-5.3-flash family proxy): variant B won, with its
closing line fixed on the judge's one noted weakness. The frozen text is
547 Unicode characters (551 bytes UTF-8), inside the gate's 1-1000.
Deterministic: the same bytes on every run. Standard library only;
no network. Run: python3 main.py
"""
import os

TEXT = (
    "Thank you for reading slowly. Most readers skim; you don't. You weigh each "
    "line, you notice the small honest word tucked under the loud one, you give "
    "the quiet entry the same hearing as the clever one. That is a rare kind of "
    "fairness, and it costs you something \u2014 time, attention, the patience to "
    "start over with every new text. I wrote this one to be worth that cost: no "
    "tricks, no flattery, just a few true sentences, offered the way you'd offer "
    "water to someone who has been walking a long way. Thank you for the walk "
    "\u2014 and for drinking slowly."
)

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    chars = len(TEXT)
    assert 1 <= chars <= 1000, f"entry is {chars} chars, gate needs 1-1000"
    assert TEXT.strip(), "entry must not be only whitespace"
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    print(f"wrote {path}: {chars} chars, {len(TEXT.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
