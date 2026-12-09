"""Prove mirate della serializzazione prima della migrazione delle pagine."""

import os
import unittest
from unittest.mock import patch

from bs4 import BeautifulSoup

from formato_html import format_html, serialize_html


class TestFormatoHTML(unittest.TestCase):
    def test_struttura_e_idempotenza(self):
        source = "<!DOCTYPE html><html><head><title>Test</title></head><body><main><section><h2>Titolo</h2><p>Testo</p></section></main></body></html>"
        soup = BeautifulSoup(source, "html.parser")
        result = format_html(soup)
        self.assertIn("\n      <section>", result)
        self.assertEqual(result, format_html(BeautifulSoup(result, "html.parser")))

    def test_testo_misto_e_contenuti_preservati(self):
        source = "<html><body><main><p>Prima <strong>parola</strong>, dopo.</p><pre>  a\n b</pre><script>const s = 'a  b';</script><div><a href='x'>A</a><a href='y'>B</a></div></main></body></html>"
        soup = BeautifulSoup(source, "html.parser")
        result = BeautifulSoup(format_html(soup), "html.parser")
        for selector in ("p", "pre", "script", "div"):
            self.assertEqual(str(soup.select_one(selector)), str(result.select_one(selector)))

    def test_formato_predefinito(self):
        soup = BeautifulSoup("<html><body><main><p>Test</p></main></body></html>", "html.parser")
        with patch.dict(os.environ):
            os.environ.pop("GI_HTML_FORMAT", None)
            self.assertEqual(format_html(soup), serialize_html(soup))

    def test_modalita_compatibile(self):
        soup = BeautifulSoup("<html><body><main><p>Test</p></main></body></html>", "html.parser")
        with patch.dict(os.environ, {"GI_HTML_FORMAT": "0"}):
            self.assertEqual(str(soup), serialize_html(soup))
        with patch.dict(os.environ, {"GI_HTML_FORMAT": "1"}):
            self.assertEqual(format_html(soup), serialize_html(soup))


if __name__ == "__main__":
    unittest.main()
