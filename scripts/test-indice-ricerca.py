#!/usr/bin/env python3
"""Test isolati del generatore di ricerca; nessuna modifica al sito."""
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("genera-indice-ricerca.py")
spec = importlib.util.spec_from_file_location("indice_ricerca", SCRIPT)
generator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(generator)


class IndexTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / "dati").mkdir()
        self.manifest = self.root / "dati/indice-pagine.json"
        self.target = self.root / "dati/indice-ricerca.json"
        self.write_page(
            "bandi.html",
            '<meta name="description" content="Opportunità &amp; cultura">'
            "<header>MENU ESTRANEO</header>"
            "<main><h1>Bandi &amp; finanziamenti</h1><p>Città <b>solidale</b>.</p></main>"
            "<footer>PIÈ DI PAGINA</footer>",
        )
        self.write_page("altro.html", "<main><p>Contenuto locale</p></main>")
        self.write_page("redazione.html", "<main>RISERVATO-FITTIZIO</main>")
        self.set_paths(["bandi.html", "altro.html"])

    def write_page(self, name, html):
        (self.root / name).write_text(html, encoding="utf-8")

    def set_paths(self, paths):
        self.manifest.write_text(json.dumps(paths), encoding="utf-8")

    def cli(self, mode):
        # Esegue il modulo originale con una radice temporanea, non quella del sito.
        code = (
            "import runpy,sys;"
            "m=runpy.run_path(sys.argv[1]);"
            "from pathlib import Path;"
            "m['main'].__globals__['ROOT']=Path(sys.argv[2]);"
            "sys.argv=[sys.argv[1],sys.argv[3]];"
            "m['main']()"
        )
        return subprocess.run(
            [sys.executable, "-c", code, str(SCRIPT), str(self.root), mode],
            capture_output=True,
            text=True,
            timeout=30,
        )

    def test_extract_and_classify(self):
        rows = generator.build(self.root)
        self.assertEqual(
            rows[0],
            {
                "titolo": "Bandi & finanziamenti",
                "descrizione": "Opportunità & cultura",
                "testo": "Bandi & finanziamentiCittà solidale.",
                "tipo": "bandi",
                "percorso": "bandi.html",
            },
        )
        self.assertEqual(rows[1]["titolo"], "altro.html")
        self.assertEqual(rows[1]["descrizione"], "")
        self.assertEqual(rows[1]["tipo"], "altro")
        self.assertEqual([x["percorso"] for x in rows], ["bandi.html", "altro.html"])
        output = generator.serialize(rows)
        self.assertNotIn("RISERVATO-FITTIZIO", output)
        self.assertNotIn("MENU ESTRANEO", output)
        self.assertNotIn("PIÈ DI PAGINA", output)
        self.assertEqual(json.loads(output), rows)
        self.assertTrue(output.endswith("\n"))
        self.assertEqual(output, generator.serialize(generator.build(self.root)))

    def test_dom_text_whitespace_and_special_elements(self):
        self.write_page("altro.html", "<main>\n  <h1>A</h1>\n  <!-- ignorato -->"
                        "<noscript><p>B</p></noscript><textarea>\nC &amp; D</textarea>"
                        "<table><tr><td>E</td></tr></table>\n</main>")
        self.assertEqual(generator.build(self.root)[1]["testo"], "\n  A\n  BC & DE\n")

    def test_excluded_pages(self):
        for name in sorted(generator.EXCLUDED):
            with self.subTest(name=name):
                self.set_paths([name])
                with self.assertRaises(ValueError):
                    generator.build(self.root)

    def test_invalid_manifests(self):
        for paths in (
            [],
            {},
            "bandi.html",
            [7],
            ["bandi.html", "bandi.html"],
            ["../bandi.html"],
            ["/bandi.html"],
            ["format/lettera.html"],
            ["https://example.invalid/a.html"],
            ["documento.pdf"],
            ["mancante.html"],
        ):
            with self.subTest(paths=paths):
                self.set_paths(paths)
                with self.assertRaises(ValueError):
                    generator.build(self.root)

    def test_symlink_rejected(self):
        (self.root / "alias.html").symlink_to(self.root / "bandi.html")
        self.set_paths(["alias.html"])
        with self.assertRaises(ValueError):
            generator.build(self.root)

    def test_main_required_and_unique(self):
        for html in ("<h1>Senza main</h1>", "<main>Uno</main><main>Due</main>"):
            with self.subTest(html=html):
                self.write_page("bandi.html", html)
                with self.assertRaises(ValueError):
                    generator.build(self.root)

    def test_cli_measure_generate_verify_refresh(self):
        measure = self.cli("--misura")
        self.assertEqual(measure.returncode, 0, measure.stderr)
        self.assertFalse(self.target.exists())
        self.assertNotEqual(self.cli("--verifica").returncode, 0)
        first = self.cli("--genera")
        self.assertEqual(first.returncode, 0, first.stderr)
        original = self.target.read_bytes()
        self.assertEqual(original, generator.serialize(generator.build(self.root)).encode("utf-8"))
        self.assertEqual(self.cli("--verifica").returncode, 0)
        self.assertEqual(self.cli("--genera").returncode, 0)
        self.assertEqual(self.target.read_bytes(), original)
        self.write_page("altro.html", "<main>Contenuto aggiornato</main>")
        self.assertNotEqual(self.cli("--verifica").returncode, 0)
        self.assertEqual(self.target.read_bytes(), original)
        self.assertEqual(self.cli("--genera").returncode, 0)
        self.assertEqual(self.cli("--verifica").returncode, 0)
        self.assertIn("Contenuto aggiornato", self.target.read_text(encoding="utf-8"))
        self.assertFalse(self.target.with_suffix(".tmp").exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
