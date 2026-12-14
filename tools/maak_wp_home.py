#!/usr/bin/env python3
"""Maakt de WordPress-homepage (blokken) van bootcomputer.nl uit inhoud.json.

Gebruik:  python3 tools/maak_wp_home.py media.json > home.html
  media.json: {"bestandsnaam.jpg": {"id": 13, "url": "https://.../bestandsnaam.jpg"}, ...}
  (haal op met wp eval; zie AGENTS.md). Daarna: wp post update <ID> home.html

Let op: de homepage is daarna gewoon in WordPress te bewerken. Draai dit script alleen opnieuw als je de
WordPress-versie bewust weer gelijk wilt trekken met inhoud.json; handmatige wijzigingen in WordPress gaan dan verloren.
Opmaak hoort bij de klassen bc-* (Extra CSS in de site-editor van WordPress).
"""
import json
import pathlib
import sys
from html import escape

ROOT = pathlib.Path(__file__).resolve().parent.parent
d = json.loads((ROOT / "inhoud.json").read_text(encoding="utf-8"))
media = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))


def e(t):
    return escape(t, quote=False)


def ea(t):
    return escape(t, quote=True)


def blk(naam, attrs, inner):
    a = (" " + json.dumps(attrs, ensure_ascii=False, separators=(",", ":"))) if attrs else ""
    return f"<!-- wp:{naam}{a} -->\n{inner}\n<!-- /wp:{naam} -->"


def heading(tekst, level=2):
    return blk("heading", {"level": level} if level != 2 else None,
               f'<h{level} class="wp-block-heading">{e(tekst)}</h{level}>')


def para(tekst, cls=None, html=False):
    t = tekst if html else e(tekst)
    if cls:
        return blk("paragraph", {"className": cls}, f'<p class="{cls}">{t}</p>')
    return blk("paragraph", None, f"<p>{t}</p>")


def image(bestand, alt, cls=None, caption=None, align=None):
    m = media[pathlib.Path(bestand).name]
    attrs = {"id": m["id"], "sizeSlug": "full", "linkDestination": "none"}
    if align:
        attrs["align"] = align
    if cls:
        attrs["className"] = cls
    klassen = ["wp-block-image"] + ([f"align{align}"] if align else []) + ["size-full"] + ([cls] if cls else [])
    cap = f'<figcaption class="wp-element-caption">{e(caption)}</figcaption>' if caption else ""
    return blk("image", attrs,
               f'<figure class="{" ".join(klassen)}"><img src="{m["url"]}" alt="{ea(alt)}" class="wp-image-{m["id"]}"/>{cap}</figure>')


def group(inner, cls=None, anchor=None, layout=None, align=None, tag=None):
    attrs = {}
    if tag:
        attrs["tagName"] = tag
    if align:
        attrs["align"] = align
    if cls:
        attrs["className"] = cls
    if layout:
        attrs["layout"] = layout
    klassen = ["wp-block-group"] + ([f"align{align}"] if align else []) + ([cls] if cls else [])
    idattr = f' id="{anchor}"' if anchor else ""
    t = tag or "div"
    return blk("group", attrs or None, f'<{t}{idattr} class="{" ".join(klassen)}">' + "\n".join(inner) + f"</{t}>")


def button(tekst, link, outline=False):
    attrs = {"className": "is-style-outline"} if outline else None
    cls = "wp-block-button is-style-outline" if outline else "wp-block-button"
    return blk("button", attrs,
               f'<div class="{cls}"><a class="wp-block-button__link wp-element-button" href="{ea(link)}">{e(tekst)}</a></div>')


def buttons(knoppen):
    return blk("buttons", None, '<div class="wp-block-buttons">' + "\n".join(knoppen) + "</div>")


def lijst(items, cls=None, links=False, html=False):
    li = []
    for it in items:
        inner = f'<a href="{ea(it["link"])}">{e(it["tekst"])}</a>' if links else (it if html else e(it))
        li.append(blk("list-item", None, f"<li>{inner}</li>"))
    attrs = {"className": cls} if cls else None
    ulcls = "wp-block-list" + (f" {cls}" if cls else "")
    return blk("list", attrs, f'<ul class="{ulcls}">' + "\n".join(li) + "</ul>")


def columns(cols, va="center"):
    inner = []
    for c in cols:
        inner.append(blk("column", {"verticalAlignment": va},
                         f'<div class="wp-block-column is-vertically-aligned-{va}">' + "\n".join(c) + "</div>"))
    return blk("columns", {"verticalAlignment": va},
               f'<div class="wp-block-columns are-vertically-aligned-{va}">' + "\n".join(inner) + "</div>")


GRID = lambda w: {"type": "grid", "minimumColumnWidth": w}
CON = {"type": "constrained"}
uit = []

# Testfase-banner
uit.append(group([para(f"<strong>Let op:</strong> {e(d['banner'])}", html=True)], cls="bc-banner", align="full", layout=CON))

