"""Entwürfe 6 bis 8: Zahlenstangen, Ein Tag, Regal.

Jeder Entwurf hat eigenen Seitenaufbau. Zeichnungen liegen in art3.py,
Texte kommen aus content.py. `render(v)` liefert {dateiname: html}.
"""
from html import escape as e

import art3 as a
from content import (CONTACTS, EVENTS, FOOTER_LINKS, IMG, LITTLE_BIRD, NAV, NEWS, PAGES, PATH, SCHOOL_DOCS, VALUES)

LOGO = "../assets/logo-figuren.png"
MONTHS = {"Jan": "Januar", "Feb": "Februar", "Mär": "März"}

VERSIONS = {
    "v6": {"slug": "v6", "name": "Zahlenstangen", "claim": "Kräftig & plakativ",
           "desc": "Zehn rot-blaue Zahlenstangen, eine für jeden Jahrgang, in den Farben des Logos. Große Flächen, große Zahlen, sehr klare Wege.",
           "swatch": ["#ffffff", "#10203a", "#e2231a", "#0a4f9e"],
           "fonts": [("Gabarito", "gabarito", "400 900")]},
    "v7": {"slug": "v7", "name": "Ein Tag", "claim": "Erzählend & gezeichnet",
           "desc": "Die Startseite führt vom Morgen bis zum Abend durch Kinderhaus und Schule. Unten wandert die Sonne mit und dient als Menü.",
           "swatch": ["#fccda5", "#3b7846", "#8fcfe9", "#1c2556"],
           "fonts": [("Young Serif", "young-serif", "400"), ("Nunito Sans", "nunito-sans", "400 800")]},
    "v8": {"slug": "v8", "name": "Regal", "claim": "Spielerisch & zum Anfassen",
           "desc": "Besucher nehmen ein Montessori-Material aus dem Regal, und auf dem Teppich daneben erscheint das Thema. Überschriften in Schulschrift.",
           "swatch": ["#4b1836", "#edcd9e", "#ef8fa9", "#f0b93a"],
           "fonts": [("Playwrite DE Grund", "playwrite-de-grund", "100 400"), ("Atkinson Hyperlegible Next", "atkinson-next", "400 800")]},
}


def href(t):
    return t if t.startswith(("http", "#", "mailto", "tel")) or ".html" in t else f"{t}.html"


