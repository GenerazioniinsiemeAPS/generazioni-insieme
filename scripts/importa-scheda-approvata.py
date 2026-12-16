#!/usr/bin/env python3
"""Importa esclusivamente schede già approvate e file già preparati per il pubblico.
Non accede a repository privati, non carica file online, non esegue commit.
"""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SAFE = re.compile(r"(?:[a-zA-Z0-9-]+/)*[a-zA-Z0-9][a-zA-Z0-9._-]*")


def prepare(root, draft, ident, target, approve):
    if (
        not approve
        or draft.get("stato") != "bozza-da-revisionare"
        or draft.get("autorizzazioni_dichiarate") is not True
    ):
        raise ValueError("Revisione e approvazione esplicite obbligatorie")
    if not re.fullmatch(r"[a-z0-9-]+", ident):
        raise ValueError("ID non valido")
    kind = draft.get("tipo")
    if kind not in ("foto", "documenti", "notizie"):
        raise ValueError("Tipo non valido")
    if not isinstance(target, str) or not SAFE.fullmatch(target):
        raise ValueError("Percorso non valido")
    path = (root / target).resolve()
    if not path.is_relative_to(root.resolve()) or not path.is_file():
        raise ValueError("File pubblico preparato non trovato")
    # Per evitare file eseguibili o HTML attivo nell'importazione automatica,
    # sono ammessi solo immagini raster, PDF e testo semplice.
    allowed = {
        "foto": {".jpg", ".jpeg", ".png", ".webp"},
        "documenti": {".pdf", ".txt"},
        "notizie": {".txt"},
    }
    if path.suffix.lower() not in allowed[kind]:
        raise ValueError("Formato non ammesso")
    if not target.startswith(
        {"foto": "assets/archivio/", "documenti": "documenti/archivio/", "notizie": "notizie/"}[
            kind
        ]
    ):
        raise ValueError("Usare la cartella pubblica dedicata")
    if path.stat().st_size <= 0 or path.stat().st_size > 20 * 1024 * 1024:
        raise ValueError("Dimensione file non ammessa (massimo 20 MiB)")
    with path.open("rb") as f:
        header = f.read(12)
    suffix = path.suffix.lower()
    signatures = {
        ".jpg": header.startswith(b"\xff\xd8\xff"),
        ".jpeg": header.startswith(b"\xff\xd8\xff"),
        ".png": header.startswith(b"\x89PNG\r\n\x1a\n"),
        ".webp": header.startswith(b"RIFF") and header[8:12] == b"WEBP",
        ".pdf": header.startswith(b"%PDF-"),
    }
    if suffix in signatures and not signatures[suffix]:
        raise ValueError("Firma del formato non coerente")
    if suffix == ".txt":
        path.read_text(encoding="utf-8")
    row = {"id": ident, "tipo": kind, "percorso": target}
    for key, limit in (
        ("titolo", 160),
        ("descrizione", 12000),
        ("categoria", 100),
        ("territorio", 100),
    ):
        value = draft.get(key, "")
        if not isinstance(value, str) or len(value) > limit:
            raise ValueError("Campo non valido: " + key)
        row[key] = value.strip()
    if not row["titolo"] or (kind == "foto" and not row["descrizione"]):
        raise ValueError("Titolo e didascalia fotografica obbligatori")
    year = draft.get("anno")
    if year is not None and (type(year) is not int or not 1900 <= year <= 2100):
        raise ValueError("Anno non valido")
    if year is not None:
        row["anno"] = year
    if kind == "foto":
        row["autorizzazione_pubblicazione"] = True
    catalog = json.loads((root / "dati/catalogo-pubblico.json").read_text(encoding="utf-8"))
    if any(x["id"] == ident or x["percorso"] == target for x in catalog):
        raise ValueError("ID o percorso già presente")
    return catalog, row


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--scheda", type=Path, required=True)
    p.add_argument("--id", required=True)
    p.add_argument("--percorso", required=True)
    p.add_argument("--approvato-per-pubblicazione", action="store_true")
    p.add_argument(
        "--applica",
        action="store_true",
        help="Aggiorna il catalogo locale; senza flag mostra soltanto la scheda",
    )
    a = p.parse_args()
    try:
        draft = json.loads(a.scheda.read_text(encoding="utf-8"))
        catalog, row = prepare(ROOT, draft, a.id, a.percorso, a.approvato_per_pubblicazione)
        print(json.dumps(row, ensure_ascii=False, indent=2))
        if a.applica:
            path = ROOT / "dati/catalogo-pubblico.json"
            tmp = path.with_suffix(".tmp")
            tmp.write_text(
                json.dumps([*catalog, row], ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
            )
            tmp.replace(path)
            print("Catalogo locale aggiornato. Nessun caricamento o pubblicazione.")
    except (ValueError, OSError, TypeError) as exc:
        p.error(str(exc))


if __name__ == "__main__":
    main()
