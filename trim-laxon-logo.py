# Trims the transparent padding off a logo so its visible edges are the image edges.
# Run from the project folder:  python trim-laxon-logo.py
from PIL import Image
path = "public/brand/laxon-logo.webp"
im = Image.open(path).convert("RGBA")
box = im.getchannel("A").point(lambda v: 255 if v > 10 else 0).getbbox()
print("size", im.size, "visible area", box)
im.crop(box).save(path, quality=100, lossless=True)
print("trimmed ->", Image.open(path).size)
