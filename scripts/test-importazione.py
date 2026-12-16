import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

R = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("importa", R / "scripts/importa-scheda-approvata.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


class Importazione(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / "dati").mkdir()
        (self.root / "dati/catalogo-pubblico.json").write_text("[]")
        (self.root / "notizie").mkdir()
        (self.root / "notizie/prova.txt").write_text("Notizia fittizia", encoding="utf-8")
        self.draft = {
            "stato": "bozza-da-revisionare",
            "autorizzazioni_dichiarate": True,
            "tipo": "notizie",
            "titolo": "Test",
            "descrizione": "Descrizione",
            "anno": 2026,
            "file": {"nome": "originale-privato.txt"},
        }

    def test_approval_and_public_fields(self):
        with self.assertRaises(ValueError):
            m.prepare(self.root, self.draft, "test", "notizie/prova.txt", False)
        _, row = m.prepare(self.root, self.draft, "test", "notizie/prova.txt", True)
        self.assertNotIn("file", row)
        self.assertNotIn("stato", row)
        self.assertEqual(row["percorso"], "notizie/prova.txt")
        self.assertEqual((self.root / "dati/catalogo-pubblico.json").read_text(), "[]")

    def test_reject_paths_and_active_documents(self):
        (self.root / "notizie/attivo.html").write_text("<script></script>")
        for path in [
            "../prova.txt",
            "notizie/attivo.html",
            "notizie/assente.txt",
            "dati/catalogo-pubblico.json",
        ]:
            with self.subTest(path=path), self.assertRaises(ValueError):
                m.prepare(self.root, self.draft, "test", path, True)

    def test_reject_duplicate_and_unapproved(self):
        p = self.root / "dati/catalogo-pubblico.json"
        p.write_text(json.dumps([{"id": "test", "percorso": "notizie/prova.txt"}]))
        with self.assertRaises(ValueError):
            m.prepare(self.root, self.draft, "test", "notizie/prova.txt", True)
        with self.assertRaises(ValueError):
            m.prepare(
                self.root,
                dict(self.draft, autorizzazioni_dichiarate=False),
                "other",
                "notizie/prova.txt",
                True,
            )


if __name__ == "__main__":
    unittest.main()