# Hero
hk = [button(k["tekst"], k["link"], outline=(k.get("soort") != "hoofd")) for k in d["hero_knoppen"]]
uit.append(group([columns([
    [heading(d["naam"], 1), para(d["ondertitel"], "bc-ondertitel"), para(d["pitch"], "bc-pitch"), buttons(hk)],
    [image(d["hero_afbeelding"]["bestand"], d["hero_afbeelding"]["alt"], cls="bc-scherm")],
])], cls="bc-hero", align="full", layout=CON))

# Functies met afbeelding
kaarten = [group([image(f["afbeelding"], f.get("alt", "")), heading(f["titel"], 3), para(f["tekst"])], cls="bc-kaart bc-met-beeld")
           for f in d["functies"]]
uit.append(group([heading(d["functies_titel"]), group(kaarten, cls="bc-raster", layout=GRID("240px"))],
                 cls="bc-sectie", anchor="functies", layout=CON))

# Bootcomputer en BKOS
namen = [group([heading(n["titel"], 3), para(n["tekst"])], cls="bc-kaart bc-naam") for n in d["namen"]]
uit.append(group([heading(d["namen_titel"]), group(namen, cls="bc-raster", layout=GRID("260px")),
                  para(d["namen_voorheen"], "bc-klein")], cls="bc-sectie", anchor="namen", layout=CON))

# Werkt zonder internet
ck = [group([heading(c["titel"], 3), para(c["tekst"])], cls="bc-kaart bc-connect") for c in d["connect"]]
ca = d["connect_afbeelding"]
uit.append(group([heading(d["connect_titel"]), para(d["connect_intro"]),
                  columns([ck, [image(ca["bestand"], ca["alt"], cls="bc-schema")]], va="top")],
                 cls="bc-sectie", anchor="connect", layout=CON))

# Meldingen via WhatsApp (CallMeBot)
if d.get("meldingen"):
    mi = [f"<strong>{e(m['titel'])}.</strong> {e(m['tekst'])}" for m in d["meldingen"]]
    links_kol = [lijst(mi, html=True),
                 group([heading(d["meldingen_let_op_titel"], 3), para(d["meldingen_let_op"])], cls="bc-kaart bc-connect")]
    ma = d["meldingen_afbeelding"]
    uit.append(group([heading(d["meldingen_titel"]), para(d["meldingen_intro"]),
                      columns([links_kol, [image(ma["bestand"], ma["alt"], cls="bc-schema")]], va="top")],
                     cls="bc-sectie", anchor="meldingen", layout=CON))

# Zo ziet het eruit
fig = [image(s["bestand"], s["onderschrift"], caption=s["onderschrift"]) for s in d["schermen"] if s.get("bestand")]
uit.append(group([heading(d["schermen_titel"]), group(fig, cls="bc-raster bc-galerij", layout=GRID("420px")),
                  buttons([button("Probeer de demo", d["hero_knoppen"][0]["link"], outline=True)])],
                 cls="bc-sectie", anchor="schermen", layout=CON))

# Hardware
ha = d["hardware_afbeelding"]
uit.append(group([heading(d["hardware_titel"]),
                  columns([[lijst(d["hardware"])], [image(ha["bestand"], ha["alt"], cls="bc-schema")]], va="top")],
                 cls="bc-sectie", anchor="hardware", layout=CON))

# Downloads
dk = []
for x in d["downloads"]:
    inner = [heading(x["titel"], 3), para(x["tekst"])]
    if x.get("link"):
        inner.append(buttons([button(x.get("knop") or "Download", x["link"], outline=True)]))
    else:
        inner.append(para(x.get("knop") or "Binnenkort", "bc-binnenkort"))
    dk.append(group(inner, cls="bc-kaart bc-download"))
uit.append(group([heading(d["downloads_titel"]), para(d["downloads_intro"]), group(dk, cls="bc-raster", layout=GRID("240px"))],
                 cls="bc-sectie", anchor="downloads", layout=CON))

# Sfeerfoto
if "foto-boot-band.jpg" in media:
    uit.append(image("foto-boot-band.jpg", "De boot van de maker onder zeil, met rode zeilen", cls="bc-band", align="full"))

# Meedoen, licentie, disclaimer
uit.append(group([heading(d["meedoen_titel"]), para(d["meedoen"]), lijst(d["meedoen_links"], "bc-links", links=True)],
                 cls="bc-sectie", anchor="meedoen", layout=CON))
uit.append(group([heading(d["licentie_titel"]), para(d["licentie"]), lijst(d["licentie_links"], "bc-links", links=True)],
                 cls="bc-sectie", anchor="licentie", layout=CON))
uit.append(group([heading(d["disclaimer_titel"]), para(d["disclaimer"])], cls="bc-sectie", anchor="disclaimer", layout=CON))

print("\n\n".join(uit))
