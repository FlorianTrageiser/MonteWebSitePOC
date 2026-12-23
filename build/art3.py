"""Zeichnungen (SVG) für die Entwürfe 6 bis 8. Licht kommt immer von links oben."""
import json
import os


# ---------- Entwurf 6: Zahlenstangen ----------

def rod(n, cls="", total=10):
    """Eine Zahlenstange aus n Feldern, abwechselnd rot und blau."""
    return (f'<span class="rod {cls}" style="--n:{n};--t:{total}" aria-hidden="true">'
            + "<i></i>" * n + "</span>")


# ---------- Entwurf 7: Landschaft ----------

def tree(x, y, s=1.0, a="#3f8f5b", b="#2f7549"):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="14" cy="2" rx="34" ry="5" fill="#1d4a3a" opacity=".22"/>'
            f'<path d="M-4 2V-40H4V2Z" fill="#7a4e33"/><path d="M0-104c22 0 34 18 32 38 0 20-14 32-32 32s-32-12-32-32c-2-20 10-38 32-38Z" fill="{a}"/>'
            f'<path d="M6-104c18 2 28 20 26 38 0 20-14 32-32 32-8 0-14-2-19-6 26-4 36-34 25-64Z" fill="{b}"/></g>')


def kid(x, y, s, shirt, skin="#e9b48f", hair="#4b2e20", arms="M-13-34L0-26L14-38"):
    return (f'<g transform="translate({x} {y}) scale({s})" stroke-linecap="round" stroke-linejoin="round" fill="none">'
            f'<path d="M-6 0L-2-16L7-1" stroke="#22305a" stroke-width="6"/><path d="{arms}" stroke="{shirt}" stroke-width="6"/>'
            f'<path d="M0-28V-17" stroke="{shirt}" stroke-width="13"/><circle cy="-45" r="9" fill="{skin}"/>'
            f'<path d="M-9-45a9 9 0 0 1 18 0c-4-4-12-5-18 0Z" fill="{hair}"/></g>')


def windows(xs, y, w, h, lit):
    f = "#ffd672" if lit else "#d8eef6"
    s = "#f2ad3c" if lit else "#a9d3e4"
    return "".join(
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}"/><path d="M{x+w} {y}v{h}h-{w}Z" fill="{s}" opacity=".6"/>'
        f'<path d="M{x+w/2} {y}v{h}M{x} {y+h*.36}h{w}" stroke="#fff" stroke-width="3"/>' for x in xs)


def kinderhaus(lit=False):
    slats = "".join(f'<path d="M{x} 598v112" stroke="#a9683a" stroke-width="2" opacity=".55"/>' for x in range(436, 716, 12))
    grass = "".join(f'<path d="M{x} 588q{d} -14 {d*2} -{h}" stroke="#4f9d57" stroke-width="4" fill="none" stroke-linecap="round"/>'
                    for x, d, h in [(432, -2, 18), (452, 3, 22), (481, -3, 17), (509, 2, 24), (540, 3, 18), (566, -2, 23),
                                    (598, 3, 19), (625, -3, 22), (655, 2, 18), (684, 3, 23), (706, -2, 17)])
    return (f'<g><path d="M420 712h380l-40 16H440Z" fill="#1d4a3a" opacity=".22"/>{grass}'
            f'<path d="M424 598h296v114H424Z" fill="#cf8a51"/><path d="M640 598h80v114h-80Z" fill="#b87340"/>{slats}'
            f'<path d="M412 584h320v16H412Z" fill="#5cab60"/><path d="M412 594h320v8H412Z" fill="#f6ead6"/>'
            + windows([442, 508, 574], 620, 52, 58, lit) +
            f'<path d="M652 624h44v88h-44Z" fill="{"#ffc24d" if lit else "#e2372c"}"/><circle cx="688" cy="670" r="3" fill="#fff"/>'
            f'<path d="M430 690h206" stroke="#f6ead6" stroke-width="5"/><path d="M436 690v22M476 690v22M516 690v22M556 690v22M596 690v22M632 690v22" stroke="#f6ead6" stroke-width="4"/></g>')


def schule(lit=False):
    return ('<g><path d="M856 700h400l-60 18H880Z" fill="#1d4a3a" opacity=".22"/>'
            '<path d="M860 560h300v142H860Z" fill="#fff6e6"/><path d="M1160 560l54 10v132h-54Z" fill="#e6d3b6"/>'
            '<path d="M842 564l44-78h250l46 78Z" fill="#d1493b"/><path d="M1136 486l46 78 42 8-52-78Z" fill="#a93429"/>'
            '<path d="M972 486l44-52 44 52v78h-88Z" fill="#fff6e6"/><path d="M960 494l56-66 56 66-10 6-46-54-46 54Z" fill="#a93429"/>'
            f'<circle cx="1016" cy="496" r="17" fill="{"#ffd672" if lit else "#fff"}" stroke="#d1493b" stroke-width="4"/><path d="M1016 486v10l7 5" stroke="#22305a" stroke-width="3" fill="none"/>'
            + windows([878, 926, 1066, 1114], 588, 34, 42, lit) + windows([878, 926, 1066, 1114], 646, 34, 38, lit) +
            f'<path d="M990 624a26 26 0 0 1 52 0v78h-52Z" fill="#1f5fa8"/><path d="M1016 600v102" stroke="#174a85" stroke-width="3"/></g>')


