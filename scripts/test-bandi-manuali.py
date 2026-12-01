import importlib.util
import json
import shutil
import tempfile
import unittest
from pathlib import Path

R = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("manuali", R / "scripts/gestisci-bandi-manuali.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

class TestManuali(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / "dati").mkdir()
        shutil.copyfile(R / "dati/fonti-bandi.json", self.root / "dati/fonti-bandi.json")
        self.path = self.root / "dati/bandi-manuali.json"
        self.path.write_text("[]")
        self.url = "https://www.comune.roma.it/web/it/bando-concorso.page?contentId=TEST"
        self.title = "Avviso fittizio per test del Terzo Settore"

    def test_confirm_duplicate_and_status(self):
        with self.assertRaises(ValueError):
            m.add(self.root, "roma", self.title, self.url, False)
        m.add(self.root, "roma", self.title, self.url, True)
        rows = json.loads(self.path.read_text())
        self.assertEqual(rows[0]["stato"], "da-verificare")
        with self.assertRaises(ValueError):
            m.add(self.root, "roma", self.title, self.url, True)
        self.assertEqual(len(json.loads(self.path.read_text())), 1)

    def test_reject_unsafe_url(self):
        for url in ["https://evil.invalid/web/it/bando-concorso.page",
                    "https://sso.comune.roma.it/web/it/bando-concorso.page",
                    "http://www.comune.roma.it/web/it/bando-concorso.page",
                    "https://www.comune.roma.it:8443/web/it/bando-concorso.page",
                    "https://www.comune.roma.it/area-riservata"]:
            with self.subTest(url=url), self.assertRaises(ValueError):
                m.add(self.root, "roma", self.title, url, True)
        self.assertEqual(json.loads(self.path.read_text()), [])

if __name__ == "__main__":
    unittest.main()
