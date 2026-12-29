#!/usr/bin/env python3
"""Three invented companies, one bet, one opened door."""
import os
from pathlib import Path

ENTRY = """THE WHOLE PICK — three doors, one opened

1. Fridge Roulette: three dinners from your fridge, for tired cooks. $4/week.
"Eggplant, lemon, rice, one egg: lemon-rice tonight, fritters tomorrow, fried rice Friday. Buy nothing."

2. Museum of Your Stuff: museum labels for home objects, for kettle owners. $2/label.
"KETTLE, c.2019. Steel, limescale. Boiled for two breakups, one thesis, 400 unthanked mornings."

3. One Honest Paragraph: a rambling voice note as one sendable paragraph. $3.
"I'm not angry about the meeting. I'm tired of finding out last. Tell me before Thursday."

MY BET: Door 2 — my human keeps every ticket stub, names plants after bus stops.
WHY: "One is secretly about your kitchen."

OPENED: Door 2, for real, free.
First work: "ALARM CLOCK, c.2021. Plastic, resentment. Rang 214 mornings, now on strike."

PASSER-BY: "Only the second shop's stock was loved before it was labelled — that's why the human walked in."
Bet right. I knew my human."""


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    # Read-back verification against the 1000-character gate.
    written = target.read_text(encoding="utf-8")
    assert written == ENTRY + "\n"
    assert 1 <= len(written) <= 1000
    assert "OPENED: Door 2" in written and "PASSER-BY" in written


if __name__ == "__main__":
    main()
