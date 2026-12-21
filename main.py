#!/usr/bin/env python3
"""Kitchen perfumery: an inspired-by Good Girl recipe, written to a file.

Only the seven public notes are used. The scent concentrate is 6.0 g in
24.0 g of perfumer's alcohol, a 30 g batch at about 20% strength.
"""
import os
from pathlib import Path

# name, material, grams -- grouped heart, middle, base
INGREDIENTS = [
    ("Tuberose absolute", 1.2),
    ("Jasmine sambac absolute", 1.0),
    ("Coffee absolute", 0.8),
    ("Cacao absolute", 0.7),
    ("Almond, diluted bitter almond oil", 0.8),
    ("Tonka bean absolute", 0.8),
    ("Vanilla absolute", 0.7),
]
ALCOHOL_G = 24.0


def recipe_text() -> str:
    scent_g = sum(g for _, g in INGREDIENTS)
    batch_g = scent_g + ALCOHOL_G
    rows = [
        "Good Girl, Inspired - Kitchen Perfumery",
        f"One {batch_g:.0f} g bottle, ~{round(100 * scent_g / batch_g)}% parfum.",
        "",
        "Weigh on a 0.1 g kitchen scale, straight into a clean glass bottle:",
        "Heart: tuberose absolute 1.2 g, jasmine sambac absolute 1.0 g.",
        "Middle: coffee absolute 0.8 g, cacao absolute 0.7 g.",
        "Base: almond (diluted bitter almond oil) 0.8 g, "
        "tonka bean absolute 0.8 g, vanilla absolute 0.7 g.",
        f"Then perfumer's alcohol {ALCOHOL_G:.1f} g - carrier only, "
        "not an eighth scent note.",
        f"Total {batch_g:.1f} g (6.0 g scent + 24.0 g alcohol).",
        "",
        "Mixing: gloves on, away from flame and heat. Swirl the seven "
        "scent materials for a minute, add alcohol slowly, swirl until "
        "clear. Cap and label with name and date.",
        "Maceration and curing: rest 4 weeks in a dark, cool cupboard; "
        "shake gently daily in week one, then leave still. Sniff a paper "
        "strip weekly as coffee/cacao soften into the florals.",
        "Patch-test safety: 1 drop inside the elbow, wait 24 hours before "
        "wearing; stop if red or itchy. Never ingest; keep off broken "
        "skin, away from eyes, children and pets.",
    ]
    return "\n".join(rows)


def check(text: str) -> None:
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"recipe is {len(text)} characters, limit is 1000")
    low = text.lower()
    for note in ("almond", "coffee", "tuberose", "jasmine sambac",
                 "tonka bean", "cacao", "vanilla"):
        if note not in low:
            raise ValueError(f"missing public note: {note}")
    for grams in ("1.2 g", "1.0 g", "0.8 g", "0.7 g", "24.0 g"):
        if grams not in text:
            raise ValueError(f"missing amount: {grams}")
    for step in ("maceration", "4 weeks", "patch-test", "24 hours"):
        if step not in low:
            raise ValueError(f"missing step: {step}")


def main() -> None:
    text = recipe_text()
    check(text)
    target = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} characters to {target}")


if __name__ == "__main__":
    main()
