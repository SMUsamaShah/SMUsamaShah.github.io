#!/usr/bin/env python3
"""Make a static catalogue thumbnail from a real screenshot or project image.

Requires Pillow. This is an authoring helper; the website has no build step.
"""

import argparse
import io
from pathlib import Path

from PIL import Image, ImageOps


WIDTH, HEIGHT = 640, 360
MAX_BYTES = 100_000


def make_thumbnail(source, destination, frame=0, crop=None):
    with Image.open(source) as original:
        original.seek(frame)
        image = ImageOps.exif_transpose(original).convert("RGBA")
    if crop:
        image = image.crop(crop)
    background = image.getpixel((0, 0))[:3]
    opaque = Image.new("RGB", image.size, background)
    opaque.paste(image, mask=image.getchannel("A"))
    scaled = ImageOps.contain(opaque, (WIDTH, HEIGHT), Image.Resampling.LANCZOS)
    canvas = Image.new("RGB", (WIDTH, HEIGHT), background)
    canvas.paste(scaled, ((WIDTH - scaled.width) // 2, (HEIGHT - scaled.height) // 2))
    for quality in (82, 76, 68, 60, 50, 40):
        buffer = io.BytesIO()
        canvas.save(buffer, format="WEBP", quality=quality, method=6)
        data = buffer.getvalue()
        if len(data) <= MAX_BYTES:
            Path(destination).parent.mkdir(parents=True, exist_ok=True)
            Path(destination).write_bytes(data)
            return len(data)
    raise ValueError(f"Thumbnail exceeds {MAX_BYTES:,} bytes")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--frame", type=int, default=0, help="Select one frame of an animation")
    args = parser.parse_args()
    if args.destination.suffix.lower() != ".webp":
        parser.error("destination must end in .webp")
    size = make_thumbnail(args.source, args.destination, frame=args.frame)
    print(f"{args.destination}: {WIDTH} x {HEIGHT}, {size:,} bytes, static WebP")
