#!/usr/bin/env python3
"""Prove sintetiche del candidato privato; nessun testo statutario reale."""
import importlib.util
import json
from pathlib import Path
import unittest
from html.parser import HTMLParser
import hashlib

def load(name, file):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(file))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

renderer = load("renderer", "genera-html-statuto.py")
fixtures = load("fixtures", "test-revisione-statuto.py")

class TextParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_text = False
        self.pages = []
    def handle_starttag(self, tag, attrs):
        if tag == "div" and dict(attrs).get("class") == "testo":
            self.in_text = True
            self.pages.append("")
    def handle_endtag(self, tag):
        if tag == "div":
            self.in_text = False
    def handle_data(self, data):
        if self.in_text:
            self.pages[-1] += data

class TestCandidate(unittest.TestCase):
    def setUp(self):
        self.fixture = fixtures.GateTests()
        self.fixture.setUp()
        self.addCleanup(self.fixture.doCleanups)
        self.directory = self.fixture.directory

    def generate(self):
        (self.directory / "revisione.json").write_text(json.dumps(self.fixture.data), encoding="utf-8")
        return renderer.generate(self.directory, self.fixture.original, self.fixture.expected)

    def test_exact_text_and_escape(self):
        path = self.directory / "pagina-03.txt"
        path.write_bytes(b"Paragrafo <script>test</script> & testo\r\n\r\nSecondo paragrafo.\n")
        row = self.fixture.data["pagine"][2]
        for key in ("revisore_1", "revisore_2"):
            row[key]["sha256_testo"] = renderer.gate.digest(path)
        manifest = "".join(f"{n}:{renderer.gate.digest(self.directory / f'pagina-{n:02}.txt')}\n" for n in range(1,16))
        self.fixture.data["approvazione_associativa"]["sha256_manifest_testi"] = hashlib.sha256(manifest.encode()).hexdigest()
        result = self.generate().read_text(encoding="utf-8")
        p = TextParser(); p.feed(result)
        self.assertEqual(len(p.pages), 15)
        self.assertEqual(p.pages, [(self.directory / f"pagina-{n:02}.txt").read_text(encoding="utf-8") for n in range(1,16)])
        self.assertNotIn("<script>", result)
        self.assertNotIn("test-a", result)
        self.assertIn('lang="it"', result)
        self.assertIn('content="noindex,nofollow"', result)
        self.assertEqual(result.count('href="#titolo-'), 15)

    def test_unapproved(self):
        del self.fixture.data["approvazione_associativa"]
        with self.assertRaises(ValueError):
            self.generate()
        self.assertFalse((self.directory / renderer.NAME).exists())

    def test_text_modified(self):
        (self.directory / "pagina-01.txt").write_text("Alterato")
        with self.assertRaises(ValueError):
            self.generate()
        self.assertFalse((self.directory / renderer.NAME).exists())

    def test_original_modified(self):
        self.fixture.original.write_bytes(b"alterato")
        with self.assertRaises(ValueError):
            self.generate()

    def test_no_overwrite(self):
        target = self.generate()
        initial = target.read_bytes()
        with self.assertRaises(ValueError):
            self.generate()
        self.assertEqual(target.read_bytes(), initial)

if __name__ == "__main__":
    unittest.main()
