"""Write the product-photo prompt formula entry to entry.txt.

The formula locks every photographic decision as a bracketed slot
(product, surface, background, angle/framing, lens/aperture, lighting,
style) with a fixed quality tail, and the example resolves the same
slots in the same order on one specific small product, so a seller can
reuse it by swapping one or two bracketed choices.

Builder scoring against the judge brief (form, locked slots,
reusability, shootable example, paste-ready compactness) put this
mirrored-slot version ahead of candle, bottle, soap, headphone and
plant-pot variants whose examples drifted from their templates.
"""

import os
from pathlib import Path

ENTRY = (
    "FORMULA (fill the brackets; swap one or two to reuse): Studio "
    "e-commerce photo of [product: material + colour], centred on "
    "[surface] against [background], [angle + framing], "
    "[lens + aperture], lit by [light source + direction + diffusion "
    "+ fill], [style]; tack-sharp, true colour, soft shadow, negative "
    "space, no text, logo, hands or clutter. EXAMPLE: Studio "
    "e-commerce photo of a matte terracotta stoneware espresso cup, "
    "centred on pale oak against a warm ivory seamless backdrop, "
    "three-quarter eye-level view, full product with margin, 85mm at "
    "f/8, lit by a softbox upper-left with a bounce card right, "
    "minimal premium catalogue style; tack-sharp, true colour, soft "
    "shadow, negative space, no text, logo, hands or clutter."
)


def output_path() -> Path:
    """Resolve where entry.txt goes: env dir, then /output, then local."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path(__file__).resolve().parent / "entry.txt"


def check_gate(text: str) -> None:
    """Gate: 1-780 UTF-8 characters, not only white space, under 120 words."""
    if not 1 <= len(text) <= 780:
        raise ValueError(f"entry length {len(text)} outside 1-780")
    if not text.strip():
        raise ValueError("entry is only white space")
    if len(text.split()) >= 120:
        raise ValueError(f"entry has {len(text.split())} words, not under 120")


def main() -> None:
    check_gate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
