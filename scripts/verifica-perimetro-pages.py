#!/usr/bin/env python3
"""Verify the actual GitHub Pages build against a reviewed static inventory."""
from pathlib import Path
import hashlib
import sys

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = frozenset("""
CNAME
aprilia-si-racconta.html
archivio.html
assets/concept-grafico.png
assets/copertina-pensare-aprilia.jpg
assets/copertina-societa-longevita.jpg
assets/fiorella-terrinoni.jpg
assets/format.css
assets/format.js
assets/giancarlo-tesone.jpg
assets/incontro-generazioni.png
assets/incontro-generazioni.webp
assets/logo-istituzionale.jpg
assets/logo-web.webp
assets/logo.png
assets/massimo-di-franco.jpg
assets/maurizio-pecatelli.jpg
assets/maurizio-todaro.jpg
assets/mondo.svg
assets/paolo-terrinoni.jpg
assets/paolo-terrinoni.png
assets/pietro-fazio.jpg
assets/portale.js
assets/site.js
assets/style.css
associazione.html
attivita.html
bandi.html
cerca.html
collaborazioni.html
consiglio-direttivo.html
contatti.html
dati/bandi-manuali.json
dati/bandi.json
dati/catalogo-pubblico.json
dati/coordinate-sedi.json
dati/indice-pagine.json
dati/indice-ricerca.json
dati/sedi.json
diventa-socio.html
documenti/statuto-generazioni-insieme-aps-2025.pdf
index.html
intervista.html
libri.html
link-utili.html
missione-valori.html
modulistica.html
nel-mondo.html
partecipa.html
privacy.html
progettazione-europea.html
redazione.html
robots.txt
sala-stampa.html
scrivici.html
sedi.html
sitemap.xml
trasparenza.html
volontariato.html
""".split())

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def verify(output):
    if not output.is_dir() or output == ROOT:
        raise SystemExit("Directory di build non valida")
    entries = list(output.rglob("*"))
    links = sorted(p.relative_to(output).as_posix() for p in entries if p.is_symlink())
    if links:
        raise SystemExit("Link simbolici nel build: " + ", ".join(links))
    actual = {p.relative_to(output).as_posix() for p in entries if p.is_file()}
    missing = sorted(EXPECTED - actual)
    unexpected = sorted(actual - EXPECTED)
    changed = sorted(name for name in EXPECTED & actual
                     if not (ROOT / name).is_file()
                     or digest(ROOT / name) != digest(output / name))
    for label, paths in (("Mancanti", missing), ("Non autorizzati", unexpected),
                         ("Contenuto differente", changed)):
        print(f"{label}: {len(paths)}")
        for path in paths:
            print("  " + path)
    if missing or unexpected or changed:
        raise SystemExit(1)
    print(f"Perimetro Pages: {len(actual)} file, tutti corrispondenti alle sorgenti; nessun deployment")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Uso: verifica-perimetro-pages.py DIRECTORY_BUILD")
    verify(Path(sys.argv[1]).resolve())
