"""Studio product-photo prompt recipe, written to /output/entry.txt."""

from pathlib import Path

RECIPE = (
    "FORMULA [PRODUCT=name+material+colour]:\n"
    '"Studio e-commerce shot of [PRODUCT], centred, 75% of square '
    "frame, front three-quarter, eye-level, 85mm, f/8, all sharp; "
    "matte-white background sweep (pale-grey for white goods); "
    "5500K softbox "
    "45 degrees upper-left, weak right fill 3:1, rim light, contact "
    "shadow; style clean minimal premium, true colours; no duplicates, "
    'hands, props, text, watermark, glare, distortion."\n'
    'EXAMPLE: "Matte sage ceramic candle jar, wooden lid, cream '
    "label, centred 75% frame, label readable, front three-quarter, "
    "eye-level, 85mm f/8 sharp; white sweep; 5500K softbox upper-"
    "left, weak fill, rim light, contact shadow; premium true "
    'colour; no hands/props/text/glare."'
)

ENTRY = RECIPE


def emit(path=Path("/output/entry.txt")):
    """Persist the recipe, creating the output folder when needed."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(RECIPE, encoding="utf-8")
    return path


def slots():
    """Choices this recipe fixes so every listing looks consistent."""
    return ["framing", "backdrop", "lighting", "style", "exclusions"]


def swap(product):
    """Insert a concrete product description into the formula."""
    return RECIPE.replace("[PRODUCT = name + material + colour]", product)


write_entry = emit

if __name__ == "__main__":
    emit()
