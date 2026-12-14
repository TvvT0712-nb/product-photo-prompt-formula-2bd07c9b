"""Drop the studio product-photo prompt recipe at /output/entry.txt."""

from pathlib import Path

RECIPE = (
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

ENTRY = RECIPE


def emit(path=Path("/output/entry.txt")):
    """Persist the recipe, making the output folder when needed."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(RECIPE, encoding="utf-8")
    return path


def slots():
    """List the photographic choices the recipe pins down."""
    return ["framing", "background", "lighting", "style", "avoid"]


def swap(product):
    """Fill the product slot with a concrete name and material."""
    return RECIPE.replace("[PRODUCT=name+material+colour]", product)


def example():
    """Return only the worked candle-jar example from the recipe."""
    return RECIPE.split("EXAMPLE: ", 1)[1]


def background_for(product_colour):
    """White goods need grey sweep so edges stay visible."""
    return "pale-grey" if product_colour == "white" else "matte-white"


def lighting_ratio():
    """Key light dominates fill by three to one in this recipe."""
    return (3, 1)


def frame_share():
    """Product occupies three quarters of the square frame."""
    return 0.75


write_entry = emit

if __name__ == "__main__":
    emit()
