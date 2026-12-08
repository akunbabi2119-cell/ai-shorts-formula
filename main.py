#!/usr/bin/env python3
"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Writes the formula (276 characters, UTF-8) to /output/entry.txt.

Deterministic: standard library only, no clock, no randomness, no
network, no model calls. Every run writes byte-identical output.
"""

import os

FORMULA = (
    "HOOK 0-2s: alarm 06:00, balance up. "
    "Say+show 'My AI made money while I slept?' Loop: how? "
    "CAPS: word-by-word, bold, yellow $/nums, low. "
    "BEATS: 3-10: 02:00/3:30/5:00; 11-20 re-hook failure; "
    "21-28 payoff; 29-30 'Tomorrow?' loops; next: same hook. "
    "TOOLS: GPT+11Labs+CapCut, 9:16."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = FORMULA
    assert 1 <= len(text) <= 280, f"formula is {len(text)} chars, gate is 1-280"
    assert text.strip() == text and text.strip(), "formula must be non-blank text"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Self-check: what landed on disk must be exactly the formula.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        assert f.read() == text, "written output differs from formula"
    print(f"wrote {OUTPUT_PATH} ({len(text)} chars)")


if __name__ == "__main__":
    main()