def bus(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="70" cy="2" rx="80" ry="6" fill="#1d4a3a" opacity=".25"/>'
            '<path d="M0-12V-58q0-10 10-10H122q12 0 15 14l5 22v20Z" fill="#f4b62c"/><path d="M0-26H140l2 6v8H0Z" fill="#d9951a"/>'
            '<path d="M10-58h22v20H10ZM38-58h22v20H38ZM66-58h22v20H66ZM96-58h24q6 0 8 8l3 12H96Z" fill="#dff1f7"/>'
            '<g fill="#22305a"><circle cx="30" cy="-8" r="11"/><circle cx="112" cy="-8" r="11"/></g><g fill="#fff"><circle cx="30" cy="-8" r="4"/><circle cx="112" cy="-8" r="4"/></g></g>')


def landscape(mode="morgen", box=None, cls="scene", label=""):
    """Landschaft mit Kinderhaus und Schule. mode: morgen, tag, abend.

    Ohne box richtet sich die Größe nur nach der Höhe. Links und rechts läuft die
    Landschaft gespiegelt weiter, damit sie auch breite Bildschirme füllt."""
    p = {
        "morgen": dict(alp="#e3a99c", alp2="#d08f92", snow="#fff0e2", h1="#b9c78a", h2="#8fb972", h3="#67a45d", h4="#3b7846", path="#f8dfae", sun="#fff3c9", glow="#ffe2a0"),
        "tag": dict(alp="#9cc7de", alp2="#7fb2cf", snow="#ffffff", h1="#bcd98a", h2="#93c86f", h3="#66ae5c", h4="#45955a", path="#f9e6bb", sun="#fff7cf", glow="#fff0a8"),
        "abend": dict(alp="#3d4684", alp2="#343c76", snow="#8b8fc0", h1="#33507a", h2="#294669", h3="#203a5a", h4="#182e4a", path="#6d6b8d", sun="#fdf3d2", glow="#5b62a6"),
    }[mode]
    lit = mode == "abend"
    ta, tb = ("#2a5560", "#1f4350") if lit else ("#3f8f5b", "#2f7549")
    sx, sy = {"morgen": (1290, 372), "tag": (800, 120), "abend": (1230, 330)}[mode]
    stars = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff"/>' for x, y, r in
                    [(90, 90, 3), (240, 190, 2), (380, 70, 2.5), (520, 230, 2), (640, 110, 3), (790, 210, 2), (900, 60, 2.5), (1040, 160, 2), (1400, 90, 3), (1510, 240, 2)]) if lit else ""
    kids = "" if lit else (kid(778, 744, 1.05, "#e2372c") + kid(822, 738, 1.05, "#1f5fa8", "#c98d66", "#2b1b14", "M-14-24L0-27L13-42")
                           + kid(700, 776, 1.2, "#f4b62c", "#f0c3a2", "#a8602c", "M-15-38L0-27L12-20")
                           + kid(1090, 762, 1.15, "#8a4f9e", "#8d5a3b", "#1d120d"))
    beds = "".join(f'<path d="M{1230+i*46} 842q24-52 {70-i*4}-82" stroke="#6b4a35" stroke-width="15" fill="none" stroke-linecap="round"/>'
                   f'<path d="M{1230+i*46} 838q24-52 {70-i*4}-80" stroke="#7fc05f" stroke-width="7" stroke-dasharray="1 15" stroke-linecap="round" fill="none"/>' for i in range(6)) if not lit else ""
    aria = f'role="img" aria-label="{label}"' if label else 'aria-hidden="true"'
    ident = f"land-{mode}"