def link(text, url, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<a{c} href="{e(href(url))}">{e(text)}</a>'


def img(key, alt, cls="", lazy=True):
    return (f'<img class="{cls}" src="{IMG[key]}" alt="{e(alt)}"' + (' loading="lazy"' if lazy else "") + ">")


def links(items, cls="links"):
    return f'<ul class="{cls}">' + "".join(f"<li>{link(t, u)}</li>" for t, u in items) + "</ul>" if items else ""


def date(ev):
    return f'{int(ev["d"])}. {MONTHS[ev["m"]]}'


def iso(ev):
    return f'{ev["y"]}-{ {"Jan": "01", "Feb": "02", "Mär": "03"}[ev["m"]] }-{ev["d"]}'


def contact(c, h="h3"):
    tel = "+49" + c["phone"].replace(" ", "")[1:]
    return (f'<address><{h}>{e(c["name"])}</{h}><p>{e(c["sub"])}</p><p>{e(c["street"])}<br>{e(c["city"])}</p>'
            f'<p><a href="tel:{tel}">{e(c["phone"])}</a><br><a href="mailto:{c["mail"]}">{e(c["mail"])}</a></p></address>')


def events(items, cls="events"):
    return f'<ol class="{cls}">' + "".join(
        f'<li><time datetime="{iso(x)}"><b>{int(x["d"])}</b> {MONTHS[x["m"]]}</time><div><h3>{e(x["title"])}</h3>'
        f'<p>{e(x["wd"])}, {e(x["time"])}. {e(x["place"])}</p></div></li>' for x in items) + "</ol>"


def news(items, cls="news"):
    return f'<ul class="{cls}">' + "".join(
        f'<li><p class="meta">{e(n["tag"])}, {e(n["date"])}</p><h3>{link(n["title"], n["url"])}</h3><p>{e(n["text"])}</p></li>' for n in items) + "</ul>"


def donate():
    d = PAGES["verein"]["donate"]
    return (f'<h2>{e(d["title"])}</h2><p>{e(d["text"])}</p><dl><dt>IBAN</dt><dd class="iban">{d["iban"]}</dd>'
            f'<dt>Bank</dt><dd>{e(d["bank"])}</dd><dt>Verwendungszweck</dt><dd>{e(d["ref"])}</dd></dl>')


def header(cur):
    items = "".join(f'<li><a href="{s}.html"{" aria-current=page" if s == cur else ""}>{e(t)}</a></li>' for t, s in NAV)
    return (f'<a class="skip" href="#inhalt">Zum Inhalt</a><header class="top"><a class="brand" href="index.html"><img src="{LOGO}" alt="" width="60" height="42">'
            '<span>Montessori <br>Landkreis Erding</span></a><button class="burger" aria-expanded="false" aria-controls="nav">Menü</button>'
            f'<nav id="nav" aria-label="Hauptmenü"><ul>{items}</ul></nav></header>')


def footer(extra=""):
    return (f'<footer>{extra}<div class="wrap"><div class="contacts">{"".join(contact(c, "h2") for c in CONTACTS)}</div>'
            f'<ul class="foot">{"".join(f"<li>{link(t, u)}</li>" for t, u in FOOTER_LINKS)}</ul></div></footer>')


SCRIPT = """<script>{const b=document.querySelector('.burger'),n=document.getElementById('nav');document.documentElement.classList.add('js');
b.onclick=()=>b.setAttribute('aria-expanded',n.classList.toggle('open'))}</script>"""


BAR = []  # (kürzel, name) aller Entwürfe, gesetzt von build.py


def demo_bar(v):
    return ('<div class="demo"><span>Entwurf zur Ansicht</span>' + "".join(
        f'<a href="../{s}/index.html"{" aria-current=true" if s == v else ""}>{i} · {e(n)}</a>' for i, (s, n) in enumerate(BAR, 1))
        + '<a href="../index.html">Übersicht</a></div>')


def page(v, slug, title, body, foot="", script=""):
    ff = "".join(f"@font-face{{font-family:'{n}';src:url(../assets/fonts/{f}.woff2) format('woff2');font-weight:{w};font-display:swap}}"
                 for n, f, w in VERSIONS[v]["fonts"])
    return f"""<!doctype html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><title>{e(title)} | Montessori Landkreis Erding</title>
<link rel="icon" href="{LOGO}"><style>{ff}</style><link rel="stylesheet" href="style.css"></head>
<body class="{'home' if slug == 'index' else 'sub p-' + slug}">{demo_bar(v)}<div class="site">{header(slug)}
<main id="inhalt">{body}</main>{footer(foot)}</div>{SCRIPT}{script}</body></html>
"""


# Aufnahme in die Schule, in zeitlicher Reihenfolge
STEPS = [EVENTS[1], EVENTS[2], EVENTS[4], EVENTS[5]]
OPEN = [EVENTS[0], EVENTS[3]]


def admission(sec):
    """Termine-Seite: sec(id, titel, html) baut den Abschnitt im Stil des Entwurfs."""
    kh = ("<p>Einen Platz in Krippe oder Kindergarten merken Sie über das Portal Little Bird vor. "
          f'Fragen beantwortet das Kinderhaus unter <span class="iban">{e(CONTACTS[0]["phone"])}</span>.</p><p>{link("Platz über Little Bird vormerken", LITTLE_BIRD, "btn")}</p>')
    sch = ("<p>Diese Unterlagen brauchen Sie für die erste Klasse oder den Wechsel aus einer anderen Schule.</p>" + links(SCHOOL_DOCS, "docs"))
    return sec("aufnahme-kinderhaus", "Aufnahme ins Kinderhaus", kh) + sec("aufnahme", "Aufnahme in die Schule", sch)


# ---------- v6 Zahlenstangen ----------

def v6():
    out = {}
    stair = "".join(f'<li>{a.rod(i)}<span class="no">{i}</span></li>' for i in range(1, 11))
    steps = "".join(
        f'<li style="--n:{i}">{a.rod(i, total=4)}<time datetime="{iso(x)}">{date(x)}</time><h3>{e(x["title"])}</h3><p>{e(x["wd"])}, {e(x["time"])}</p>'
        + (f'<p>{e(x["place"])}</p>' if "Weitere" in x["place"] else "") + "</li>" for i, x in enumerate(STEPS, 1))
    opens = "".join(f'<li><time datetime="{iso(x)}"><b>{int(x["d"])}.</b> {MONTHS[x["m"]]}</time><h3>{e(x["title"])}</h3><p>{e(x["wd"])}, {e(x["time"])}</p></li>' for x in OPEN)
    body = f"""<section class="hero"><div class="say"><h1>Montessori von der Krippe bis zur zehnten Klasse</h1>
<p>Kinderhaus in Erding, Schule in Aufkirchen. Getragen von einem Verein aus Eltern, Pädagoginnen und Pädagogen.</p>
<p class="cta">{link("Aufnahme und Termine", "termine", "btn")}{link("Schule ansehen", "schule", "btn alt")}</p></div>
<ol class="stair" aria-label="Zehn Zahlenstangen, eine für jeden Jahrgang der Schule">{stair}</ol>
<p class="cap">Mit den Zahlenstangen begreifen Kinder die Zahlen von 1 bis 10. Unsere Schule führt durch genauso viele Jahrgänge.</p></section>
<section class="places" aria-label="Unsere Einrichtungen">
<article class="red"><a href="kinderhaus.html"><h2>Kinderhaus</h2><p>Zwei inklusive Krippengruppen und vier Kindergartengruppen, mit Garten vor jeder Gruppe.</p><span>Zum Kinderhaus</span></a>{img("kinderhaus", "Kinder spielen im verschneiten Garten des Kinderhauses")}</article>
<article class="blue"><a href="schule.html"><h2>Schule</h2><p>Altersgemischte Klassen vom 1. bis zum 10. Jahrgang. Freiarbeit, Schulacker, Zirkus, Schach und ein eigener Schülerladen.</p><span>Zur Schule</span></a>{img("schule", "Das grüne Klassenzimmer der Schule")}</article>
<article class="red"><a href="verein.html"><h2>Verein</h2><p>Trägt Kinderhaus und Schule. Mit dem Sozialfonds hilft er Familien, die keine oder nur reduzierte Beiträge zahlen können.</p><span>Zum Verein</span></a>{img("hero", "Kinder arbeiten mit Montessori-Material")}</article></section>
<section class="wrap way"><h2>In vier Schritten in die erste Klasse</h2><p class="lead">Die Termine für das Schuljahr 2027/28.</p><ol class="steps">{steps}</ol>
<p>{link("Unterlagen zur Aufnahme", "termine.html#aufnahme", "more")}</p></section>
<section class="open"><div class="wrap"><h2>Kommen Sie vorbei</h2><ul>{opens}</ul></div></section>
<section class="wrap"><h2>Neuigkeiten</h2>{news(NEWS[:3])}</section>"""
    out["index"] = page("v6", "index", "Startseite", body)

    def secs(items):
        return '<div class="secs">' + "".join(
            f'<section>{a.rod(i, "thin")}<h2>{e(s["title"])}</h2><div><p>{e(s["text"])}</p>{links(s["links"])}</div></section>' for i, s in enumerate(items, 1)) + "</div>"

    for slug in ("kinderhaus", "schule", "verein"):
        p = PAGES[slug]
        key = {"kinderhaus": "raum", "schule": "schule", "verein": "hero"}[slug]
        facts = "".join(f"<li><b>{e(n)}</b><span>{e(t)}</span></li>" for n, t in p["facts"])
        body = f"""<section class="head wrap"><h1>{e(p["title"])}</h1><div><p class="lead">{e(p["lead"])}</p><p>{link(*p["cta"], "btn")}</p></div></section>
<div class="wide">{img(key, p["img_alt"], lazy=False)}</div><ul class="facts">{facts}</ul>
<div class="wrap">{secs(p["sections"])}</div>
{'<section class="give" id="unterstuetzen"><div class="wrap">' + donate() + "</div></section>" if slug == "verein" else ""}
<section class="wrap papers"><h2>{"Mehr zum Verein" if slug == "verein" else "Zum Herunterladen"}</h2>{links(p["docs"], "docs")}</section>"""
        out[slug] = page("v6", slug, p["nav"], body)

    sec = lambda i, t, h: f'<section class="wrap block" id="{i}"><h2>{t}</h2><div>{h}</div></section>'
    out["termine"] = page("v6", "termine", "Termine & Aufnahme", f'<section class="head wrap"><h1>Termine und Aufnahme</h1><div><p class="lead">Tage der offenen Tür, Infoabend und alle Schritte zur Anmeldung.</p></div></section><div class="wrap">{events(EVENTS)}</div>' + admission(sec))
    out["kontakt"] = page("v6", "kontakt", "Kontakt", f'<section class="head wrap"><h1>Kontakt</h1><div><p class="lead">Rufen Sie an oder schreiben Sie uns. Diese drei Stellen helfen weiter.</p></div></section><div class="cards">{"".join(contact(c, "h2") for c in CONTACTS)}</div><div class="wrap gap"></div>')
    return out


# ---------- v7 Ein Tag ----------

def v7():
    out = {}
    sch, kh, ver = (PAGES[k]["sections"] for k in ("schule", "kinderhaus", "verein"))
    buses = [d for d in PAGES["schule"]["docs"] if "Schulbus" in d[0]]
    bl = "".join(f'<li>{link(t.split(" · ")[1], u)}</li>' for t, u in buses)
    times = [("morgens", "Morgens"), ("vormittags", "Vormittags"), ("mittags", "Mittags"), ("nachmittags", "Nachmittags"), ("abends", "Abends")]
    sky = ('<nav class="sky" aria-label="Tageszeiten"><svg viewBox="0 0 100 20" preserveAspectRatio="none" aria-hidden="true"><path d="M0 19Q50-15 100 19" vector-effect="non-scaling-stroke"/></svg><i></i>'
           + "".join(f'<a href="#{i}">{t}</a>' for i, t in times) + "</nav>")
    body = f"""<section class="hero"><div class="say"><h1>Ein Tag im Kinderhaus und in der Schule</h1>
<p>Montessori im Landkreis Erding, von der Krippe bis zum 10. Jahrgang.</p>
<p class="cta">{link("Den Tag beginnen", "#morgens", "btn")}{link("Platz anfragen", "termine.html#aufnahme-kinderhaus", "btn alt")}</p></div>
{a.landscape("morgen", label="Gezeichnete Landschaft mit Kinderhaus, Schule, Schulbus und spielenden Kindern")}</section>
<section class="t morgens" id="morgens"><div class="wrap two"><div><h2>Morgens</h2><h3>Ankommen im Kinderhaus</h3>
<p>Schon beim Anziehen und Wickeln haben die Krippenkinder Zeit, selbst mitzumachen. Im Kindergarten trifft sich die Gruppe im Morgenkreis. Danach wählt jedes Kind, womit es anfängt.</p>
<p>{link("Mehr zum Kinderhaus", "kinderhaus", "more")}</p></div><div class="ride">{a_bus()}<h3>Mit dem Bus zur Schule</h3><p>Vier Linien fahren nach Aufkirchen:</p><ul class="lines">{bl}</ul></div></div></section>
<section class="t vormittags" id="vormittags">{a.hill("#cfeaf5")}<div class="split"><figure>{img("hero", "Kinder arbeiten mit Montessori-Material")}</figure><div><h2>Vormittags</h2><h3>Freiarbeit</h3>
<p class="big">Die Kinder wählen ihr Material selbst und entscheiden, wie lange sie sich damit beschäftigen.</p>
<p>In der Schule dauert der Vormittag von 8:30 bis 12:45 Uhr. Kinder verschiedener Jahrgänge lernen in einer Klasse voneinander.</p><p>{link("Mehr zur Schule", "schule", "more")}</p></div></div></section>
<section class="t mittags" id="mittags">{a.hill("#8fcfe9", True)}<div class="wrap noon"><h2>Mittags</h2><div class="pair"><article><h3>Raus in den Garten</h3><p>Im Kinderhaus hat jede Gruppe ihren eigenen Zugang zum Garten, über Terrasse, Veranda oder Balkon.</p></article>
<article><h3>Mittagsvilla</h3><p>{e(sch[3]["text"].split(". ")[0])}.</p></article></div></div><div class="pano">{img("kinderhaus", "Kinder spielen im verschneiten Garten des Kinderhauses")}</div></section>
<section class="t nachmittags" id="nachmittags"><div class="wrap"><h2>Nachmittags</h2><div class="after"><article class="acker"><h3>Schulacker</h3><p>Mit der GemüseAckerdemie bauen die Kinder selbst Gemüse an.</p>{a.beet()}</article>
<article><h3>Zirkus</h3><p>Trainiert wird gemeinsam in der Sporthalle.</p></article><article><h3>Schach</h3><p>Zum 11. Erdinger Schulschachcup kamen über 110 Schülerinnen und Schüler.</p></article>
<article><h3>Schülerladen „Mandala“</h3><p>Jugendliche führen einen Betrieb, vom Verkauf bis zur Buchführung.</p></article><article><h3>Arbeitsgemeinschaften</h3><p>Sie ergänzen am Nachmittag den Ganztag.</p><p>{link(*sch[3]["links"][0], "more")}</p></article></div></div></section>
<section class="t abends" id="abends">{a.hill("#1c2556")}<div class="wrap two"><div><h2>Abends</h2><h3>Zeit für Eltern</h3><p>Der Verein trägt Kinderhaus und Schule. Eltern wirken über ihre Vertretungen mit und bringen eigene Ideen ein.</p>
<p>{link("Mehr zum Verein", "verein", "more")}</p></div><div><h3>Nächste Termine</h3>{events(EVENTS[:4])}<p>{link("Alle Termine und Aufnahme", "termine", "btn")}</p></div></div></section>"""
    js = """<script>{const s=document.querySelector('.sky'),sun=s.querySelector('i'),l=[...s.querySelectorAll('a')],t=l.map(x=>document.querySelector(x.hash));
const f=()=>{const y=scrollY+innerHeight*.5;let k=0;t.forEach((x,i)=>{const a=x.getBoundingClientRect().top+scrollY;if(y>=a)k=i+Math.min(1,(y-a)/x.offsetHeight)});
const p=Math.min(1,k/5);sun.style.left=`calc(28px + ${p}*(100% - 56px))`;sun.style.top=(1-4*p*(1-p))*24+2+'px';l.forEach((x,i)=>i===Math.floor(Math.min(k,4.9))&&y>=t[0].offsetTop?x.setAttribute('aria-current','true'):x.removeAttribute('aria-current'));s.classList.toggle('night',k>=4)};
addEventListener('scroll',f,{passive:true});addEventListener('resize',f);f()}</script>"""
    out["index"] = page("v7", "index", "Startseite", sky + body, a.landscape("abend"), js)

    def head(mode, box, h1, lead, extra=""):
        return f'<section class="head {mode}"><div class="say"><h1>{e(h1)}</h1><p>{e(lead)}</p>{extra}</div>{a.landscape(mode, box)}</section>'

    spec = {"kinderhaus": ("tag", "330 400 640 400"), "schule": ("morgen", "720 380 640 400"), "verein": ("tag", "380 330 900 520")}
    key = {"kinderhaus": "raum", "schule": "schule", "verein": "kinderhaus"}
    alts = {"verein": "Kinder spielen im Garten des Kinderhauses"}
    for slug, (mode, box) in spec.items():
        p = PAGES[slug]
        s = p["sections"]
        facts = "".join(f"<li><b>{e(n)}</b> {e(t)}</li>" for n, t in p["facts"])
        art = lambda x: f'<article><h2>{e(x["title"])}</h2><p>{e(x["text"])}</p>{links(x["links"])}</article>'
        body = head(mode, box, p["title"], p["lead"], f'<p class="cta">{link(*p["cta"], "btn")}</p>') + f"""
<ul class="facts wrap">{facts}</ul><div class="wrap flow">{"".join(map(art, s[:2]))}</div>
<figure class="full">{img(key[slug], alts.get(slug, p["img_alt"]))}</figure><div class="wrap flow">{"".join(map(art, s[2:]))}</div>
{'<section class="give" id="unterstuetzen"><div class="wrap">' + donate() + "</div></section>" if slug == "verein" else ""}
<section class="papers"><div class="wrap"><h2>{"Mehr zum Verein" if slug == "verein" else "Zum Herunterladen"}</h2>{links(p["docs"], "docs")}</div></section>"""
        out[slug] = page("v7", slug, p["nav"], body)
    sec = lambda i, t, h: f'<article id="{i}"><h2>{t}</h2>{h}</article>'
    out["termine"] = page("v7", "termine", "Termine & Aufnahme", head("abend", "700 330 640 400", "Termine und Aufnahme", "Tage der offenen Tür, Infoabend und alle Schritte zur Anmeldung.")
                          + f'<div class="wrap">{events(EVENTS)}</div><div class="wrap flow">{admission(sec)}</div>')
    out["kontakt"] = page("v7", "kontakt", "Kontakt", head("morgen", "560 400 740 460", "Kontakt", "Rufen Sie an oder schreiben Sie uns.")
                          + f'<div class="wrap contacts">{"".join(contact(c, "h2") for c in CONTACTS)}</div>')
    return out


def a_bus():
    return f'<svg class="bus" viewBox="-14 -74 170 84" aria-hidden="true">{a.bus(0, 0)}</svg>'


# ---------- v8 Regal ----------

def v8():
    out = {}
    items = [
        ("kinderhaus", "Kinderhaus", "Rosa Turm", a.m_turm()), ("schule", "Schule", "Globus", a.m_globus()),
        ("verein", "Verein", "Goldene Perlen", a.m_perlen()), ("aufnahme", "Aufnahme", "Einsatzzylinder", a.m_zylinder()),
        ("neues", "Neuigkeiten", "Sandpapierbuchstaben", a.m_buchstaben()), ("termine", "Termine", "Glocken", a.m_glocken()),
    ]
    art = {k: s for k, _, _, s in items}

    def beadfacts(facts):
        r = ""
        for n, t in facts:
            k = {"1–10": 10, "1–3": 3}.get(n, int(n) if n.isdigit() else 0)
            r += f'<li>{a.beads(k) if k else ""}<b>{e(n)}</b> {e(t)}</li>'
        return f'<ul class="facts">{r}</ul>'

    d = PAGES["verein"]["donate"]
    txt = {
        "kinderhaus": f'<p>{e(PAGES["kinderhaus"]["lead"])}</p>{beadfacts(PAGES["kinderhaus"]["facts"][:2])}<p>{link("Kinderhaus ansehen", "kinderhaus", "btn")}</p>',
        "schule": f'<p>{e(PAGES["schule"]["lead"])}</p>{beadfacts([PAGES["schule"]["facts"][0], PAGES["schule"]["facts"][3]])}<p>{link("Schule ansehen", "schule", "btn")}</p>',
        "verein": f'<p>{e(PAGES["verein"]["lead"])}</p><p>Spenden für den Sozialfonds: <span class="iban">{d["iban"]}</span></p><p>{link("Verein ansehen", "verein", "btn")}</p>',
        "aufnahme": f'<dl><dt>Krippe und Kindergarten</dt><dd>Platz über das Portal vormerken: {link("Little Bird", LITTLE_BIRD)}</dd><dt>Erste Klasse 2027/28</dt><dd>Infoabend am {date(EVENTS[1])}, Anmeldeschluss am {date(EVENTS[2])}</dd></dl><p>{link("Alle Schritte und Unterlagen", "termine.html#aufnahme", "btn")}</p>',
        "neues": '<ul class="short">' + "".join(f'<li>{link(n["title"], n["url"])}<br><small>{e(n["tag"])}, {e(n["date"])}</small></li>' for n in NEWS[:4]) + "</ul>",
        "termine": '<ul class="short">' + "".join(f'<li><b>{date(x)}</b>, {e(x["time"])}<br>{e(x["title"])}</li>' for x in EVENTS[:4]) + f'</ul><p>{link("Alle Termine", "termine", "btn")}</p>',
    }
    shelf = "".join(f'<a href="#m-{k}" class="it i-{k}">{s}<span><b>{e(t)}</b><small>{e(m)}</small></span></a>' for k, t, m, s in items)
    mats = "".join(f'<article class="mat" id="m-{k}"><div class="obj">{s}</div><h2>{e(t)}</h2>{txt[k]}</article>' for k, t, m, s in items)
    chain = "".join(f'<li>{a.beads([1, 3, 6, 10][i])}<p class="age">{e(p["age"])}</p><h3>{link(p["name"], p["page"])}</h3><p class="where">{e(p["place"])}</p><p>{e(p["text"])}</p></li>' for i, p in enumerate(PATH))
    body = f"""<section class="room"><div class="shelf"><h1>Bitte wählen Sie frei</h1><p class="sub">Montessori im Landkreis Erding. Nehmen Sie ein Material aus dem Regal.</p><div class="boards">{shelf}</div></div>
<div class="rug" aria-live="polite">{mats}</div></section>
<section class="why"><figure>{img("raum", "Gruppenraum mit offenen Regalen im Kinderhaus")}</figure><div><h2>Warum ein Regal?</h2><p>In unseren Gruppenräumen steht das Material in offenen Regalen. Die Kinder nehmen sich, was sie interessiert, und entscheiden selbst, wie lange sie sich damit beschäftigen.</p>
<p>Erwachsene beobachten und zeigen bei Bedarf den nächsten Schritt.</p><p>{link("Pädagogik im Kinderhaus", "kinderhaus", "more")}</p></div></section>
<section class="wrap chain"><h2>Von der Krippe bis nach der Schule</h2><ol>{chain}</ol></section>
<section class="vals"><div class="wrap"><h2>Unsere Werte</h2><ul>{"".join(f"<li>{e(x)}</li>" for x in VALUES)}</ul></div></section>"""
    js = """<script>{const r=document.querySelector('.room'),it=[...r.querySelectorAll('.it')],m=[...r.querySelectorAll('.mat')];r.classList.add('on');
const pick=(id,go)=>{it.forEach(x=>x.hash==='#'+id?x.setAttribute('aria-current','true'):x.removeAttribute('aria-current'));m.forEach(x=>x.hidden=x.id!==id);
if(go&&matchMedia('(max-width:900px)').matches)r.querySelector('.rug').scrollIntoView({behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth',block:'start'})};
it.forEach(x=>x.onclick=v=>{v.preventDefault();history.replaceState(null,'',x.hash);pick(x.hash.slice(1),true)});
const h=location.hash.slice(1);pick(m.some(x=>x.id===h)?h:'m-kinderhaus')}</script>"""
    out["index"] = page("v8", "index", "Startseite", body, script=js)

    def head(k, h1, lead, extra=""):
        return f'<section class="board"><div class="wrap"><div class="obj">{art[k]}</div><div><h1>{e(h1)}</h1><p>{e(lead)}</p>{extra}</div></div></section>'

    key = {"kinderhaus": "karte", "schule": "schule", "verein": "hero"}
    alts = {"kinderhaus": "Weltkarten-Puzzle aus Holz im Kinderhaus"}
    for slug in key:
        p = PAGES[slug]
        body = head(slug, p["title"], p["lead"], f'<p>{link(*p["cta"], "btn")}</p>') + f"""
<div class="wrap intro">{beadfacts(p["facts"])}<figure>{img(key[slug], alts.get(slug, p["img_alt"]), lazy=False)}</figure></div>
<div class="carpet"><div class="wrap">{"".join(f'<details{" open" if i == 0 else ""}><summary><h2>{e(s["title"])}</h2></summary><div><p>{e(s["text"])}</p>{links(s["links"])}</div></details>' for i, s in enumerate(p["sections"]))}</div></div>
{'<section class="give" id="unterstuetzen"><div class="wrap">' + donate() + "</div></section>" if slug == "verein" else ""}
<section class="wrap papers"><h2>{"Mehr zum Verein" if slug == "verein" else "Zum Herunterladen"}</h2>{links(p["docs"], "docs")}</section>"""
        out[slug] = page("v8", slug, p["nav"], body)
    sec = lambda i, t, h: f'<section id="{i}"><h2>{t}</h2>{h}</section>'
    out["termine"] = page("v8", "termine", "Termine & Aufnahme", head("termine", "Termine und Aufnahme", "Tage der offenen Tür, Infoabend und alle Schritte zur Anmeldung.")
                          + f'<div class="wrap">{events(EVENTS)}</div><div class="carpet"><div class="wrap duo">{admission(sec)}</div></div>')
    out["kontakt"] = page("v8", "kontakt", "Kontakt", head("neues", "Kontakt", "Rufen Sie an oder schreiben Sie uns.")
                          + f'<div class="wrap contacts lone">{"".join(contact(c, "h2") for c in CONTACTS)}</div>')
    return out


RENDER = {"v6": v6, "v7": v7, "v8": v8}
