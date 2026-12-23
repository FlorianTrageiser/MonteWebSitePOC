"""Entwurf 9 · Hand in Hand: Schrift und Ruhe aus „Atelier“, Schnellauswahl aus
„Kompass“, Wärme und Bildungsweg aus „Wurzeln“, dazu Alltagsfotos der Schule."""
import random
from html import escape as e

import versions3 as b
from content import CONTACTS, EVENTS, LITTLE_BIRD, NEWS, PAGES, PATH, SCHOOL_DOCS, VALUES

UP = "https://montessori-erding.de/wp-content/uploads"
PIC = {
    "hand": ("2022/10/U__bergang_Krippe_zu_Kiga.jpg", "Zwei Kinder gehen Hand in Hand durch den Gang des Kinderhauses"),
    "haus": ("2022/10/mont_kh_schmal_18-07.jpg", "Das Kinderhaus in Erding mit dem Zaun aus bunten Skiern"),
    "zaun": ("2022/10/DSC0227__2_.jpg", "Verschneiter Garten mit dem Zaun aus bunten Skiern"),
    "schnee": ("2022/10/DSC0241__3_.jpg", "Kinder spielen im verschneiten Garten des Kinderhauses"),
    "raum": ("2022/10/DSC0169.jpg", "Gruppenraum mit offenen Regalen"),
    "schlaf": ("2022/10/Schlafraum_Krippe.jpg", "Schlafraum der Krippe mit gemaltem Wald an der Wand"),
    "apfel": ("2022/10/DSC0278__2_.jpg", "Setzkasten mit roten und blauen Buchstaben, davor das Wort Apfel"),
    "waesche": ("2022/10/DSC0275.jpg", "Kleine Wäscheleine mit Filzkleidern und Klammern"),
    "schule": ("2022/11/mont_sch_schmal_18-07.jpg", "Die Schule in Aufkirchen mit ihrem geschwungenen Gründach"),
    "gruen": ("2024/11/Montesssorieschule_Beschattung_gruenes_Klassenzimmer.doc-scaled.jpg", "Das grüne Klassenzimmer der Schule"),
    "ball": ("2022/11/DSC02342.jpg", "Großer roter Ball in der Turnhalle, dahinter Kinder an Tüchern"),
    "ton": ("2022/11/P1010972.jpg", "Kinderhände formen eine Landschaft aus Ton"),
    "villa": ("2022/11/Mittagsvilla_1.jpg", "Raum der Mittagsvilla mit gemaltem Schriftzug am Balken"),
    "zirkus": ("2022/11/DSC_0444.jpg", "Kinder mit Reifen bei einer Zirkusaufführung"),
    "laden": ("2022/11/Laden_2.jpg", "Schaufenster des Schülerladens Mandala"),
    "markt": ("2022/11/Markt_der_Ku__nste_0204-1.jpg", "Handgemachte Filzschnecken auf dem Markt der Künste"),
    "engel": ("2022/11/Markt_der_Ku__nste__0060-1.jpg", "Getöpferte Engel auf dem Markt der Künste"),
    "kugel": ("2023/06/Zirkus3_24.6.2023-scaled.jpg", "Ein Kind balanciert auf einem Ball, ein Erwachsener hält es an den Händen"),
}
# Fotos neben den Themen der Unterseiten
BESIDE = {
    "kinderhaus": {"Kinderkrippe": "schlaf", "Kindergarten": "waesche", "Pädagogik": "raum", "Unser Haus": "zaun"},
    "schule": {"Unterricht": "gruen", "Pädagogik": "ton", "Schulleben": "ball", "Ganztag": "villa"},
    "verein": {"Markt der Künste": "engel", "Familienpakt Bayern": "kugel"},
}
TALL = {"engel", "kugel"}  # Hochformat
SKI = ["#17345f", "#f4c245", "#2a63b8", "#3f8a4d", "#f7f3e8", "#ef8f3a", "#7fc0dd", "#e889a4"]


def pic(key, cls="", lazy=True):
    src, alt = PIC[key]
    return (f'<figure{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}><img src="{UP}/{src}" alt="{e(alt)}"'
            + (' loading="lazy"' if lazy else "") + "></figure>")


def fence():
    """Der Skizaun des Kinderhauses als gezeichneter Abschluss über dem Fuß."""
    r = random.Random(7)
    out, last = "", None
    for i in range(60):
        x, h = i * 24 + 3, r.randint(74, 96)
        c, d = r.sample([k for k in SKI if k != last], 2)
        last, y = c, 104 - h
        out += f'<path fill="{c}" d="M{x} 110V{y + 9}q0-9 9-9t9 9V110z"/>'
        k = r.randrange(3)
        if k == 0:
            out += f'<path fill="{d}" d="M{x} {y + 26}h18v9h-18zm0 15h18v5h-18z"/>'
        elif k == 1:
            out += f'<path fill="{d}" d="M{x + 7} {y + 14}h4V110h-4z"/>'
        else:
            out += f'<circle fill="{d}" cx="{x + 9}" cy="{y + 24}" r="5"/><circle fill="{d}" cx="{x + 9}" cy="{y + 40}" r="5"/>'
    return ('<svg class="fence" viewBox="0 0 1440 110" preserveAspectRatio="xMidYMax slice" aria-hidden="true">'
            f'{out}<path fill="#7a4a2a" d="M0 66h1440v7H0z"/></svg>')


