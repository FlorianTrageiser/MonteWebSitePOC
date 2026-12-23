# Montessori Erding – Website-Entwürfe

Neun Entwürfe für eine neue Website von [montessori-erding.de](https://montessori-erding.de),
gebaut mit den echten Inhalten der heutigen Seite.

**Ansehen:** https://floriantrageiser.github.io/MonteWebSitePOC/

| Entwurf | Stil | Vorschau | WordPress-Theme |
|---|---|---|---|
| 1 · Hand in Hand | verbindet Atelier, Kompass und Wurzeln | [öffnen](https://floriantrageiser.github.io/MonteWebSitePOC/v9/index.html) | `themes/montessori-hand-in-hand` |
| 2 · Regal | spielerisch, Material zum Auswählen | [öffnen](https://floriantrageiser.github.io/MonteWebSitePOC/v8/index.html) | `themes/montessori-regal` |
| 3 · Ein Tag | erzählend & gezeichnet | [öffnen](https://floriantrageiser.github.io/MonteWebSitePOC/v7/index.html) | `themes/montessori-ein-tag` |
| 4 · Zahlenstangen | kräftig & plakativ | [öffnen](https://floriantrageiser.github.io/MonteWebSitePOC/v6/index.html) | `themes/montessori-zahlenstangen` |
| 5 · Atelier | ruhig & redaktionell, Menü links | [öffnen](https://floriantrageiser.github.io/MonteWebSitePOC/v4/index.html) | `themes/montessori-atelier` |
| 6 · Wurzeln | natürlich & warm | [öffnen](https://floriantrageiser.github.io/MonteWebSitePOC/v1/index.html) | `themes/montessori-wurzeln` |
| 7 · Kompass | klar & modern | [öffnen](https://floriantrageiser.github.io/MonteWebSitePOC/v2/index.html) | `themes/montessori-kompass` |
| 8 · Mosaik | modern, Kachel-Raster | [öffnen](https://floriantrageiser.github.io/MonteWebSitePOC/v5/index.html) | `themes/montessori-mosaik` |
| 9 · Farbenspiel | bunt & lebendig | [öffnen](https://floriantrageiser.github.io/MonteWebSitePOC/v3/index.html) | `themes/montessori-farbenspiel` |

Sortiert vom stärksten zum schwächsten Entwurf (`ORDER` in `build/build.py`).

Jeder Entwurf hat Startseite, Kinderhaus, Schule, Verein, Termine & Aufnahme und Kontakt.

## Aufbau

```
build/      Quelle: Inhalte (content.py), Seitenaufbau (common.py, versions.py), Gestaltung (css/)
docs/       erzeugte Vorschau für GitHub Pages (+ Theme-ZIPs in docs/downloads)
themes/     erzeugte WordPress-Block-Themes (eins pro Entwurf)
```

Die Entwürfe Zahlenstangen, Ein Tag und Regal (v6 bis v8) stehen in `versions3.py` und `art3.py`, Hand in Hand (v9) in `version9.py`. `blocks.py` übersetzt sie in WordPress-Blöcke.
Die 3D-Bilder im Entwurf Regal entstehen in `build/render3d`; Schriften liegen in `build/assets/fonts`
(SIL Open Font License) und werden ohne Google-Server geladen.

Vorschau und Theme kommen aus derselben Quelle: Jeder Abschnitt ist ein normaler
WordPress-Block (Gruppe, Überschrift, Absatz, Button, Bild) und lässt sich im Editor bearbeiten.

Neu erzeugen: `python3 build/build.py`

## WordPress

Theme-ZIP aus `docs/downloads/` unter *Design → Themes → Theme hochladen* installieren.
Seiten `kinderhaus`, `schule`, `verein`, `termine`, `kontakt` anlegen und die passende
Vorlage „Seite: …“ einfügen. Details im README des jeweiligen Themes.
Getestet mit WordPress 6.7 (lokal, SQLite).

## Hinweise

- Fotos werden direkt von montessori-erding.de geladen.
- Termine (Stand 26.11.2026) und Texte vor einer Veröffentlichung prüfen.
