"""Beschneidet die gerechneten PNGs und legt sie als WebP mit Größenliste ab.

Aufruf: webp.py <png-ordner> <build/assets/material>
"""
import glob
import json
import os
import sys

from PIL import Image, ImageEnhance

src, dst = sys.argv[1:3]
# Ruhigere Farben: gleicher Farbton, weniger Sättigung. Holz am stärksten zurückgenommen.
HOLZ = ("brett", "brett-tief")


def ruhig(im, name):
    r, g, b, a = im.convert("RGBA").split()
    rgb = ImageEnhance.Color(Image.merge("RGB", (r, g, b))).enhance(.5 if name in HOLZ else .72)
    if name in HOLZ:
        rgb = ImageEnhance.Brightness(rgb).enhance(1.2)
    return Image.merge("RGBA", (*rgb.split(), a))


sizes = {}
for f in sorted(glob.glob(os.path.join(src, "*.png"))):
    name = os.path.basename(f)[:-4]
    im = ruhig(Image.open(f), name)
    if not name.startswith("perle-"):
        im = im.crop(im.getchannel("A").point(lambda a: 255 if a > 8 else 0).getbbox())
        sizes[name] = im.size
    im.save(os.path.join(dst, name + ".webp"), quality=90, method=6)
# Seitenwände des Regals: Vorderkante des Bretts, hochkant gestellt
b = Image.open(os.path.join(dst, "brett.webp")).convert("RGB")
w, h = b.size
b.crop((0, int(h * .45), w, int(h * .45) + 56)).resize((1200, 28)).rotate(90, expand=True).save(os.path.join(dst, "seite.webp"), quality=88)
with open(os.path.join(dst, "groessen.json"), "w") as out:
    json.dump(sizes, out, indent=1)
