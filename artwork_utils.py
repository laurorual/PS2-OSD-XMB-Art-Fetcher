"""Download and normalize artwork to the dimensions expected by OSD-XMB."""

from io import BytesIO
from pathlib import Path

import requests
from PIL import Image, ImageOps


ARTWORK_CONFIG = {
    "ICON0.PNG": {"size": (128, 128), "mode": "fit"},
    "PIC1.PNG": {"size": (640, 448), "mode": "fill"},
}

try:
    RESAMPLE_FILTER = Image.Resampling.LANCZOS
except AttributeError:  # Pillow < 9.1
    RESAMPLE_FILTER = Image.LANCZOS


def resize_artwork(image, filename):
    """Return an RGBA image with the exact OSD-XMB dimensions."""
    name = Path(filename).name.upper()
    if name not in ARTWORK_CONFIG:
        raise ValueError("Unsupported OSD-XMB artwork filename: {}".format(filename))

    config = ARTWORK_CONFIG[name]
    target_size = config["size"]
    image = image.convert("RGBA")

    if config["mode"] == "fit":
        resized = ImageOps.contain(image, target_size, method=RESAMPLE_FILTER)
        canvas = Image.new("RGBA", target_size, (0, 0, 0, 0))
        offset = (
            (target_size[0] - resized.width) // 2,
            (target_size[1] - resized.height) // 2,
        )
        canvas.alpha_composite(resized, dest=offset)
        return canvas

    return ImageOps.fit(
        image,
        target_size,
        method=RESAMPLE_FILTER,
        centering=(0.5, 0.5),
    )


def save_artwork_image(image_data, output_path):
    """Resize downloaded image bytes and save them as an optimized PNG."""
    with Image.open(BytesIO(image_data)) as source:
        source.load()
        resized = resize_artwork(source, output_path)
        resized.save(str(output_path), format="PNG", optimize=True)


def download_and_save_artwork(url, output_path):
    """Download one artwork image, validate it, resize it, and save it."""
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    save_artwork_image(response.content, output_path)
