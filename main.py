#!/usr/bin/env python3
"""Save the Oversalted Soup.

Writes the entry text to entry.txt in the output directory.

The plan: dilute first (the only fix that truly removes salt), then
balance with acid and sweetness, absorb with starch, finish with fat.
"""

import os
from pathlib import Path

TEXT = '1. Ladle out and save 2 cups of the salty broth; top the pot back up with 2 cups hot water. 2. Stir in 1 tsp sugar and 1 tbsp lemon juice or vinegar; simmer 5 minutes. 3. Add 2 peeled, halved potatoes and a handful of rice or pasta; simmer 12 minutes, then lift the potatoes out. 4. Taste: if still sharp, repeat step 1 with 1 more cup. 5. Finish with a knob of butter or a splash of cream and fresh herbs; serve with unsalted bread. Why it works: dilution lowers the salt, starch absorbs salty liquid, and acid, fat and sweetness rebalance what your tongue notices.'

MAX_CHARS = 780


def check(text: str) -> str:
    """Hold the text to the contest gate before writing anything."""
    text = text.strip()
    if not text:
        raise ValueError("text must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"text too long: {len(text)} > {MAX_CHARS} chars")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("text must be a single line, no tabs")
    return text


def main() -> None:
    text = check(TEXT)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
