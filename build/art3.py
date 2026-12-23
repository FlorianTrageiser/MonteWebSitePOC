"""Zeichnungen (SVG) für die Entwürfe 6 bis 8. Licht kommt immer von links oben."""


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


def landscape(mode="morgen", box="0 0 1600 900", cls="scene", label=""):
    """Landschaft mit Kinderhaus und Schule. mode: morgen, tag, abend."""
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
    return f'''<svg class="{cls}" viewBox="{box}" preserveAspectRatio="xMidYMax slice" {aria}>
<circle cx="{sx}" cy="{sy}" r="150" fill="{p['glow']}" opacity=".45"/><circle cx="{sx}" cy="{sy}" r="78" fill="{p['sun']}"/>{stars}
<path d="M0 520L90 440L150 474L262 380L330 446L420 402L520 476L640 392L716 452L820 370L930 458L1030 410L1120 470L1236 392L1340 464L1440 412L1600 500V640H0Z" fill="{p['alp']}"/>
<path d="M262 380L330 446L300 440L282 456L262 424L236 444L214 420ZM820 370L880 418L850 414L832 436L812 408L786 424L772 409ZM1236 392L1290 430L1258 428L1240 448L1220 422L1196 419ZM640 392L678 422L652 420L636 436L618 414L606 415Z" fill="{p['snow']}"/>
<path d="M0 540Q200 470 420 530T860 510T1260 530T1600 500V700H0Z" fill="{p['alp2']}" opacity=".55"/>
<path d="M0 590Q260 520 560 580T1120 560T1600 570V760H0Z" fill="{p['h1']}"/>
<path d="M0 660Q180 600 460 640T980 640T1600 620V900H0Z" fill="{p['h2']}"/>
{tree(352, 668, .9, ta, tb)}{tree(398, 700, 1.15, ta, tb)}{tree(806, 672, .8, ta, tb)}{tree(1262, 676, 1.0, ta, tb)}{tree(1316, 700, 1.25, ta, tb)}
{kinderhaus(lit)}{schule(lit)}
<path d="M0 740Q300 690 640 712T1240 700T1600 720V900H0Z" fill="{p['h3']}"/>
<path d="M672 710Q690 750 790 760T1010 700H1032Q1010 770 860 790T640 900H470Q560 800 690 778T650 710Z" fill="{p['path']}"/>
{kids}{bus(1130, 742, .8) if not lit else ''}
<path d="M0 800Q180 750 420 800T860 872Q1200 770 1600 790V901H0Z" fill="{p['h4']}"/>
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

def cub(x, y, w, h, d, front, side, top):
    """Quader, x/y ist die linke untere vordere Ecke."""
    dx, dy = d * .45, d * .32
    return (f'<path d="M{x:.1f} {y:.1f}h{w:.1f}v{-h:.1f}h{-w:.1f}Z" fill="{front}"/>'
            f'<path d="M{x+w:.1f} {y:.1f}l{dx:.1f} {-dy:.1f}v{-h:.1f}l{-dx:.1f} {dy:.1f}Z" fill="{side}"/>'
            f'<path d="M{x:.1f} {y-h:.1f}l{dx:.1f} {-dy:.1f}h{w:.1f}l{-dx:.1f} {dy:.1f}Z" fill="{top}"/>')


def m_turm():
    out, y = "", 200.0
    for i in range(10, 0, -1):
        s = i * 3.45
        off = (10 - i) * 3.45 / 2
        out += cub(8 + off, y - (10 - i) * .55, s, s, s, "#ef8fa9", "#c75f80", "#fbbccb")
        y -= s
    return '<svg viewBox="0 0 66 200" class="m">' + out + "</svg>"


def m_globus():
    return '''<svg viewBox="0 0 150 200" class="m"><defs><radialGradient id="gl" cx=".34" cy=".28" r=".8"><stop offset="0" stop-color="#8fd0ee"/><stop offset=".55" stop-color="#2f86c4"/><stop offset="1" stop-color="#174f86"/></radialGradient><clipPath id="gc"><circle cx="75" cy="84" r="62"/></clipPath></defs>
