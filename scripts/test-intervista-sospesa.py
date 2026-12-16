#!/usr/bin/env python3
"""Gate editoriale temporaneo; rimuovere soltanto dopo autorizzazione documentata."""
import json
from html.parser import HTMLParser
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_main = False
        self.images = []
        self.links = []
        self.data = []
    def handle_starttag(self, tag, attrs):
        if tag == "main":
            self.in_main = True
        if self.in_main:
            if tag == "img":
                self.images.append(dict(attrs).get("src"))
            if tag == "a":
                self.links.append(dict(attrs).get("href"))
    def handle_endtag(self, tag):
        if tag == "main":
            self.in_main = False
    def handle_data(self, data):
        if self.in_main:
            self.data.append(data)

class TestEditorialGate(unittest.TestCase):
    def test_neutral_page(self):
        raw = (ROOT / "intervista.html").read_text(encoding="utf-8")
        page = Page()
        page.feed(raw)
        self.assertIn("Interviste e contributi", " ".join(page.data))
        self.assertFalse(page.images)
        self.assertIn("sala-stampa.html", page.links)
        self.assertNotIn("Sanità pubblica: la voce del presidente", raw)
        self.assertNotIn("Paolo Terrinoni", raw)
        self.assertNotIn("assets/presidente.png", raw)

    def test_no_catalog_listing(self):
        data = json.loads((ROOT / "dati/catalogo-pubblico.json").read_text(encoding="utf-8"))
        self.assertFalse(any(row.get("percorso") == "intervista.html" for row in data))

    def test_neutral_search_entry(self):
        data = json.loads((ROOT / "dati/indice-ricerca.json").read_text(encoding="utf-8"))
        rows = [row for row in data if row.get("percorso") == "intervista.html"]
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["titolo"], "Interviste e contributi")
        self.assertNotIn("liste d'attesa", rows[0]["testo"])
        self.assertNotIn("Paolo Terrinoni", rows[0]["testo"])

    def test_unreferenced_portrait_removed(self):
        self.assertFalse((ROOT / "assets/presidente.png").exists())
        for path in ROOT.glob("*.html"):
            self.assertNotIn("assets/presidente.png", path.read_text(encoding="utf-8"), path.name)

if __name__ == "__main__":
    unittest.main()
