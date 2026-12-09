import datetime, importlib.util, json, unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]


def load(name):
    s = importlib.util.spec_from_file_location(name, ROOT / "scripts" / (name + ".py"))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


g = load("genera-rassegna")
r = load("raccogli-rassegna")


class Test(unittest.TestCase):
    def setUp(self):
        self.page = (ROOT / "index.html").read_text()
        self.data = json.loads((ROOT / "dati/rassegna-approvata.json").read_text())

    def test_idempotenza(self):
        self.assertEqual(g.render(self.page, self.data), self.page)

    def test_non_approvata(self):
        self.data["notizie"][0]["approvata"] = False
        with self.assertRaises(ValueError):
            g.render(self.page, self.data)

    def test_host(self):
        self.data["notizie"][0]["url"] = "https://www.forumterzosettore.it.evil.invalid/x"
        with self.assertRaises(ValueError):
            g.render(self.page, self.data)

    def test_escape(self):
        self.data["notizie"][0]["titolo"] = "<script>test</script>"
        self.assertIn("&lt;script&gt;test&lt;/script&gt;", g.render(self.page, self.data))

    def test_fonti_disabilitate(self):
        with patch.object(r, "fetch", side_effect=AssertionError("Rete vietata")):
            for s in json.loads((ROOT / "dati/fonti-rassegna.json").read_text()):
                self.assertEqual(r.collect(s)["proposte"], [])

    def test_feed(self):
        date = datetime.date.today().strftime("%a, %d %b %Y") + " 12:00:00 GMT"
        xml = f"<rss><channel><item><link>https://www.forumterzosettore.it/notizia/</link><pubDate>{date}</pubDate><description>testo da non conservare</description></item><item><link>https://evil.invalid/x</link><pubDate>{date}</pubDate></item></channel></rss>"
        rows = r.parse_feed(xml.encode(), "www.forumterzosettore.it")
        self.assertEqual(len(rows), 1)
        self.assertEqual(set(rows[0]), {"url", "data", "stato"})

    def test_xml_non_ammesso(self):
        with self.assertRaises(ValueError):
            r.parse_feed(b"<!DOCTYPE rss><rss/>", "www.forumterzosettore.it")


if __name__ == "__main__":
    unittest.main()
