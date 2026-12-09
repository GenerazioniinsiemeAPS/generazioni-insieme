#!/usr/bin/env python3
"""Genera soltanto l'HTML locale da una selezione editoriale revisionata."""
import argparse, datetime, json
from pathlib import Path
from urllib.parse import urlsplit
from bs4 import BeautifulSoup
from formato_html import serialize_html

ROOT = Path(__file__).resolve().parents[1]
FONTI = {
    "Forum Terzo Settore": {"www.forumterzosettore.it"},
    "Cantiere Terzo Settore": {"www.cantiereterzosettore.it"},
    "CSVnet": {"csvnet.it", "www.csvnet.it"},
}
MESI = "gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre".split()


def label(s):
    d = datetime.date.fromisoformat(s)
    return f"{d.day} {MESI[d.month-1]} {d.year}"


def render(page, data):
    selected = datetime.date.fromisoformat(data["selezione"])
    if selected > datetime.date.today():
        raise ValueError("Selezione futura")
    rows = data["notizie"]
    if not 3 <= len(rows) <= 8:
        raise ValueError("Da 3 a 8 schede")
    soup = BeautifulSoup(page, "html.parser")

    def one(selector):
        matches = soup.select(selector)
        if len(matches) != 1:
            raise ValueError("Elemento non univoco: " + selector)
        return matches[0]

    track = one("#news-track")
    counter = one("#news-position")
    date = one("#rassegna-terzo-settore > .wrap > p > time")
    track.clear()
    seen = set()

    def tag(name, text=None, **attrs):
        t = soup.new_tag(name, attrs=attrs)
        if text is not None:
            t.string = text
        return t

    for n in sorted(rows, key=lambda x: x["data"], reverse=True):
        if n.get("approvata") is not True:
            raise ValueError("Scheda non revisionata")
        d = datetime.date.fromisoformat(n["data"])
        if d > selected:
            raise ValueError("Articolo futuro rispetto alla selezione")
        u = urlsplit(n["url"])
        if (
            u.scheme != "https"
            or u.netloc not in FONTI.get(n["fonte"], set())
            or not u.path.strip("/")
            or u.fragment
            or n["url"] in seen
            or any(ord(c) < 33 for c in n["url"])
        ):
            raise ValueError("Link non ammesso o duplicato")
        seen.add(n["url"])
        for k, lim in (("categoria", 80), ("fonte", 80), ("titolo", 150), ("sintesi", 400)):
            if not isinstance(n[k], str) or not n[k].strip() or len(n[k]) > lim:
                raise ValueError("Campo non valido: " + k)
        card = tag("article", **{"class": "news-card"})
        link = tag(
            "a",
            **{
                "class": "news-story",
                "href": n["url"],
                "target": "_blank",
                "rel": "noopener noreferrer",
            },
        )
        link.append(tag("p", n["categoria"], **{"class": "eyebrow"}))
        meta = tag("p", **{"class": "news-meta"})
        meta.append(n["fonte"] + " · ")
        meta.append(tag("time", label(n["data"]), datetime=n["data"]))
        link.append(meta)
        link.append(tag("h3", n["titolo"]))
        link.append(tag("p", n["sintesi"]))
        link.append(
            tag("span", "Leggi la notizia originale (nuova scheda)", **{"class": "news-read"})
        )
        card.append(link)
        track.append(card)
    date["datetime"] = data["selezione"]
    date.string = label(data["selezione"])
    counter.string = f"1 di {len(rows)}"
    return serialize_html(soup)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--verifica", action="store_true")
    a = p.parse_args()
    f = ROOT / "index.html"
    original = f.read_text(encoding="utf-8")
    output = render(
        original, json.loads((ROOT / "dati/rassegna-approvata.json").read_text(encoding="utf-8"))
    )
    if a.verifica:
        if output != original:
            raise SystemExit("Rassegna da rigenerare")
    else:
        f.write_text(output, encoding="utf-8")
    print("Rassegna revisionata: verifica completata; nessun deployment")