def dates(items):
    return '<div class="dates">' + "".join(
        f'<div><p class="when">{b.date(x)}</p><h3>{e(x["title"])}</h3><p>{e(x["wd"])}, {e(x["time"])}<br>{e(x["place"])}</p></div>'
        for x in items) + "</div>"


def quick():
    rows = [("Kinderhausplatz vormerken", "Online über das Portal Little Bird", LITTLE_BIRD),
            ("Kind für die Schule anmelden", f"Erste Klasse 2027/28, bis {b.date(EVENTS[2])}", "termine.html#aufnahme"),
            ("Tag der offenen Tür besuchen", f"Schule {b.date(EVENTS[0])}, Kinderhaus {b.date(EVENTS[3])}".replace(". ", ".\u00a0"), "termine"),
            ("Jemanden erreichen", "Telefon und E-Mail aller Stellen", "kontakt")]
    li = "".join(f'<li><a href="{e(b.href(u))}"><strong>{e(t)}</strong><span>{e(s)}</span></a></li>' for t, s, u in rows)
    return f'<section class="quick"><h2>Was möchten Sie tun?</h2><ul>{li}</ul></section>'


def home():
    way = "".join(f'<div><p class="age">{e(p["age"])}</p><h3>{b.link(p["name"], p["page"])}</h3><p class="where">{e(p["place"])}</p><p>{e(p["text"])}</p></div>' for p in PATH)
    days = [
        ("apfel", "Ein Wort legen", "Mit dem Buchstabenkasten im Kindergarten."),
        ("schnee", "Raus in den Garten", "Jede Gruppe im Kinderhaus hat ihren eigenen Zugang."),
        ("laden", "Etwas verkaufen", "Im Schülerladen „Mandala“ erproben Jugendliche den Alltag eines Betriebs."),
        ("ton", "Eine Landschaft formen", "Aus Ton und Wasser, in der Schule."),
        ("villa", "Zusammen Mittag machen", "In der Mittagsvilla steht am Balken: „Hilf mir, es selbst zu tun.“"),
        ("zirkus", "In der Manege stehen", "Für den Zirkus trainieren die Kinder gemeinsam in der Sporthalle."),
    ]
    tell = lambda d: f'<div>{pic(d[0])}<h3>{e(d[1])}</h3><p>{e(d[2])}</p></div>'  # noqa: E731
    news = [NEWS[1], NEWS[3], NEWS[4]]
    return f"""<section class="hero"><div class="say"><h1>Selbst entdecken. Gemeinsam wachsen.</h1>
<p>Montessori in Erding und Aufkirchen: Kinderhaus und Schule, vom ersten Lebensjahr bis zur zehnten Klasse.</p></div>{pic("hand", lazy=False)}</section>
{quick()}
<section class="wrap places"><article class="kh">{pic("zaun")}<h2>{b.link("Kinderhaus", "kinderhaus")}</h2><p class="where">Erding, ab 1 Jahr</p><p>Zwei inklusive Krippengruppen und vier Kindergartengruppen in einem Passivhaus mit Garten.</p></article>
<article class="sch">{pic("ball")}<h2>{b.link("Schule", "schule")}</h2><p class="where">Aufkirchen, 1. bis 10. Jahrgang</p><p>Altersgemischte Klassen, Freiarbeit und ein grünes Klassenzimmer.</p></article>
<article class="ver">{pic("markt")}<div><h2>{b.link("Verein", "verein")}</h2><p class="where">Landkreis Erding e. V.</p><p>Eltern, Pädagoginnen und Pädagogen tragen Kinderhaus und Schule gemeinsam. Zum Verein gehören auch der Markt der Künste und der Sozialfonds.</p></div></article></section>
<section class="way"><div class="wrap"><h2>Vom ersten Jahr bis zur Schule, und darüber hinaus</h2><div class="balls">{way}</div></div></section>
<section class="wrap day"><h2>Was Kinder hier den ganzen Tag machen</h2><div class="row one">{"".join(map(tell, days[:3]))}</div><div class="row two">{"".join(map(tell, days[3:]))}</div></section>
<section class="cal"><div class="wrap"><div class="side"><h2>Nächste Termine</h2><p>{b.link("Alle Termine und Aufnahme", "termine", "btn")}</p></div>{dates(EVENTS[:4])}</div></section>
<section class="wrap news"><article class="job"><h2>{b.link("Wir suchen eine Lehrkraft (m/w/d) für die Grundschule", NEWS[0]["url"])}</h2><p>{e(NEWS[0]["text"])}</p></article>
<div class="list"><h2>Neuigkeiten</h2>{"".join(f'<div><h3>{b.link(n["title"], n["url"])}</h3><p>{e(n["text"])}</p><p class="meta">{e(n["tag"])}, {e(n["date"])}</p></div>' for n in news)}</div></section>
<section class="vals"><div class="wrap"><h2>Wofür wir stehen</h2><p>{e(". ".join(VALUES))}.</p></div></section>"""