# Jede Ebene überlappt etwas weiter als die dahinter, damit keine Nahtlinie sichtbar wird.
    wings = "".join(f'<use href="#{ident}{part}" transform="translate({x} 0) scale(-1 1)"/>'
                    for n, part in enumerate(("", "-vorn", "-nah"), 1) for x in (2 * n, 3200 - 2 * n)) if not box else ""
    view = f'viewBox="{box}" preserveAspectRatio="xMidYMax slice"' if box else 'viewBox="700 0 200 900" preserveAspectRatio="xMidYMax meet"'
    return f'''<svg class="{cls}" {view} {aria}>
<circle cx="{sx}" cy="{sy}" r="150" fill="{p['glow']}" opacity=".45"/><circle cx="{sx}" cy="{sy}" r="78" fill="{p['sun']}"/><g id="{ident}">{stars}
<path d="M0 520L90 440L150 474L262 380L330 446L420 402L520 476L640 392L716 452L820 370L930 458L1030 410L1120 470L1236 392L1340 464L1440 412L1600 500V640H0Z" fill="{p['alp']}"/>
<path d="M262 380L330 446L300 440L282 456L262 424L236 444L214 420ZM820 370L880 418L850 414L832 436L812 408L786 424L772 409ZM1236 392L1290 430L1258 428L1240 448L1220 422L1196 419ZM640 392L678 422L652 420L636 436L618 414L606 415Z" fill="{p['snow']}"/>
<path d="M0 540Q200 470 420 530T860 510T1260 530T1600 500V700H0Z" fill="{p['alp2']}" opacity=".55"/>
<path d="M0 590Q260 520 560 580T1120 560T1600 570V760H0Z" fill="{p['h1']}"/>
<path d="M0 660Q180 600 460 640T980 640T1600 620V900H0Z" fill="{p['h2']}"/></g>
{tree(352, 668, .9, ta, tb)}{tree(398, 700, 1.15, ta, tb)}{tree(806, 672, .8, ta, tb)}{tree(1262, 676, 1.0, ta, tb)}{tree(1316, 700, 1.25, ta, tb)}
{kinderhaus(lit)}{schule(lit)}
<g id="{ident}-vorn"><path d="M0 740Q300 690 640 712T1240 700T1600 720V900H0Z" fill="{p['h3']}"/></g>
<path d="M672 710Q690 750 790 760T1010 700H1032Q1010 770 860 790T640 900H470Q560 800 690 778T650 710Z" fill="{p['path']}"/>
{kids}{bus(1130, 742, .8) if not lit else ''}
<path d="M0 800Q180 750 420 800T860 872Q1200 770 1600 790V901H0Z" fill="{p['h4']}" id="{ident}-nah"/>
{wings}
{beds}{tree(120, 826, 1.9, ta, tb)}{tree(236, 846, 1.35, ta, tb)}{tree(1528, 830, 1.8, ta, tb)}
</svg>'''


def hill(color, flip=False):
    """Hügelkante als Übergang zum nächsten Abschnitt."""
    d = "M0 60Q360-20 760 40T1600 20V101H0Z" if not flip else "M0 20Q420 90 820 34T1600 60V101H0Z"
    return f'<svg class="hill" viewBox="0 0 1600 100" preserveAspectRatio="none" aria-hidden="true"><path d="{d}" fill="{color}"/></svg>'


def beet():
    """Gemüse vom Schulacker."""
    def carrot(x, s):
        return (f'<g transform="translate({x} 128) scale({s})"><path d="M0-8C-14-46-30-52-34-70M0-8C-2-46-4-60 2-84M0-8C12-42 26-50 34-66" stroke="#2f8a4d" stroke-width="8" fill="none" stroke-linecap="round"/>'
                '<path d="M-22 0q22-16 44 0Q18 70 0 118Q-18 70-22 0Z" fill="#ef7d22"/><path d="M4-7q12 1 18 7Q18 70 0 118Q14 60 4-7Z" fill="#cf5f12"/><path d="M-16 22h14M-10 46h12M-12 66h8" stroke="#cf5f12" stroke-width="3" stroke-linecap="round"/></g>')
    return ('<svg class="beet" viewBox="0 0 640 260" role="img" aria-label="Möhren und Rote Bete wachsen im Schulacker">'
            '<path d="M0 122Q160 104 320 122T640 118V260H0Z" fill="#7b4a30"/><path d="M0 186Q200 168 380 190T640 182V260H0Z" fill="#643a25"/>'
            + carrot(84, 1) + carrot(196, .8) + carrot(556, .95) +
            '<g transform="translate(380 128)"><path d="M0 0C-20-40-50-46-54-78M0 0C0-40 0-60 4-96M0 0C20-36 44-44 52-74" stroke="#b1264f" stroke-width="8" fill="none" stroke-linecap="round"/>'
            '<path d="M-54-78c-20-14-12-40 8-42 14 12 14 32-8 42ZM4-96c-22-14-16-36 0-42 18 8 20 30 0 42ZM52-74c-10-20 4-38 22-36 8 18-2 34-22 36Z" fill="#3b9a55"/>'
            '<path d="M0-6c42 0 54 24 50 46-4 26-32 36-46 66h-6c-12-30-42-42-48-66-4-22 8-46 50-46Z" fill="#a31f4a"/><path d="M10-5c34 2 44 26 40 45-4 26-32 36-46 66C10 70 40 40 10-5Z" fill="#7d1437"/></g></svg>')


# ---------- Entwurf 8: Material im Regal ----------

# Breite und Höhe der gerechneten 3D-Bilder (siehe render3d/material.py)
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "material", "groessen.json")) as _f:
    MATERIAL = json.load(_f)


def material(name):
    """3D-Bild eines Materials. Dekorativ, denn der Name steht daneben."""
    w, h = MATERIAL[name]
    return f'<img class="m" src="../assets/material/{name}.webp" width="{w}" height="{h}" alt="">'
