"""Weltkarte in den Montessori-Kontinentfarben als Textur für den Globus.

Aufruf: globus_textur.py laender.json ziel.png
Farben: Nordamerika orange, Südamerika rosa, Europa rot, Afrika grün,
Asien gelb, Australien/Ozeanien braun, Antarktis weiß, Meere blau.
"""
import json
import sys

from PIL import Image, ImageChops, ImageDraw

W, H, S = 4096, 2048, 2
COL = {"NA": "#ee7f22", "SA": "#ee86a8", "EU": "#d6282a", "AF": "#2f9447", "AS": "#f5c723", "OC": "#8a5230", "AN": "#f6f3ec"}
SEA = "#2a78bd"
EXTRA = {"N. Cyprus": "AS", "Somaliland": "AF", "Kosovo": "EU", "Siachen Glacier": "AS", "Indian Ocean Ter.": "OC", "Ashmore and Cartier Is.": "OC"}


def continent(c, lon):
    if c["name"] == "France" and lon < -40:
        return "SA" if lon > -56 else "NA"
    if not c["r"]:
        return EXTRA.get(c["name"], "AS")
    region, sub, _ = c["r"]
    if region == "Americas":
        return "SA" if sub == "South America" else "NA"
    return {"Europe": "EU", "Africa": "AF", "Asia": "AS", "Oceania": "OC", "Antarctic": "AN"}[region]


def main(src, dst):
    im = Image.new("RGB", (W * S, H * S), SEA)
    d = ImageDraw.Draw(im)
    px = lambda p: ((p[0] + 180) / 360 * W * S, (90 - p[1]) / 180 * H * S)  # noqa: E731
    for c in json.load(open(src)):
        for poly in c["p"]:
            ring = poly[0]
            lon = sum(p[0] for p in ring) / len(ring)
            k = continent(c, lon)
            # Ringe über die Datumsgrenze auseinanderziehen und versetzt noch einmal zeichnen
            flat = [list(ring[0])]
            for p in ring[1:]:
                x = p[0]
                while c["name"] != "Antarctica" and x - flat[-1][0] > 180:
                    x -= 360
                while c["name"] != "Antarctica" and x - flat[-1][0] < -180:
                    x += 360
                flat.append([x, p[1]])
            copies = [[px((x + o, y)) for x, y in flat] for o in (-360, 0, 360)]
            if c["name"] == "Russia":
                # Ural (60° Ost) trennt Europa und Asien
                mask = Image.new("L", im.size, 0)
                for pts in copies:
                    ImageDraw.Draw(mask).polygon(pts, fill=255)
                x = px((60, 0))[0]
                far = px((-168, 0))[0]
                east = Image.new("L", im.size, 0)
                e = ImageDraw.Draw(east)
                e.rectangle((x, 0, W * S, H * S), fill=255)
                e.rectangle((0, 0, far, H * S), fill=255)
                im.paste(COL["EU"], (0, 0), mask)
                im.paste(COL["AS"], (0, 0), ImageChops.multiply(mask, east))
            else:
                for pts in copies:
                    d.polygon(pts, fill=COL[k])
    d.rectangle((0, px((0, -84))[1], W * S, H * S), fill=COL["AN"])
    im.resize((W, H), Image.LANCZOS).save(dst)


main(*sys.argv[1:3])