def head(h1, lead, cta="", photo=""):
    return f'<section class="head wrap"><h1>{e(h1)}</h1><div><p class="lead">{e(lead)}</p>{cta}</div></section>{photo}'


def anchor(t):
    for x, y in (("ä", "ae"), ("ö", "oe"), ("ü", "ue"), ("ß", "ss")):
        t = t.lower().replace(x, y)
    return "-".join("".join(c if c.isalnum() else " " for c in t).split())


def subpage(slug):
    p = PAGES[slug]
    toc = "".join(f'<li><a href="#{anchor(s["title"])}">{e(s["title"])}</a></li>' for s in p["sections"])
    side = BESIDE[slug]
    secs = "".join(
        f'<section id="{anchor(x["title"])}"><h2>{e(x["title"])}</h2><div><p>{e(x["text"])}</p>{b.links(x["links"])}</div>'
        + (pic(side[x["title"]], "tall" if side[x["title"]] in TALL else "") if x["title"] in side else "") + "</section>" for x in p["sections"])
    strip = {"kinderhaus": "haus", "schule": "schule", "verein": "markt"}[slug]
    give = f'<section class="give" id="unterstuetzen"><div class="wrap">{b.donate()}</div></section>' if slug == "verein" else ""
    who = CONTACTS[p["contact"]]
    return (head(p["title"], p["lead"], f'<p>{b.link(*p["cta"], "btn")}</p>', pic(strip, "strip", False))
            + f'<nav class="toc wrap" aria-label="Auf dieser Seite"><ul>{toc}</ul></nav><div class="wrap essay">{secs}</div>{give}'
            f'<section class="papers"><div class="wrap"><div><h2>{"Mehr zum Verein" if slug == "verein" else "Zum Herunterladen"}</h2>{b.links(p["docs"], "docs")}</div>'
            f'<div><h2>Ansprechpartner</h2>{b.contact(who)}</div></div></section>')


def termine():
    li = lambda *x: "<ol class=\"steps\">" + "".join(f"<li>{t}</li>" for t in x) + "</ol>"  # noqa: E731
    kh = li("Platz online über das Familienportal Little Bird der Stadt Erding vormerken.",
            f"Beim Tag der offenen Tür am {b.date(EVENTS[3])} Räume und Team kennenlernen.",
            "Fragen zur Aufnahme beantwortet das Kinderhaus gerne, telefonisch oder per E-Mail.")
    sch = li(f"Tag der offenen Tür am {b.date(EVENTS[0])} und Infoabend am {b.date(EVENTS[1])} um 19 Uhr besuchen. Beides ist Voraussetzung für die Aufnahme.",
             f"Voranmeldebogen bis zum {b.date(EVENTS[2])} abgeben (Bearbeitungsgebühr 50 €).",
             "Schnuppertag (23. Februar, 25. Februar oder 3. März) und Elternseminar am 13. März besuchen.")
    return (head("Termine und Aufnahme", "Erst kennenlernen, dann vormerken oder anmelden. Alle Termine gelten für Anfang 2027.")
            + f'<section class="wrap all">{dates(EVENTS)}</section><section class="join"><div class="wrap">'
            f'<article id="aufnahme-kinderhaus"><h2>So kommt Ihr Kind ins Kinderhaus</h2>{kh}<p>{b.link("Platz über Little Bird vormerken", LITTLE_BIRD, "btn")}</p></article>'
            f'<article id="aufnahme"><h2>So kommt Ihr Kind in die erste Klasse</h2>{sch}{b.links(SCHOOL_DOCS, "docs")}</article></div></section>')


def kontakt():
    return (head("Kontakt", "Rufen Sie an oder schreiben Sie uns. Diese drei Stellen helfen weiter.", photo=pic("schule", "strip", False))
            + f'<div class="wrap contacts">{"".join(b.contact(c, "h2") for c in CONTACTS)}</div>')


def v9():
    pages = {"index": ("Startseite", home()), **{s: (PAGES[s]["nav"], subpage(s)) for s in ("kinderhaus", "schule", "verein")},
             "termine": ("Termine & Aufnahme", termine()), "kontakt": ("Kontakt", kontakt())}
    return {s: b.page("v9", s, t, body, fence()) for s, (t, body) in pages.items()}


b.VERSIONS["v9"] = {
    "slug": "v9", "theme": "montessori-hand-in-hand", "name": "Hand in Hand", "claim": "Das Beste aus drei Entwürfen",
    "desc": "Die ruhige große Schrift aus Atelier, die Schnellauswahl aus Kompass und der warme Bildungsweg aus Wurzeln. Dazu viele echte Fotos aus dem Alltag.",
    "swatch": ["#fffdf8", "#1f3a2f", "#f4c245", "#d5281b"],
    "fonts": [("Instrument Serif", "instrument-serif", "400"), ("Figtree", "figtree", "300 900")]}
b.JS["v9"] = ""
b.FOOT["v9"] = fence
b.RENDER["v9"] = v9