<path d="M36 200q0-14 39-14t39 14Z" fill="#c98f55"/><path d="M75 186q39 0 39 14H92q0-10-17-14Z" fill="#a06b38"/><path d="M71 150h8v38h-8Z" fill="#a06b38"/>
<path d="M112 22a74 74 0 0 1-37 136" fill="none" stroke="#d8a468" stroke-width="7" stroke-linecap="round"/>
<circle cx="75" cy="84" r="62" fill="url(#gl)"/><g clip-path="url(#gc)"><path d="M58 70c8-5 20-3 27-1 7 1 13 2 16 7 3 6 6 9 13 10-3 8-13 12-14 20 0 8-4 14-9 19-5 6-11 5-13-2-2-8-5-13-4-20 0-6-4-8-11-7-8 1-14-5-13-13 0-5 3-10 8-13Z" fill="#d49a58"/>
<path d="M62 60c-1-6 5-9 8-13-2-4 3-9 8-13 6-5 15-6 25-6 14 0 28 8 40 22v26c-9 2-18-2-23-7-7-4-11 2-18-1-5-3-9-5-13-3-5 3-9-4-14 0-4 2-8 0-13-5Z" fill="#c4854a"/><path d="M8 40c9-6 22-12 28-7 4 5-6 12-8 19-2 6-12 9-20 12ZM16 84c10 0 17 8 14 18-3 9-8 17-9 26L6 104Z" fill="#c4854a"/></g>
<path d="M137 84A62 62 0 0 1 60 144Q118 134 121 42q16 18 16 42Z" fill="#0d2f55" opacity=".25"/></svg>'''


def m_perlen():
    def grid(x, y, nx, ny, r=5.2):
        return "".join(f'<circle cx="{x+i*2*r+r:.1f}" cy="{y+j*2*r+r:.1f}" r="{r}"/>' for j in range(ny) for i in range(nx))
    top = "".join(f'<circle cx="{8+i*10.4+5.2+(9-j)*3.6:.1f}" cy="{92-(9-j)*2.6:.1f}" r="5"/>' for j in range(10) for i in range(10))
    side = "".join(f'<circle cx="{112+4+k*3.6:.1f}" cy="{96+j*10.4+5.2-k*2.6-2:.1f}" r="4.6"/>' for k in range(9, -1, -1) for j in range(10))
    return ('<svg viewBox="0 0 230 200" class="m"><defs><radialGradient id="pe" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#fff0b0"/><stop offset=".45" stop-color="#efb630"/><stop offset="1" stop-color="#b87a10"/></radialGradient></defs>'
            f'<g fill="#a86f10">{side}</g><g fill="#f7d675">{top}</g><g fill="url(#pe)">{grid(8, 96, 10, 10)}{grid(172, 96, 1, 10)}{grid(206, 189.6, 1, 1)}</g></svg>')


def m_zylinder():
    knobs = ""
    for i in range(9):
        r = 5 + i * .75
        x = 18 + i * 21.5
        knobs += (f'<ellipse cx="{x}" cy="138" rx="{r+3}" ry="{(r+3)*.36:.1f}" fill="#e9c490" stroke="#b98750" stroke-width="1.5"/>'
                  f'<path d="M{x-2} 138v-10h4v10Z" fill="#a06b38"/><circle cx="{x}" cy="125" r="{4+i*.25}" fill="#b87a44"/><circle cx="{x-1.4}" cy="123.4" r="1.6" fill="#f3d7ae"/>')
    return ('<svg viewBox="0 0 262 200" class="m">' + cub(4, 200, 206, 54, 28, "#e0b278", "#b98750", "#f1d2a3") + knobs +
            '<path d="M224 196v-62h26v62q-13 7-26 0Z" fill="#e0b278"/><path d="M240 199v-64h10v61q-4 2-10 3Z" fill="#b98750"/><ellipse cx="237" cy="134" rx="13" ry="4.6" fill="#f1d2a3"/><path d="M235 134v-12h4v12Z" fill="#a06b38"/><circle cx="237" cy="118" r="6.5" fill="#b87a44"/><circle cx="235" cy="116" r="2" fill="#f3d7ae"/></svg>')


def m_buchstaben():
    def card(x, y, rot, col, dark, ch):
        return (f'<g transform="translate({x} {y}) rotate({rot})"><path d="M0 0h84v-132H0Z" fill="{dark}" transform="translate(5 0)"/><path d="M0 0h84v-132H0Z" fill="{col}"/>'
                f'<text x="42" y="-46" text-anchor="middle" font-family="\'Playwrite DE Grund\',cursive" font-size="64" fill="#fbeedd">{ch}</text></g>')
    return ('<svg viewBox="0 0 224 200" class="m">' + card(12, 200, -5, "#d4526e", "#9c3049", "m")
            + card(118, 195, 4, "#2f86c4", "#1b5a8c", "a") + "</svg>")


def m_glocken():
    out = ""
    for i, base in enumerate(["#f6efe6", "#2a2026", "#f6efe6", "#f6efe6"]):
        x = 30 + i * 54
        r = 25 - i * 1.6
        sh = "#cfc3b4" if base != "#2a2026" else "#120c10"
        out += (f'<path d="M{x-20} 200v-10h40v10Z" fill="{base}"/><path d="M{x+6} 200v-10h14v10Z" fill="{sh}"/><path d="M{x-2} 190v-54h4v54Z" fill="#8d96a3"/>'
                f'<path d="M{x-r} 142c0-{r*1.35:.0f} {r*.6:.0f}-{r*1.7:.0f} {r}-{r*1.7:.0f}s{r} {r*.35:.0f} {r} {r*1.7:.0f}q-{r} 7-{2*r} 0Z" fill="url(#gk)"/>'
                f'<path d="M{x-r*.55:.0f} 128q1-14 9-19" stroke="#fff" stroke-width="4" stroke-linecap="round" fill="none"/><circle cx="{x}" cy="{142-r*1.7:.0f}" r="4" fill="#8d96a3"/>')
    return ('<svg viewBox="0 0 222 200" class="m"><defs><linearGradient id="gk"><stop offset="0" stop-color="#eef2f6"/><stop offset=".5" stop-color="#b9c2cd"/><stop offset="1" stop-color="#747f8e"/></linearGradient></defs>' + out + "</svg>")


BEAD = ["", "#d8322c", "#2f8f4e", "#ee8fb0", "#f0c02e", "#79c3e6", "#a084c9", "#f4efe8", "#8a5a38", "#1f4f9a", "#e2a522"]


def beads(n):
    """Perlenstäbchen in den Montessori-Farben: 1 rot, 2 grün, 3 rosa, 4 gelb … 10 gold."""
    n = max(1, min(10, n))
    c = "".join(f'<circle cx="{11+i*20}" cy="11" r="9.5" fill="{BEAD[n]}"/><circle cx="{8+i*20}" cy="8" r="2.6" fill="#fff" opacity=".75"/>' for i in range(n))
    return f'<svg class="beads" viewBox="0 0 {n*20+2} 22" style="width:{n*20+2}px" aria-hidden="true"><path d="M2 11H{n*20}" stroke="#8b7355" stroke-width="2"/>{c}</svg>'
