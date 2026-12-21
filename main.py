#!/usr/bin/env python3
"""Good Girl, Inspired — a kitchen perfumery recipe writer.

Writes one <=1000-character inspired-by perfume recipe to /output/entry.txt,
using only the public Good Girl notes: almond, coffee, tuberose,
jasmine sambac, tonka bean, cacao and vanilla.
"""
import os
from pathlib import Path

# (note, form, grams, role) — a 6.0 g fragrance concentrate.
NOTES = [
    ("Tuberose", "absolute", 1.2, "bright floral heart"),
    ("Jasmine sambac", "absolute", 1.0, "bright floral heart"),
    ("Coffee", "absolute", 0.8, "warm middle"),
    ("Cacao", "absolute", 0.7, "warm middle"),
    ("Almond", "bitter almond oil, diluted", 0.8, "sweet base"),
    ("Tonka bean", "absolute", 0.8, "sweet base"),
    ("Vanilla", "absolute", 0.7, "sweet base"),
]
CARRIER_GRAMS = 24.0  # perfumer's alcohol: carrier only, not a scent note


def build_recipe() -> str:
    concentrate = round(sum(g for _, _, g, _ in NOTES), 1)
    total = round(concentrate + CARRIER_GRAMS, 1)
    strength = round(100 * concentrate / total)
    lines = [
        f"Good Girl, Inspired — Kitchen Perfumery ({total:.0f} g batch, ~{strength}% parfum)",
        "",
        "Weigh into a glass bottle (kitchen scale, 0.1 g):",
    ]
    roles = []
    for note, form, grams, role in NOTES:
        if role not in roles:
            roles.append(role)
    for role in roles:
        parts = [f"{n} ({f}) {g:.1f} g" if n == "Almond" else f"{n} {f} {g:.1f} g"
                 for n, f, g, r in NOTES if r == role]
        lines.append(" · ".join(parts) + f" — {role}")
    lines += [
        f"Perfumer's alcohol {CARRIER_GRAMS:.1f} g (carrier only, not a scent note)",
        f"Total {total:.1f} g.",
        "",
        "Mix: gloves on, no flame or heat nearby. Add the scent ingredients "
        "first, swirl 1 minute, then pour in alcohol slowly and swirl "
        "again. Cap tightly, label with name and date.",
        "Macerate: keep in a dark, cool cupboard 4 weeks; shake gently once "
        "a day the first week, then leave still. Test on a paper strip "
        "weekly — coffee/cacao soften and the florals bloom.",
        "Safety: patch-test 1 drop on inner elbow, wait 24 hours; stop if "
        "red or itchy. Never ingest, keep off broken skin and away from "
        "eyes, children and pets. Spray on skin or clothes only after curing.",
    ]
    return "\n".join(lines)


def validate(text: str) -> None:
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} characters"
    lowered = text.lower()
    for note, _, grams, _ in NOTES:
        assert note.lower() in lowered, f"missing note {note}"
        assert f"{grams:.1f} g" in text, f"missing grams for {note}"
    for required in ("macerate", "4 weeks", "patch-test", "24 hours"):
        assert required in lowered, f"missing {required}"


def main() -> None:
    text = build_recipe()
    validate(text)
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} characters to {out}")


if __name__ == "__main__":
    main()
