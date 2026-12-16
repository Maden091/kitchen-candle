"""DIY Candle Recipe inspired by Mahogany Teakwood."""

import os
import sys

RECIPE = """Woodland Hearth: Inspired-by Mahogany Teakwood DIY Candle (Original Recipe)
Notes: rich mahogany, black teakwood, dark oak, frosted lavender

Materials (1x 250ml / 75mm glass jar):
- 190g natural soy wax flakes
- 15g fragrance oil blend (7.3% load)
- 1x CD-10 cotton wick with tab + wick sticker

Steps:
1. Center the CD-10 cotton wick in the clean 75mm jar and secure with a wick sticker.
2. Melt 190g soy wax in a double boiler to 85C (185F), stirring gently.
3. Remove from heat and cool to 65C (149F). Add 15g fragrance oil and stir slowly for 2 minutes.
4. Let wax cool to 58C (136F), then pour steadily into the jar, leaving 12mm headspace.
5. Keep the wick centered with a clothespin while cooling at room temperature.

Cure: Let cure undisturbed for 7 days before first lighting for best scent throw.
Safety: Trim wick to 5mm before each burn and never leave a lit candle unattended."""


REQUIRED_NOTES = (
    "rich mahogany",
    "black teakwood",
    "dark oak",
    "frosted lavender",
)


def validate_recipe(text: str) -> None:
    if len(text) > 1000:
        raise ValueError(f"Output exceeds 1000 characters: {len(text)}")
    lowered = text.lower()
    missing = [note for note in REQUIRED_NOTES if note not in lowered]
    if missing:
        raise ValueError(f"Missing required scent notes: {', '.join(missing)}")


def main() -> int:
    output = RECIPE.strip()
    validate_recipe(output)
    print(output)

    output_path = "/output/entry.txt"
    try:
        if os.path.isdir("/output") and os.access("/output", os.W_OK):
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(output + "\n")
    except OSError:
        pass

    return 0


if __name__ == "__main__":
    sys.exit(main())
