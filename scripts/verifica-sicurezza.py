#!/usr/bin/env python3
"""Controlli statici di igiene del portale; non sono un penetration test."""
import sys
from pathlib import Path
from urllib.parse import urlsplit, unquote
from bs4 import BeautifulSoup

R = Path(__file__).resolve().parents[1]


def local(url):
    if not isinstance(url, str) or not url.strip() or "\\" in url:
        return False
    u = urlsplit(url)
    return not u.scheme and not u.netloc and not url.startswith("//")


def inspect(s):
    errors = []
    for tag in s.find_all(True):
        if tag.name in ("iframe", "frame", "object", "embed", "base"):
            errors.append("Elemento incorporato o modifica base URL: " + tag.name)
        if tag.name == "meta" and tag.get("http-equiv", "").lower() == "refresh":
            errors.append("Redirect automatico")
        if tag.name == "script" and (not tag.get("src") or not local(tag["src"])):
            errors.append("Script inline o non locale")
        if tag.name == "form" and (tag.get("action") or tag.select("[name]")):
            errors.append("Modulo con destinazione o campi trasmissibili")
        if tag.has_attr("formaction") or tag.has_attr("ping"):
            errors.append("Destinazione di invio non ammessa")
        if tag.name == "input" and tag.get("type", "").lower() == "password":
            errors.append("Raccolta password non prevista")
        for key in tag.attrs:
            if key.lower().startswith("on"):
                errors.append("Gestore evento inline")
        for key in ("src", "poster", "data"):
            if tag.has_attr(key) and not local(tag[key]):
                errors.append("Risorsa non locale: " + key)
        if tag.has_attr("srcset"):
            for item in tag["srcset"].split(","):
                if not item.strip() or not local(item.strip().split()[0]):
                    errors.append("srcset non locale")
        if tag.name == "link":
            rel = set(tag.get("rel", []))
            if rel & {"preconnect", "dns-prefetch", "prefetch", "prerender", "modulepreload"}:
                errors.append("Connessione anticipata")
            if rel & {"stylesheet", "icon", "preload", "apple-touch-icon"} and not local(
                tag.get("href")
            ):
                errors.append("Risorsa link non locale")
        if tag.name == "a":
            href = tag.get("href", "").strip()
            if (
                "github.com/login" in href.lower()
                or "redazione-generazioni-insieme" in href.lower()
            ):
                errors.append("Collegamento alla redazione privata nel sito pubblico")
            if href and urlsplit(href).scheme.lower() not in ("", "https", "http", "mailto", "tel"):
                errors.append("Schema link non ammesso")
    return errors


# Fixture isolate: non salvare contenuti di prova nel portale.
for fixture in [
    '<iframe src="https://example.invalid"></iframe>',
    '<script src="//example.invalid/a.js"></script>',
    '<form action="https://example.invalid"><input name="mail"></form>',
    '<a href="javascript:alert(1)">x</a>',
    '<img srcset="https://example.invalid/a.jpg 2x">',
    '<link rel="preconnect" href="https://example.invalid">',
    '<button onclick="alert(1)">x</button>',
]:
    assert inspect(BeautifulSoup(fixture, "html.parser")), fixture
assert not inspect(
    BeautifulSoup(
        '<script src="assets/site.js"></script><a href="https://example.invalid/">Consulta</a><form><input id="email"></form>',
        "html.parser",
    )
)
pages = sorted(R.glob("*.html")) + sorted((R / "format").glob("*.html"))
errors = []
for p in pages:
    for e in inspect(BeautifulSoup(p.read_text(encoding="utf-8"), "html.parser")):
        errors.append(str(p.relative_to(R)) + ": " + e)
print(f"Controlli statici di sicurezza: {len(pages)} pagine; 8 fixture; {len(errors)} errori")
for e in errors:
    print(e)
sys.exit(bool(errors))
