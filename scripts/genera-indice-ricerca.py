#!/usr/bin/env python3
"""Genera un indice locale delle sole pagine esplicitamente autorizzate."""
import argparse
import json
import re
from pathlib import Path
from xml.dom import Node
import html5lib

ROOT = Path(__file__).resolve().parents[1]
EXCLUDED = {"redazione.html", "modulistica.html", "cerca.html"}
CATEGORIES = {
    "bandi.html": "bandi",
    "intervista.html": "notizie",
    "sala-stampa.html": "notizie",
    "archivio.html": "documenti",
    "trasparenza.html": "documenti",
    "libri.html": "documenti",
    "sedi.html": "sedi",
    "nel-mondo.html": "sedi",
    "attivita.html": "progetti",
    "aprilia-si-racconta.html": "progetti",
    "progettazione-europea.html": "progetti",
}


def text_content(node):
    # DOM textContent: testo e CDATA, non commenti o istruzioni.
    return "".join(
        child.data if child.nodeType in (Node.TEXT_NODE, Node.CDATA_SECTION_NODE)
        else text_content(child) if child.nodeType == Node.ELEMENT_NODE else ""
        for child in node.childNodes
    )


def build(root):
    root = root.resolve()
    paths = json.loads((root / "dati/indice-pagine.json").read_text(encoding="utf-8"))
    if not isinstance(paths, list) or not paths:
        raise ValueError("Elenco pagine non valido")
    seen = set()
    rows = []
    for name in paths:
        if (
            not isinstance(name, str)
            or not re.fullmatch(r"[a-z0-9][a-z0-9-]*\.html", name)
            or name in EXCLUDED
            or name in seen
        ):
            raise ValueError("Pagina non ammessa o duplicata")
        seen.add(name)
        path = root / name
        if path.is_symlink() or not path.is_file() or path.resolve().parent != root:
            raise ValueError("Pagina locale non disponibile: " + name)
        # HTML5, scripting disabilitato come DOMParser(text/html).
        doc = html5lib.parse(path.read_text(encoding="utf-8"), treebuilder="dom",
                             namespaceHTMLElements=False, scripting=False)
        mains = doc.getElementsByTagName("main")
        if len(mains) != 1:
            raise ValueError("Elemento main non univoco: " + name)
        headings = doc.getElementsByTagName("h1")
        heading = headings[0] if headings else None
        description = next((m for m in doc.getElementsByTagName("meta")
                            if m.getAttribute("name") == "description"), None)
        # Conserva i nodi di testo e gli spazi secondo il parser HTML5.
        rows.append(
            {
                "titolo": (text_content(heading) if heading else "") or name,
                "descrizione": description.getAttribute("content") if description else "",
                "testo": text_content(mains[0]),
                "tipo": CATEGORIES.get(name, "altro"),
                "percorso": name,
            }
        )
    return rows


def serialize(rows):
    return json.dumps(rows, ensure_ascii=False, separators=(",", ":")) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--misura", action="store_true", help="Non scrive file")
    mode.add_argument("--genera", action="store_true")
    mode.add_argument("--verifica", action="store_true")
    args = parser.parse_args()
    rows = build(ROOT)
    output = serialize(rows).encode("utf-8")
    target = ROOT / "dati/indice-ricerca.json"
    if args.verifica:
        if not target.is_file() or target.read_bytes() != output:
            raise SystemExit("Indice di ricerca mancante o da rigenerare")
    elif args.genera:
        tmp = target.with_suffix(".tmp")
        tmp.write_bytes(output)
        tmp.replace(target)
    print(f"Indice ricerca: {len(rows)} pagine; {len(output)} byte UTF-8")


if __name__ == "__main__":
    main()
