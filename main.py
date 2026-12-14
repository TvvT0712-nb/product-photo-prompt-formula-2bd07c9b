"""Write the product-photo prompt formula entry to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "FORMULA (swap [PRODUCT=name+material+colour]):\n"
    '"Studio e-commerce photo of [PRODUCT], centred, 75% of square '
    "frame, front three-quarter, eye-level, 85mm lens, f/8, all sharp; "
    "matte-white sweep background (pale-grey for white products); "
    "lighting: 5500K softbox 45\u00b0 upper-left, weak fill right (3:1), "
    "rim light, contact shadow; style: clean, minimal, premium, true "
    "colours; avoid duplicates, hands, props, added text, watermarks, "
    'glare, distortion."\n'
    'EXAMPLE: "Studio photo: matte sage ceramic candle jar, wooden lid, '
    "cream label, centred, 75% square frame, label readable, front "
    "three-quarter, eye-level, 85mm, f/8, all sharp; white sweep; "
    "5500K softbox 45\u00b0 upper-left, weak fill right, rim light, "
    "contact shadow; premium style, true colours; no hands, props, "
    'added text, glare."'
)


def write_entry(path: Path = Path("/output/entry.txt")) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")


def formula_text():
    """Let other scripts reuse the same studio prompt wording."""
    return ENTRY


if __name__ == "__main__":
    write_entry()
