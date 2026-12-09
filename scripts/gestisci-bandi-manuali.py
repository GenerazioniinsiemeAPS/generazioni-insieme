#!/usr/bin/env python3
"""Registra riferimenti pubblici a bandi letti da un redattore. Mai candidature."""
import argparse
import datetime
import json
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit

ROOT = Path(__file__).resolve().parents[1]


def read(root, name):
    return json.loads((root / "dati" / name).read_text(encoding="utf-8"))


def validate(row, sources):
    required = {"fonte", "titolo", "url", "stato", "data_consultazione"}
    if set(row) != required:
        raise ValueError("Campi manuali non validi")
    src = sources.get(row["fonte"])
    if not src or row["stato"] != "da-verificare":
        raise ValueError("Fonte o stato non ammesso")
    title = row["titolo"]
    if not isinstance(title, str) or not 20 <= len(title.strip()) <= 400:
        raise ValueError("Titolo non valido")
    u = urlsplit(row["url"])
    if (
        u.scheme != "https"
        or u.hostname not in src["hosts"]
        or u.username
        or u.password
        or u.port not in (None, 443)
        or u.fragment
        or not any(u.path.startswith(p) for p in src["paths"])
    ):
        raise ValueError("URL non istituzionale o percorso non ammesso")
    if datetime.date.fromisoformat(row["data_consultazione"]) > datetime.date.today():
        raise ValueError("Data di consultazione futura")
    return row


def load(root=ROOT):
    sources = {x["id"]: x for x in read(root, "fonti-bandi.json")}
    rows = read(root, "bandi-manuali.json")
    seen = set()
    for row in rows:
        validate(row, sources)
        if row["url"] in seen:
            raise ValueError("URL duplicato")
        seen.add(row["url"])
    return rows, sources


def add(root, fonte, titolo, url, confirm):
    if not confirm:
        raise ValueError("Confermare la consultazione del documento pubblico")
    rows, sources = load(root)
    u = urlsplit(url)
    normalized = urlunsplit((u.scheme, u.netloc, u.path, u.query, ""))
    row = validate(
        {
            "fonte": fonte,
            "titolo": titolo.strip(),
            "url": normalized,
            "stato": "da-verificare",
            "data_consultazione": datetime.date.today().isoformat(),
        },
        sources,
    )
    if any(x["url"] == row["url"] for x in rows):
        raise ValueError("URL duplicato")
    rows.append(row)
    path = root / "dati" / "bandi-manuali.json"
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verifica", action="store_true")
    parser.add_argument("--fonte")
    parser.add_argument("--titolo")
    parser.add_argument("--url")
    parser.add_argument("--conferma-consultazione", action="store_true")
    args = parser.parse_args()
    try:
        if args.verifica:
            rows, _ = load()
            print(f"Segnalazioni manuali: {len(rows)}; verifica superata")
        else:
            if not all((args.fonte, args.titolo, args.url)):
                parser.error("Indicare fonte, titolo e URL")
            add(ROOT, args.fonte, args.titolo, args.url, args.conferma_consultazione)
            print("Segnalazione in bozza. Eseguire il generatore e sottoporre a revisione.")
    except (ValueError, KeyError, TypeError) as e:
        parser.error(str(e))


if __name__ == "__main__":
    main()
