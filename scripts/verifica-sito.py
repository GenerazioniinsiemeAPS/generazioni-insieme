#!/usr/bin/env python3
import json, subprocess, sys
from pathlib import Path
from urllib.parse import unquote, urlsplit
from bs4 import BeautifulSoup

R = Path(__file__).resolve().parents[1]
errors = []
from sedi_transazione import check as check_sedi
try:
    check_sedi(R / "dati")
except (ValueError, KeyError, OSError, TypeError) as exc:
    errors.append("Integrità sedi: " + str(exc))
pages = {p: BeautifulSoup(p.read_text(), "html.parser") for p in R.glob("*.html")}
n = 0
for p, s in pages.items():
    if len(s.select("h1")) != 1:
        errors.append(f"{p.name}: H1")
    if not s.title or not s.select_one("meta[name=description]") or not s.html.get("lang"):
        errors.append(f"{p.name}: metadati")
    ids = [x["id"] for x in s.select("[id]")]
    if len(ids) != len(set(ids)):
        errors.append(f"{p.name}: ID duplicato")
    for img in s.select("img"):
        if not img.has_attr("alt"):
            errors.append(f"{p.name}: alt mancante")
    for a in s.select('a[target="_blank"]'):
        if "noopener" not in a.get("rel", []):
            errors.append(f"{p.name}: noopener")
    for tag in s.select("[href],[src]"):
        for attr in ("href", "src"):
            if not tag.get(attr):
                continue
            u = urlsplit(tag[attr])
            if u.scheme or u.netloc:
                continue
            n += 1
            target = (p.parent / unquote(u.path)).resolve() if u.path else p
            if not target.is_file():
                errors.append(f"{p.name}: {tag[attr]} non trovato")
                continue
            if u.fragment and target in pages and not pages[target].find(id=unquote(u.fragment)):
                errors.append(f"{p.name}: {tag[attr]} frammento")
    for form in s.select("form"):
        if form.select("[name]"):
            errors.append(f"{p.name}: campi GET potenzialmente esposti")
for p in R.glob("dati/*.json"):
    json.loads(p.read_text())
for p in R.glob("assets/*.js"):
    if subprocess.run(["node", "--check", str(p)]).returncode:
        errors.append(p.name + ": JS")
# Blocco pubblicazione intenzionale; non modificare prima dell'autorizzazione.
config = json.loads((R / "dati/sito.json").read_text())
robots = (R / "robots.txt").read_text()
if config["indicizzabile"]:
    import xml.etree.ElementTree as ET

    expected = {
        config["dominio"].rstrip("/") + "/" + ("" if p.name == "index.html" else p.name)
        for p in pages
    }
    try:
        actual = {x.text for x in ET.parse(R / "sitemap.xml").findall("{*}url/{*}loc")}
        if expected != actual:
            errors.append("Sitemap incoerente")
    except Exception:
        errors.append("Sitemap assente o non valida")
    for p, s in pages.items():
        url = config["dominio"].rstrip("/") + "/" + ("" if p.name == "index.html" else p.name)
        if [x.get("href") for x in s.select("link[rel=canonical]")] != [url]:
            errors.append(p.name + ": canonical")
    if "Disallow: /" in robots:
        errors.append("Robots: indicizzazione bloccata")
else:
    if (R / "sitemap.xml").exists():
        errors.append("Sitemap presente in anteprima")
    for p, s in pages.items():
        if s.select('link[rel=canonical],meta[property="og:url"]'):
            errors.append(p.name + ": URL SEO di produzione in anteprima")
    if "Disallow: /" not in robots:
        errors.append("Robots: blocco anteprima inatteso")
    for p, s in pages.items():
        if s.select_one("meta[name=robots]").get("content") != "noindex,nofollow":
            errors.append(p.name + ": robots anteprima")
print(f"HTML {len(pages)}, riferimenti {n}, errori {len(errors)}")
print("\n".join(errors))
sys.exit(bool(errors))
