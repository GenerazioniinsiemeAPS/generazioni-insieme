#!/usr/bin/env python3
"""Verifica schede pubbliche, percorsi locali e riferimenti del portale."""
import json, re
from pathlib import Path
from bs4 import BeautifulSoup

R = Path(__file__).resolve().parents[1]


def read(n):
    return json.loads((R / "dati" / n).read_text(encoding="utf-8"))


def valid_path(s):
    if not isinstance(s, str) or not re.fullmatch(
        r"(?:[a-zA-Z0-9-]+/)*[a-zA-Z0-9][a-zA-Z0-9._-]*", s
    ):
        return False
    p = (R / s).resolve()
    return p.is_relative_to(R) and p.is_file()


seen = set()
for x in read("catalogo-pubblico.json"):
    assert (
        isinstance(x.get("id"), str) and re.fullmatch("[a-z0-9-]+", x["id"]) and x["id"] not in seen
    ), x
    seen.add(x["id"])
    assert x.get("tipo") in ("foto", "documenti", "notizie"), x["id"]
    assert isinstance(x.get("titolo"), str) and x["titolo"].strip(), x["id"]
    assert isinstance(x.get("descrizione"), str), x["id"]
    assert valid_path(x.get("percorso")), x["id"]
    if x["tipo"] == "foto":
        assert x.get("autorizzazione_pubblicazione") is True, x["id"]
        assert x["descrizione"].strip(), x["id"]
        assert Path(x["percorso"]).suffix.lower() in (".jpg", ".jpeg", ".png", ".webp"), x["id"]
paths = read("indice-pagine.json")
assert len(paths) == len(set(paths))
for p in paths:
    assert valid_path(p) and p.endswith(".html"), p
assert "redazione.html" not in paths and "modulistica.html" not in paths
# La modulistica operativa non deve essere distribuita nel repository pubblico.
assert not (R / "format").exists(), "Cartella format non ammessa nel sito pubblico"
assert not any(
    p.suffix.lower() in (".rtf", ".docx", ".odt")
    for p in R.rglob("*")
    if p.is_file() and ".git" not in p.parts
), "Modelli operativi presenti"
assert all(not x["percorso"].startswith("format/") for x in read("catalogo-pubblico.json"))
assert all(not p.startswith("format/") for p in paths)
for p in R.glob("*.html"):
    s = BeautifulSoup(p.read_text(encoding="utf-8"), "html.parser")
    assert not s.select('a[href^="format/"],[contenteditable="true"]'), p.name
print(
    f"Catalogo: {len(seen)} schede; indice: {len(paths)} pagine; nessun format operativo pubblico; verifiche superate"
)

# Coordinate facoltative: solo città di sedi presenti nell'archivio.
rows = read("sedi.json")
sedi = {x["id"] for x in rows}
assert len(sedi) == len(rows)
assert all(x.get("stato") in ("aperta", "da-validare") for x in rows)
coords = read("coordinate-sedi.json")
assert isinstance(coords, dict) and set(coords) <= sedi
assert all(
    x["id"] in coords for x in rows if x["stato"] == "aperta"
), "Sede aperta senza coordinate"
for key, c in coords.items():
    assert (
        c.get("precisione") == "citta" and isinstance(c.get("nota"), str) and c["nota"].strip()
    ), key
    assert type(c.get("lat")) in (int, float) and -90 <= c["lat"] <= 90, key
    assert type(c.get("lon")) in (int, float) and -180 <= c["lon"] <= 180, key
print(f"Coordinate indicative: {len(coords)} città; verifica superata")
