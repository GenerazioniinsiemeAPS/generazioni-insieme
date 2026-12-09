#!/usr/bin/env python3
"""Attivare indicizzabile e dominio solo nel ramo approvato per la pubblicazione."""
from pathlib import Path
import json, xml.etree.ElementTree as ET
from urllib.parse import urlsplit
from bs4 import BeautifulSoup
from formato_html import serialize_html

R = Path(__file__).resolve().parents[1]
c = json.loads((R / "dati/sito.json").read_text())
d = c["dominio"].rstrip("/")
live = c["indicizzabile"]
if not isinstance(live, bool):
    raise ValueError("indicizzabile deve essere booleano")
if live:
    u = urlsplit(d)
    if u.scheme != "https" or not u.hostname or u.username or u.password or u.query or u.fragment:
        raise ValueError("Dominio HTTPS non valido")
# Rigenera i metadati per evitare duplicati e mantenere coerenti le URL.
urls = []
for p in sorted(R.glob("*.html")):
    s = BeautifulSoup(p.read_text(), "html.parser")
    meta = s.select_one("meta[name=robots]")
    meta["content"] = "index,follow" if live else "noindex,nofollow"
    for t in s.select('link[rel=canonical],meta[property="og:url"]'):
        t.decompose()
    if live:
        url = d + "/" + ("" if p.name == "index.html" else p.name)
        urls.append(url)
        s.head.append(s.new_tag("link", rel="canonical", href=url))
        s.head.append(s.new_tag("meta", attrs={"property": "og:url", "content": url}))
    p.write_text(serialize_html(s))
if live:
    ns = "http://www.sitemaps.org/schemas/sitemap/0.9"
    ET.register_namespace("", ns)
    root = ET.Element("{" + ns + "}urlset")
    for u in urls:
        ET.SubElement(ET.SubElement(root, "{" + ns + "}url"), "{" + ns + "}loc").text = u
    # Mantiene la sitemap leggibile e riproducibile dopo ogni generazione.
    ET.indent(root, space="  ")
    ET.ElementTree(root).write(R / "sitemap.xml", encoding="utf-8", xml_declaration=True)
    (R / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: " + d + "/sitemap.xml\n")
else:
    (R / "sitemap.xml").unlink(missing_ok=True)
    (R / "robots.txt").write_text(
        "User-agent: *\nDisallow: /\n# PRE-PUBBLICAZIONE: indicizzazione sospesa.\n"
    )
