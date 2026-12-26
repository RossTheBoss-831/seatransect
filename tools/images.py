"""Make the smaller WebP copies of the site's photos.

Run from anywhere after changing a photo: python tools/images.py
Needs Pillow (pip install pillow). Reads the .jpg files in the site's main
folder and writes img/<name>-<width>.webp.
"""
from pathlib import Path

from PIL import Image

SITE = Path(__file__).resolve().parent.parent
PHONE_WIDTHS = (480, 720)
WIDE_WIDTHS = (800, 1600)

for source in sorted(SITE.glob("*.jpg")):
    if source.name == "share.jpg":  # link preview, must stay a JPEG
        continue
    photo = Image.open(source).convert("RGB")
    widths = WIDE_WIDTHS if photo.width > photo.height else PHONE_WIDTHS
    for width in widths:
        height = round(photo.height * width / photo.width)
        copy = photo.resize((width, height), Image.Resampling.LANCZOS)
        target = SITE / "img" / f"{source.stem}-{width}.webp"
        copy.save(target, quality=80, method=6)
        print(f"{target.relative_to(SITE)}: {target.stat().st_size // 1024} KB")
