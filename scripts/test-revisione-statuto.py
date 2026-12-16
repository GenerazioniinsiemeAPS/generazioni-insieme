#!/usr/bin/env python3
"""Prove sintetiche: non contengono statuto né approvazioni reali."""
import hashlib
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("gate", Path(__file__).with_name("verifica-revisione-statuto.py"))
gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)

class GateTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.directory = Path(self.temp.name)
        self.original = self.directory / "originale.pdf"
        self.original.write_bytes(b"fixture non statutaria")
        self.expected = gate.digest(self.original)
        self.data = {"sha256_originale": self.expected, "pagine": []}
        hashes = []
        for n in range(1, 16):
            path = self.directory / f"pagina-{n:02}.txt"
            path.write_text(f"Test sintetico {n}", encoding="utf-8")
            sha = gate.digest(path)
            hashes.append(f"{n}:{sha}\n")
            self.data["pagine"].append({"pagina": n, "approvata": True, "incertezze": [],
                "revisore_1": {"id": "test-a", "data": "2025-01-01", "esito": "verificata", "sha256_testo": sha},
                "revisore_2": {"id": "test-b", "data": "2025-01-01", "esito": "verificata", "sha256_testo": sha}})
        self.data["approvazione_associativa"] = {"esito": "approvata", "riferimento": "fixture",
            "data": "2025-01-02", "sha256_manifest_testi": hashlib.sha256("".join(hashes).encode()).hexdigest()}

    def check(self):
        (self.directory / "revisione.json").write_text(json.dumps(self.data), encoding="utf-8")
        return gate.check(self.directory, self.original, self.expected)

    def test_complete(self):
        self.assertEqual(self.check(), ([], 15))

    def test_same_reviewer(self):
        self.data["pagine"][0]["revisore_2"]["id"] = " TEST-A "
        errors, count = self.check()
        self.assertTrue(errors)
        self.assertEqual(count, 14)

    def test_text_changed(self):
        (self.directory / "pagina-02.txt").write_text("Modifica", encoding="utf-8")
        errors, count = self.check()
        self.assertTrue(errors)
        self.assertEqual(count, 14)

    def test_duplicate(self):
        self.data["pagine"][0]["pagina"] = 2
        self.assertTrue(self.check()[0])

    def test_unresolved(self):
        self.data["pagine"][0]["incertezze"] = ["Dubbio sintetico"]
        self.assertTrue(self.check()[0])

    def test_missing_approval(self):
        del self.data["approvazione_associativa"]
        errors, count = self.check()
        self.assertTrue(errors)
        self.assertEqual(count, 15)

    def test_original_changed(self):
        self.original.write_bytes(b"changed")
        self.assertTrue(self.check()[0])

    def test_missing_page_file(self):
        (self.directory / "pagina-01.txt").unlink()
        errors, count = self.check()
        self.assertTrue(errors)
        self.assertEqual(count, 14)

    def test_draft(self):
        for row in self.data["pagine"]:
            row.update(approvata=False, revisore_1=None, revisore_2=None)
        errors, count = self.check()
        self.assertTrue(errors)
        self.assertEqual(count, 0)

if __name__ == "__main__":
    unittest.main()
