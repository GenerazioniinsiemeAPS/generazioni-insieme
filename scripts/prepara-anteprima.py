#!/usr/bin/env python3
"""Crea un pacchetto di anteprima locale; non effettua deployment."""
import hashlib
import json
import subprocess
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / ".anteprima-integrale"
config = json.loads((ROOT / "dati/sito.json").read_text())
assert config["indicizzabile"] is False, "Pacchetto consentito solo per l'anteprima"
assert "Disallow: /" in (ROOT / "robots.txt").read_text()
files = sorted(ROOT.glob("*.html")) + [ROOT / "robots.txt"]
for directory, extensions in {
    "assets": {".css", ".js", ".png", ".jpg", ".jpeg", ".webp", ".svg"},
    "documenti": {".pdf", ".txt"},
    "notizie": {".txt"},
}.items():
    files.extend(
        p for p in (ROOT / directory).rglob("*") if p.is_file() and p.suffix.lower() in extensions
    )
for name in (
    "bandi.json",
    "bandi-manuali.json",
    "catalogo-pubblico.json",
    "coordinate-sedi.json",
    "indice-pagine.json",
    "sedi.json",
    "sito.json",
):
    files.append(ROOT / "dati" / name)
assert len(list(ROOT.glob("*.html"))) > 0
assert all(p.is_file() and not p.is_symlink() and p.resolve().is_relative_to(ROOT) for p in files)
catalog = json.loads((ROOT / "dati/catalogo-pubblico.json").read_text())
names = {p.relative_to(ROOT).as_posix() for p in files}
assert all(x["percorso"] in names for x in catalog), "Catalogo incompleto"
assert len(names) == len(files)
assert not any(
    "proposte" in Path(n).name.lower()
    or n.startswith(".rassegna/")
    or n in ("dati/fonti-rassegna.json", "dati/rassegna-approvata.json")
    for n in names
), "Materiali editoriali esclusi dal pacchetto pubblico"
assert not any(
    n.startswith("format/") or Path(n).suffix.lower() in (".rtf", ".docx", ".odt") for n in names
), "Modulistica riservata esclusa"
commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
manifest = {
    "commit": commit,
    "tipo": "anteprima-locale-non-pubblicata",
    "files": {
        p.relative_to(ROOT).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in files
    },
}
guide = """GENERAZIONI INSIEME APS — ANTEPRIMA INTEGRALE
NON APPROVATA PER LA PUBBLICAZIONE

Estrai tutti i file dello ZIP in una cartella. Per navigare anche nelle
sezioni che caricano dati JSON, occorre un server HTTP locale.
Se Python 3 e gia installato, apri un terminale nella cartella estratta:
  Windows: py -3 -m http.server 8765 --bind 127.0.0.1 --directory sito
  macOS/Linux: python3 -m http.server 8765 --bind 127.0.0.1 --directory sito
Poi apri http://127.0.0.1:8765/ nel browser. Per terminare: Ctrl+C.
Non modificare l'indirizzo di bind e non esporre la cartella in rete.
Aprire direttamente index.html funziona per molte pagine, ma non per
le funzioni che richiedono fetch JSON. Nessun programma viene installato.

I link esterni e il programma di posta richiedono una scelta esplicita.
La redazione privata richiede account GitHub autorizzato; non e inclusa
nel pacchetto. Non usare dati reali finche privacy e permessi non sono
validati. Il PDF dello statuto e le fotografie restano da approvare.
Nessun deployment, merge o attivazione automatica delle fonti.
Il file manifest.json registra il commit e gli hash delle risorse.
"""
OUT.mkdir(exist_ok=True)
target = OUT / "Generazioni_Insieme_Anteprima.zip"
with ZipFile(target, "w", compression=ZIP_DEFLATED, compresslevel=6) as z:
    for p in files:
        z.write(p, "sito/" + p.relative_to(ROOT).as_posix())
    z.writestr("LEGGIMI.txt", guide)
    z.writestr("manifest.json", json.dumps(manifest, ensure_ascii=False, indent=2))
with ZipFile(target) as z:
    assert z.testzip() is None
    assert set(z.namelist()) == {"sito/" + n for n in names} | {"LEGGIMI.txt", "manifest.json"}
    for n, h in manifest["files"].items():
        assert hashlib.sha256(z.read("sito/" + n)).hexdigest() == h, n
print(
    f"Anteprima integrale: {len(files)} risorse, {target.stat().st_size} byte; integrita verificata; nessun deployment"
)
