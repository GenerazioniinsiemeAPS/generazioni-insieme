#!/usr/bin/env python3
"""Genera una BOZZA OCR locale, non approvata; non modificare l'originale."""
import argparse
import hashlib
import html
import json
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
PDF = ROOT / "documenti/statuto-generazioni-insieme-aps-2025.pdf"
EXPECTED = "77270327212dbf3593af54a90a81e4033d180af90666a67b2f2c2894a20ad2ec"

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destinazione", type=Path, help="Nuova directory privata, esterna al repository")
    args = parser.parse_args()
    out = args.destinazione.resolve()
    if out.is_relative_to(ROOT) or out.exists():
        parser.error("Usare una nuova directory esterna al repository")
    if hashlib.sha256(PDF.read_bytes()).hexdigest() != EXPECTED:
        raise SystemExit("Impronta originale non valida")
    langs = subprocess.check_output(["tesseract", "--list-langs"], text=True).splitlines()
    if "ita" not in langs:
        raise SystemExit("Installare i dati lingua italiana di Tesseract")
    out.mkdir(mode=0o700, parents=False)
    sections = []
    review = []
    with tempfile.TemporaryDirectory() as tmp:
        prefix = Path(tmp) / "pagina"
        subprocess.run(["pdftoppm", "-r", "300", "-gray", "-png", str(PDF), str(prefix)], check=True)
        images = sorted(Path(tmp).glob("pagina-*.png"), key=lambda p: int(p.stem.split("-")[-1]))
        if len(images) != 15:
            raise SystemExit("Numero pagine inatteso")
        for n, image in enumerate(images, 1):
            text = subprocess.check_output(["tesseract", str(image), "stdout", "-l", "ita", "--psm", "3"], text=True).strip()
            (out / f"pagina-{n:02}.txt").write_text(text + "\n", encoding="utf-8")
            paragraphs = "".join("<p>" + html.escape(p).replace("\n", " ") + "</p>" for p in text.split("\n\n") if p.strip())
            if not paragraphs:
                paragraphs = "<p>[Pagina senza testo riconosciuto: trascrizione manuale necessaria]</p>"
            sections.append(f'<section aria-labelledby="p{n}"><h2 id="p{n}">Pagina originale {n}</h2>{paragraphs}</section>')
            review.append({"pagina": n, "caratteri": len(text), "revisore_1": None, "revisore_2": None, "incertezze": [], "approvata": False})
    (out / "bozza.html").write_text('<!doctype html><html lang="it"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Bozza OCR statuto — non approvata</title><style>body{font:1.125rem/1.6 system-ui,sans-serif;max-width:70ch;margin:auto;padding:1rem;overflow-wrap:anywhere}a:focus-visible{outline:3px solid currentColor}</style><main><h1>Bozza OCR dello statuto — non approvata</h1><p>Testo automatico non verificato, non sostituisce l’originale. Vietata la pubblicazione prima della revisione e approvazione.</p>' + "".join(sections) + '</main></html>\n', encoding="utf-8")
    (out / "revisione.json").write_text(json.dumps({"sha256_originale": EXPECTED, "stato": "bozza non approvata", "pagine": review}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if hashlib.sha256(PDF.read_bytes()).hexdigest() != EXPECTED:
        raise SystemExit("Originale modificato durante la procedura")
    print("Bozza locale generata; revisione umana obbligatoria.")

if __name__ == "__main__":
    main()
