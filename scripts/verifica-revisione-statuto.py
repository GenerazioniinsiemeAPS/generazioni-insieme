#!/usr/bin/env python3
"""Gate locale di completezza del registro statutario; non certifica la fedeltà."""
import argparse
import hashlib
import json
from datetime import date
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
ORIGINAL = ROOT / "documenti/statuto-generazioni-insieme-aps-2025.pdf"
EXPECTED = "77270327212dbf3593af54a90a81e4033d180af90666a67b2f2c2894a20ad2ec"

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def nonempty(value):
    return isinstance(value, str) and bool(value.strip())

def valid_date(value):
    try:
        return isinstance(value, str) and date.fromisoformat(value).isoformat() == value and date.fromisoformat(value) <= date.today()
    except ValueError:
        return False

def review_ok(value, expected_hash):
    return (isinstance(value, dict) and nonempty(value.get("id"))
            and valid_date(value.get("data")) and value.get("esito") == "verificata"
            and value.get("sha256_testo") == expected_hash)

def check(directory, original=ORIGINAL, expected=EXPECTED):
    errors = []
    if not original.is_file() or digest(original) != expected:
        errors.append("Impronta del PDF originale non coincidente")
    register = directory / "revisione.json"
    if register.is_symlink() or not register.is_file():
        return errors + ["Registro assente o collegamento simbolico"], 0
    try:
        data = json.loads(register.read_text(encoding="utf-8"))
    except (ValueError, OSError):
        return errors + ["Registro non leggibile"], 0
    if not isinstance(data, dict):
        return errors + ["Registro non valido"], 0
    if data.get("sha256_originale") != expected:
        errors.append("Registro non associato al PDF originale")
    pages = data.get("pagine")
    if not isinstance(pages, list) or len(pages) != 15 or any(
        not isinstance(p, dict) or type(p.get("pagina")) is not int for p in pages
    ) or sorted(p["pagina"] for p in pages) != list(range(1, 16)):
        return errors + ["Matrice obbligatoria: esattamente le pagine 1–15, senza duplicati"], 0
    approved = 0
    page_hashes = []
    for row in sorted(pages, key=lambda p: p["pagina"]):
        n = row["pagina"]
        path = directory / f"pagina-{n:02}.txt"
        if path.is_symlink() or not path.is_file():
            errors.append(f"Pagina {n}: testo mancante o collegamento simbolico")
            continue
        try:
            if not path.read_text(encoding="utf-8").strip():
                errors.append(f"Pagina {n}: testo vuoto")
                continue
            sha = digest(path)
        except (ValueError, OSError):
            errors.append(f"Pagina {n}: testo non leggibile")
            continue
        page_hashes.append(f"{n}:{sha}\n")
        first, second = row.get("revisore_1"), row.get("revisore_2")
        if not (review_ok(first, sha) and review_ok(second, sha)
                and first["id"].strip().casefold() != second["id"].strip().casefold()
                and row.get("incertezze") == [] and row.get("approvata") is True):
            errors.append(f"Pagina {n}: doppia revisione, impronte o risoluzione dubbi incomplete")
        else:
            approved += 1
    manifest = hashlib.sha256("".join(page_hashes).encode("utf-8")).hexdigest()
    approval = data.get("approvazione_associativa")
    if not (isinstance(approval, dict) and approval.get("esito") == "approvata"
            and nonempty(approval.get("riferimento")) and valid_date(approval.get("data"))
            and approval.get("sha256_manifest_testi") == manifest and approved == 15):
        errors.append("Approvazione associativa non documentata per l'esatta versione dei 15 testi")
    return errors, approved

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="Directory privata contenente revisione.json e i testi corretti")
    args = parser.parse_args()
    directory = args.directory.resolve()
    if directory.is_relative_to(ROOT) or not directory.is_dir():
        parser.error("Usare una directory privata esterna al repository")
    try:
        errors, approved = check(directory)
    except OSError:
        errors, approved = ["Errore di accesso ai file"], 0
    print(f"Registro: {approved}/15 pagine con doppia revisione documentata.")
    for error in errors:
        print(error)
    print("BLOCCATO" if errors else "Registro completo; eseguire validazione umana e test HTML prima del rilascio.")
    return 1 if errors else 0

if __name__ == "__main__":
    sys.exit(main())
