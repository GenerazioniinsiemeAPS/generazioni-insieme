#!/usr/bin/env python3
"""Collaudi sedi e SEO esclusivamente su una copia temporanea."""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]


class Collaudo(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "sito"
        shutil.copytree(
            ROOT,
            self.root,
            ignore=shutil.ignore_patterns(
                ".git", ".anteprime", "__pycache__", ".venv", "node_modules"
            ),
        )

    def run_script(self, name, *args, success=True):
        result = subprocess.run(
            [sys.executable, str(self.root / "scripts" / name), *args],
            cwd=self.root,
            capture_output=True,
            text=True,
        )
        if success:
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        else:
            self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        return result

    def sede_args(self):
        return [
            "--id=collaudo-fittizio",
            "--citta=Localita <test>",
            "--paese=Test",
            "--indirizzo=Indirizzo fittizio",
            "--email=collaudo@example.invalid",
            "--telefono=+39000000000",
            "--lat=12.34",
            "--lon=-45.67",
        ]

    def test_sede_conferma_duplicati_generazione(self):
        data = self.root / "dati/sedi.json"
        original = data.read_bytes()
        args = self.sede_args()
        self.run_script("aggiungi-sede.py", *args, success=False)
        self.assertEqual(data.read_bytes(), original)
        self.run_script("aggiungi-sede.py", *args, "--conferma")
        after = data.read_bytes()
        coords = self.root / "dati/coordinate-sedi.json"
        self.assertEqual(json.loads(after)[-1]["stato"], "aperta")
        self.assertEqual(json.loads(coords.read_text())["collaudo-fittizio"]["lat"], 12.34)
        coord_after = coords.read_bytes()
        self.run_script("aggiungi-sede.py", *args, "--conferma", success=False)
        self.assertEqual(data.read_bytes(), after)
        self.assertEqual(coords.read_bytes(), coord_after)
        self.run_script("genera-pagine.py")
        page = self.root / "sedi.html"
        rendered = page.read_bytes()
        soup = BeautifulSoup(rendered, "html.parser")
        card = soup.select_one("#sede-collaudo-fittizio")
        self.assertIsNotNone(card)
        self.assertEqual(card.h3.get_text(), "Localita <test>")
        self.assertIsNone(card.find("test"))
        self.assertEqual(
            card.select_one('a[href^="mailto:"]')["href"], "mailto:collaudo@example.invalid"
        )
        self.run_script("genera-pagine.py")
        self.assertEqual(page.read_bytes(), rendered)
        self.run_script("verifica-sito.py")

    def test_sede_interruzione_e_ripristino(self):
        data = self.root / "dati"
        names = ("sedi.json", "coordinate-sedi.json")
        before = {name: (data / name).read_bytes() for name in names}
        # Simula una terminazione reale dopo la prima sostituzione.
        code = """
import os, sys, json
from pathlib import Path
sys.path.insert(0, sys.argv[1])
import sedi_transazione as tx
root = Path(sys.argv[2])
rows, coords = [json.loads((root / n).read_bytes()) for n in tx.NAMES]
rows.append({"id": "test-interruzione"})
coords["test-interruzione"] = {"lat": 0, "lon": 0}
original = tx.atomic_write
def interrupted(path, content):
    original(path, content)
    if path.name == "sedi.json":
        os._exit(73)
tx.atomic_write = interrupted
tx.commit(root, rows, coords)
"""
        result = subprocess.run([sys.executable, "-c", code,
                                 str(self.root / "scripts"), str(data)])
        self.assertEqual(result.returncode, 73)
        self.assertTrue((data / ".sedi-transazione.json").exists())
        self.run_script("verifica-sito.py", success=False)
        self.run_script("aggiungi-sede.py", *self.sede_args(), "--conferma", success=False)
        self.run_script("aggiungi-sede.py", "--ripristina")
        self.assertFalse((data / ".sedi-transazione.json").exists())
        for name in names:
            self.assertEqual((data / name).read_bytes(), before[name])
        self.run_script("aggiungi-sede.py", "--ripristina")
        self.run_script("aggiungi-sede.py", *self.sede_args(), "--conferma")
        self.run_script("genera-pagine.py")
        self.run_script("verifica-sito.py")

    def test_sede_dati_non_validi(self):
        data = self.root / "dati/sedi.json"
        before = data.read_bytes()
        coords = self.root / "dati/coordinate-sedi.json"
        before_coords = coords.read_bytes()
        for index, value in [
            (0, "--id=../test"),
            (1, "--citta= "),
            (4, "--email=errata"),
            (5, "--telefono=abc"),
            (6, "--lat=91"),
            (7, "--lon=nan"),
        ]:
            with self.subTest(value=value):
                args = self.sede_args()
                args[index] = value
                self.run_script("aggiungi-sede.py", *args, "--conferma", success=False)
                self.assertEqual(data.read_bytes(), before)
                self.assertEqual(coords.read_bytes(), before_coords)

    def test_seo_anteprima_produzione_e_ripristino(self):
        config = self.root / "dati/sito.json"

        def configure(domain, live):
            config.write_text(
                json.dumps({"dominio": domain, "indicizzabile": live}), encoding="utf-8"
            )

        configure("http://example.invalid", True)
        self.run_script("configura-seo.py", success=False)
        configure("https://example.invalid", True)
        self.run_script("configura-seo.py")
        self.run_script("verifica-sito.py")
        self.assertTrue((self.root / "sitemap.xml").is_file())
        configure("", False)
        self.run_script("configura-seo.py")
        self.run_script("verifica-sito.py")
        self.assertFalse((self.root / "sitemap.xml").exists())

    def test_seo_dominio_ufficiale_e_protezioni(self):
        import xml.etree.ElementTree as ET

        domain = "https://www.generazioniinsieme.org"
        config = self.root / "dati/sito.json"
        original = json.loads(config.read_text())
        self.assertEqual(original["dominio"], domain)
        self.assertIsInstance(original["indicizzabile"], bool)
        self.run_script("verifica-sito.py")
        config.write_text(json.dumps({"dominio": domain, "indicizzabile": True}), encoding="utf-8")
        self.run_script("configura-seo.py")
        self.run_script("verifica-sito.py")
        expected = set()
        for page in self.root.glob("*.html"):
            url = domain + "/" + ("" if page.name == "index.html" else page.name)
            expected.add(url)
            soup = BeautifulSoup(page.read_text(), "html.parser")
            self.assertEqual([x.get("href") for x in soup.select("link[rel=canonical]")], [url])
            self.assertEqual(
                [x.get("content") for x in soup.select('meta[property="og:url"]')], [url]
            )
            self.assertEqual(soup.select_one("meta[name=robots]")["content"], "index,follow")
        locations = [x.text for x in ET.parse(self.root / "sitemap.xml").findall("{*}url/{*}loc")]
        self.assertEqual(set(locations), expected)
        self.assertEqual(len(locations), len(expected))
        self.assertIn("Sitemap: " + domain + "/sitemap.xml", (self.root / "robots.txt").read_text())
        config.write_text(json.dumps({"dominio": domain, "indicizzabile": False}), encoding="utf-8")
        self.run_script("configura-seo.py")
        self.run_script("verifica-sito.py")
        self.assertFalse((self.root / "sitemap.xml").exists())


if __name__ == "__main__":
    unittest.main()
