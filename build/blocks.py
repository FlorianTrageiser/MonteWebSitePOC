"""Übersetzt das HTML der Entwürfe 6 bis 8 in WordPress-Blöcke.

Überschriften, Absätze, Listen, Bilder, Aufklapper und Bereiche werden echte
Blöcke und sind im Editor bearbeitbar. Nur Zeichnungen und die gezeichneten
Menüs bleiben als HTML-Block stehen.
"""
import json
import re
from html import escape, unescape
from html.parser import HTMLParser

VOID = {"br", "img", "path", "circle", "rect", "ellipse", "stop"}
GROUP = {"div", "section", "article", "footer"}
BLOCK = GROUP | {"h1", "h2", "h3", "p", "ul", "ol", "figure", "details", "svg", "nav"}
PAGES = {"index", "kinderhaus", "schule", "verein", "termine", "kontakt"}


def asset(name):
    return f"<?php echo esc_url( get_theme_file_uri( 'assets/{name}' ) ); ?>"


class El:
    def __init__(self, tag, raw, attrs):
        self.tag, self.raw, self.attrs, self.kids = tag, raw, dict(attrs), []

    @property
    def inner(self):
        return "".join(k if isinstance(k, str) else k.outer for k in self.kids)

    @property
    def outer(self):
        return self.raw + ("" if self.raw.endswith("/>") or self.tag in ("br", "img") else self.inner + f"</{self.tag}>")

    def els(self):
        return [k for k in self.kids if isinstance(k, El)]


class Tree(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.root = El("root", "", [])
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        el = El(tag, self.get_starttag_text(), attrs)
        self.stack[-1].kids.append(el)
        if tag not in VOID:
            self.stack.append(el)

    def handle_startendtag(self, tag, attrs):
        self.stack[-1].kids.append(El(tag, self.get_starttag_text(), attrs))

    def handle_endtag(self, tag):
        # Tagnamen in SVG (linearGradient) behalten ihre Schreibweise über den Starttag
        assert self.stack[-1].tag == tag, (self.stack[-1].raw, tag)
        el = self.stack.pop()
        m = re.match(r"<([\w-]+)", el.raw)
        el.tag = m.group(1)

    def handle_data(self, data):
        self.stack[-1].kids.append(data)

    def handle_entityref(self, name):
        self.stack[-1].kids.append(f"&{name};")

    def handle_charref(self, name):
        self.stack[-1].kids.append(f"&#{name};")


def url(u):
    m = re.fullmatch(r"([\w-]+)\.html(#[\w-]+)?", u)
    if not m or m.group(1) not in PAGES:
        return u
    return ("/" if m.group(1) == "index" else f"/{m.group(1)}/") + (m.group(2) or "")


def relink(html):
    html = re.sub(r'(src=")\.\./assets/([\w./-]+)', lambda m: m.group(1) + asset(m.group(2)), html)
    return re.sub(r'href="([^"]+)"', lambda m: f'href="{url(m.group(1))}"', html)


def js(d):
    s = json.dumps(d, ensure_ascii=False, separators=(",", ":")).replace("--", "\\u002d\\u002d")
    return f" {s}" if d else ""


def wrap(name, attrs, html):
    return f"<!-- wp:{name}{js(attrs)} -->\n{html}\n<!-- /wp:{name} -->"


def convert(html):
    t = Tree()
    t.feed(html)
    t.close()
    assert len(t.stack) == 1, [x.raw for x in t.stack]
    return children(t.root)


def children(el):
    out = []
    for k in el.kids:
        if isinstance(k, str):
            assert not k.strip(), f"Loser Text in {el.raw}: {k!r}"
        else:
            out.append(block(k))
    return "\n".join(out)


def block(el):
    cls, tag = el.attrs.get("class") or "", el.tag
    if tag not in BLOCK or tag in ("svg", "nav") or cls in ("boards", "stair"):
        return wrap("html", {}, relink(el.outer))
    a = {"className": cls} if cls else {}
    join = lambda *c: " ".join(x for x in c if x)  # noqa: E731
    text = relink(el.inner).replace("<br>", "<br/>")
    if el.attrs.get("id"):
        a["anchor"] = el.attrs["id"]
    ident = f' id="{a["anchor"]}"' if "anchor" in a else ""
    if tag in ("h1", "h2", "h3"):
        lv = {} if tag == "h2" else {"level": int(tag[1])}
        return wrap("heading", {**lv, **a}, f'<{tag}{ident} class="{join("wp-block-heading", cls)}">{text}</{tag}>')
    if tag == "p":
        return wrap("paragraph", a, f'<p{ident}{f""" class="{cls}" """.rstrip() if cls else ""}>{text}</p>')
    if tag == "figure":
        i = el.els()[0].attrs
        return wrap("image", a, relink(f'<figure class="{join("wp-block-image", cls)}"><img src="{escape(i["src"])}" alt="{escape(i["alt"] or "")}"/></figure>'))
    if tag in ("ul", "ol"):
        items = []
        for li in el.els():
            c = li.attrs.get("class")
            assert not any(x.tag in BLOCK for x in li.els()), li.outer
            items.append(wrap("list-item", {"className": c} if c else {},
                              f'<li{f""" class="{c}" """.rstrip() if c else ""}>{relink(li.inner).replace("<br>", "<br/>")}</li>'))
        o = {"ordered": True} if tag == "ol" else {}
        return wrap("list", {**o, **a}, f'<{tag} class="{join("wp-block-list", cls)}">' + "\n\n".join(items) + f"</{tag}>")
    if tag == "details":
        s, *rest = el.els()
        op = "open" in el.attrs
        return wrap("details", {**({"showContent": True} if op else {}), **a},
                    f'<details class="{join("wp-block-details", cls)}"{" open" if op else ""}><summary>{s.inner}</summary>'
                    + "\n".join(map(block, rest)) + "</details>")
    if tag != "div":
        a["tagName"] = tag
    a["layout"] = {"type": "default"}
    return wrap("group", a, f'<{tag}{ident} class="{join("wp-block-group", cls)}">{children(el)}</{tag}>')


def header(nav):
    brand = (f'<a class="brand" href="/"><img src="{asset("logo-figuren.png")}" alt="" width="60" height="42"/>'
             "<span>Montessori <br/>Landkreis Erding</span></a>")
    items = "\n".join(f'<!-- wp:navigation-link{js({"label": unescape(t), "url": url(s + ".html"), "kind": "custom"})} /-->' for t, s in nav)
    menu = f'<!-- wp:navigation{js({"overlayMenu": "mobile", "layout": {"type": "flex", "justifyContent": "right"}})} -->\n{items}\n<!-- /wp:navigation -->'
    return wrap("group", {"tagName": "header", "className": "top", "layout": {"type": "default"}},
                f'<header class="wp-block-group top">{wrap("html", {}, brand)}\n{menu}</header>')
