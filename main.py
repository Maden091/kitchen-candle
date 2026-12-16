#!/usr/bin/env python3
"""Kitchen Candle: An Inspired-by Mahogany Teakwood Recipe (v2)."""

from pathlib import Path
import re
import sys

RECIPE = (
    "INSPIRED-BY MAHOGANY TEAKWOOD CANDLE (Original DIY Blend, Not Proprietary)\n"
    "Inspired by Bath & Body Works Mahogany Teakwood using only its four public notes.\n"
    "Jar & Wick: 235 mL (8 oz) heat-safe glass jar, 7.5 cm (3 in) dia; 1x CD-12 cotton wick.\n"
    "Batch Math: 200 g soy-coconut wax + 18 g fragrance oil (9% of wax) = 218 g total fill.\n"
    "Scent Pyramid (18 g = 100%):\n"
    "- Top (15% | 2.7 g): Frosted lavender (crisp herbal lift)\n"
    "- Heart (30% | 5.4 g): Black teakwood (dry, smoky timber)\n"
    "- Base (55% | 9.9 g): Rich mahogany (35% | 6.3 g) + Dark oak (20% | 3.6 g)\n"
    "Steps (use 0.1 g scale & thermometer):\n"
    "1. Center wick in clean, dry jar with a wick sticker and centering tool.\n"
    "2. Melt 200 g wax in a double boiler to 85C (185F).\n"
    "3. Cool to 65C (149F), add 18 g fragrance, stir gently 2 min.\n"
    "4. Pour slowly at 58C (136F); cool undisturbed 24 hr at 21C (70F).\n"
    "Cure & Burn: Cure 14 days lidded. First burn: 3-4 hr to full melt pool.\n"
    "Safety: Trim wick to 6 mm (1/4 in) each burn; max 4 hr; never leave unattended."
)

REQUIRED_NOTES = (
    "rich mahogany",
    "black teakwood",
    "dark oak",
    "frosted lavender",
)


def validate_recipe(text: str) -> None:
    if len(text) > 1000:
        raise ValueError(f"Recipe exceeds 1000 chars ({len(text)})")
    lower = text.lower()
    missing = [note for note in REQUIRED_NOTES if note not in lower]
    if missing:
        raise ValueError(f"Missing required notes: {', '.join(missing)}")
    # Verify the four note percentages (Top 15%, Heart 30%, Base 35% + 20%) sum to 100
    note_pcts = [
        int(m)
        for m in re.findall(
            r"(?:Top|Heart|Rich mahogany|Dark oak)\s*\((\d+)%", text
        )
    ]
    if len(note_pcts) != 4 or sum(note_pcts) != 100:
        raise ValueError(f"Note percentages must sum to 100, got {note_pcts}")


def main() -> int:
    validate_recipe(RECIPE)
    output_path = Path("/output/entry.txt")
    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(RECIPE, encoding="utf-8")
    except OSError:
        # Read-only filesystem outside /output or /output not writable in local runs
        pass
    sys.stdout.write(RECIPE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
