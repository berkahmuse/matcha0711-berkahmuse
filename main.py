import os
from pathlib import Path

ENTRY = (
    "Bold Iced Matcha Latte: Sift 5g ceremonial matcha into a bowl. "
    "Add 15g of 75°C water and whisk to a glossy, lump-free paste. "
    "Add remaining 55g water (70g total) and whisk in a W motion 20 seconds until frothy. "
    "Stir 12g honey or sugar into 140g cold milk. Fill a glass with 100g ice, pour in milk, "
    "then pour matcha over the back of a spoon for clean layers. Stir before drinking. "
    "Tip: keep matcha:water at 1:14 and water at 70-80°C; hotter turns bitter, colder leaves clumps."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
