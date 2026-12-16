import importlib.util, unittest, json, tempfile, contextlib, io
from unittest.mock import patch
from pathlib import Path

R = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("bandi", R / "scripts/aggiorna-bandi.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


class Test(unittest.TestCase):
    def test_filters(self):
        for s in json.loads((R / "dati/fonti-bandi.json").read_text()):
            path = s["paths"][0] + (
                "123"
                if s["id"] == "lazio"
                else "test" if s["id"] == "aprilia" else "?contentId=BEC1"
            )
            u = "https://" + s["hosts"][0] + path
            html = f'<main><a href="{u}">Avviso per associazioni del Terzo Settore</a><a href="{u}">Avviso per associazioni del Terzo Settore</a><a href="https://evil.invalid{path}">Avviso per associazioni del Terzo Settore</a><a href="{u}x">Graduatoria avviso per associazioni</a></main>'
            self.assertEqual(len(m.extract(s, html)), 1)

    def test_unknown_structure(self):
        s = json.loads((R / "dati/fonti-bandi.json").read_text())[0]
        with self.assertRaises(ValueError):
            m.extract(s, "<html>Nessun risultato</html>")

    def test_regional_generic_title(self):
        s = json.loads((R / "dati/fonti-bandi.json").read_text())[0]
        html = '<main><ul><li><a href="/documenti/101">Avviso Pubblico - Determinazione n. G100</a><p>Partenariato con ETS mediante co-progettazione.</p></li><li><a href="/documenti/102">Avviso Pubblico - Determinazione n. G101</a><p>Pubblicazione graduatoria per associazioni.</p></li></ul></main>'
        found = m.extract(s, html)
        self.assertEqual([x["url"] for x in found], ["https://www.regione.lazio.it/documenti/101"])
        self.assertEqual(found[0]["stato"], "da-verificare")

    def test_no_context_bleed(self):
        s = json.loads((R / "dati/fonti-bandi.json").read_text())[2]
        html = '<main><div><a href="/novita/a">Avviso pubblico per la viabilità</a><a href="/novita/b">Avviso per associazioni e volontariato</a></div></main>'
        self.assertEqual(
            [x["url"] for x in m.extract(s, html)], ["https://www.comune.aprilia.lt.it/novita/b"]
        )

    def test_robots_redirect_blocks_acquisition(self):
        s = json.loads((R / "dati/fonti-bandi.json").read_text())[1]
        with patch.object(
            m,
            "fetch",
            side_effect=m.SourceUnavailable(
                "Redirect non autorizzato verso host sso.comune.roma.it"
            ),
        ) as fetch:
            with self.assertRaisesRegex(ValueError, "Verifica robots.txt non riuscita"):
                m.get_source(s)
            self.assertEqual(fetch.call_count, 1)

    def test_robots_disallows_source(self):
        s = json.loads((R / "dati/fonti-bandi.json").read_text())[1]
        with patch.object(m, "fetch", return_value="User-agent: *\nDisallow: /") as fetch:
            with self.assertRaisesRegex(ValueError, "robots.txt non consente lettura"):
                m.get_source(s)
            self.assertEqual(fetch.call_count, 1)

    def test_failed_source_retains_previous(self):
        sources = json.loads((R / "dati/fonti-bandi.json").read_text())
        previous = {
            "fonte": "lazio",
            "titolo": "Avviso precedente",
            "url": "https://www.regione.lazio.it/documenti/1",
            "stato": "da-verificare",
        }
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "dati").mkdir()
            p = root / "dati/bandi.json"
            p.write_text(json.dumps({"segnalazioni": [previous], "archivio": []}))
            (root / "dati/fonti-bandi.json").write_text(json.dumps(sources))
            with (
                patch.object(m, "ROOT", root),
                patch.object(m, "get_source", side_effect=OSError("fonte non disponibile")),
                contextlib.redirect_stdout(io.StringIO()),
                contextlib.redirect_stderr(io.StringIO()),
            ):
                self.assertEqual(m.main(), 2)
            result = json.loads(p.read_text())
            self.assertEqual(result["segnalazioni"], [previous])
            self.assertEqual(len(result["fonti"]), 3)

    def test_partial_source_retains_previous(self):
        sources = json.loads((R / "dati/fonti-bandi.json").read_text())
        # Simula una fonte automatica indisponibile, distinta dalla modalità manuale.
        for src in sources:
            src["automatico"] = True
        previous = {
            "fonte": "roma",
            "titolo": "Avviso precedente",
            "url": "https://www.comune.roma.it/web/it/avviso.page?contentId=1",
            "stato": "da-verificare",
        }
        fresh = {
            "fonte": "lazio",
            "titolo": "Avviso nuovo",
            "url": "https://www.regione.lazio.it/documenti/2",
            "stato": "da-verificare",
        }
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "dati").mkdir()
            p = root / "dati/bandi.json"
            p.write_text(json.dumps({"segnalazioni": [previous], "archivio": []}))
            (root / "dati/fonti-bandi.json").write_text(json.dumps(sources))
            with (
                patch.object(m, "ROOT", root),
                patch.object(
                    m, "get_source", side_effect=["ok", m.SourceUnavailable("robots"), "ok"]
                ),
                patch.object(m, "extract", side_effect=[[fresh], []]),
                contextlib.redirect_stdout(io.StringIO()),
                contextlib.redirect_stderr(io.StringIO()),
            ):
                self.assertEqual(m.main(), 3)
            result = json.loads(p.read_text())
            self.assertEqual(result["segnalazioni"], [fresh, previous])
            self.assertIn("consultazione manuale", result["fonti"][1]["stato"])

    def test_complete_source_acquisition(self):
        sources = json.loads((R / "dati/fonti-bandi.json").read_text())
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "dati").mkdir()
            p = root / "dati/bandi.json"
            p.write_text(json.dumps({"segnalazioni": [], "archivio": []}))
            (root / "dati/fonti-bandi.json").write_text(json.dumps(sources))
            with (
                patch.object(m, "ROOT", root),
                patch.object(m, "get_source", return_value="ok"),
                patch.object(m, "extract", return_value=[]),
                contextlib.redirect_stdout(io.StringIO()),
            ):
                self.assertEqual(m.main(), 0)
            result = json.loads(p.read_text())
            self.assertEqual(len(result["fonti"]), len(sources))

    def test_manual_source_is_never_fetched(self):
        sources = json.loads((R / "dati/fonti-bandi.json").read_text())
        previous = {
            "fonte": "roma",
            "titolo": "Avviso precedente",
            "url": "https://www.comune.roma.it/web/it/avviso.page?contentId=1",
            "stato": "da-verificare",
        }
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "dati").mkdir()
            p = root / "dati/bandi.json"
            p.write_text(json.dumps({"segnalazioni": [previous], "archivio": []}))
            (root / "dati/fonti-bandi.json").write_text(json.dumps(sources))
            with (
                patch.object(m, "ROOT", root),
                patch.object(m, "get_source", return_value="ok") as fetch,
                patch.object(m, "extract", return_value=[]),
                contextlib.redirect_stdout(io.StringIO()),
            ):
                self.assertEqual(m.main(), 0)
            self.assertEqual([c.args[0]["id"] for c in fetch.call_args_list], ["lazio", "aprilia"])
            result = json.loads(p.read_text())
            self.assertEqual(result["segnalazioni"], [previous])
            self.assertEqual(result["fonti"][1]["stato"], "consultazione esclusivamente manuale")

    def test_unexpected_error_is_not_source_warning(self):
        with patch.object(m, "get_source", side_effect=RuntimeError("errore interno")):
            with self.assertRaisesRegex(RuntimeError, "errore interno"):
                m.main()


if __name__ == "__main__":
    unittest.main()
