#!/usr/bin/env python3
"""Candidato HTML privato: genera soltanto dopo il gate documentale, mai pubblica."""
import argparse
import hashlib
import html
import importlib.util
import os
from pathlib import Path
import re
import tempfile

spec = importlib.util.spec_from_file_location("gate", Path(__file__).with_name("verifica-revisione-statuto.py"))
gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)
ROOT = Path(__file__).resolve().parents[1]
NAME = "statuto-candidato.html"

def render(pages, original_hash):
    sections = []
    for n, data in enumerate(pages, 1):
        # HTML normalizza CRLF/CR a LF. Nessuna correzione o invenzione di articoli.
        text = data.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")
        if any(ord(ch) < 32 and ch not in "\n\t" for ch in text):
            raise ValueError(f"Pagina {n}: carattere di controllo non ammesso")
        parts = re.split(r"(\n[ \t]*\n(?:[ \t]*\n)*)", text)
        paragraphs = "".join(
            html.escape(part) if i % 2 or not part.strip() else "<p>" + html.escape(part) + "</p>"
            for i, part in enumerate(parts)
        )
        sections.append(f'<section aria-labelledby="titolo-{n}"><h2 id="titolo-{n}">Pagina originale {n}</h2><div class="testo">{paragraphs}</div></section>')
    index = "".join(f'<li><a href="#titolo-{n}">Pagina {n}</a></li>' for n in range(1, 16))
    manifest = hashlib.sha256("".join(f"{n}:{hashlib.sha256(data).hexdigest()}\n" for n, data in enumerate(pages,1)).encode()).hexdigest()
    return f'''<!doctype html>
<html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>Statuto — candidato HTML privato</title>
<style>body{{margin:0 auto;padding:1rem;max-width:70ch;font:1.125rem/1.65 system-ui,sans-serif;color:#14251c;background:#fff}}h1,h2{{line-height:1.25}}a{{color:#174a30}}a:focus-visible{{outline:3px solid currentColor;outline-offset:3px}}.testo{{white-space:pre-wrap;overflow-wrap:anywhere}}.testo p{{margin:0}}section{{margin-block:2rem}}code{{overflow-wrap:anywhere}}</style></head>
<body><a href="#contenuto">Vai al contenuto</a><main id="contenuto"><h1>Statuto — candidato HTML privato</h1>
<p>Versione generata dai testi con registro di revisione completo. Richiede verifica finale di fedeltà, semantica, accessibilità e autorizzazione alla pubblicazione. Non sostituisce il PDF originale.</p>
<nav aria-label="Indice per pagina"><ol>{index}</ol></nav>
{"".join(sections)}
<footer><p>SHA256 originale: <code>{original_hash}</code></p><p>SHA256 manifest testi: <code>{manifest}</code></p></footer></main></body></html>
'''

def generate(directory, original=gate.ORIGINAL, expected=gate.EXPECTED):
    directory = directory.resolve(strict=True)
    target = directory / NAME
    if target.exists() or target.is_symlink():
        raise ValueError("Il candidato esiste già; non sovrascrivere")
    # Snapshot privato per controllare esattamente i byte poi usati dal renderer.
    with tempfile.TemporaryDirectory(prefix="statuto-verifica-") as tmp:
        snapshot = Path(tmp)
        names = ["revisione.json"] + [f"pagina-{n:02}.txt" for n in range(1, 16)]
        for name in names:
            source = directory / name
            if source.is_symlink() or not source.is_file():
                raise ValueError(f"File mancante o symlink: {name}")
            (snapshot / name).write_bytes(source.read_bytes())
        errors, approved = gate.check(snapshot, original, expected)
        if errors or approved != 15:
            raise ValueError("Registro incompleto: nessun HTML generato")
        pages = [(snapshot / name).read_bytes() for name in names[1:]]
        result = render(pages, expected).encode("utf-8")
        # Non creare il candidato se uno dei file o l'originale è cambiato durante il controllo.
        if gate.digest(original) != expected or any(
            (directory / name).is_symlink() or (directory / name).read_bytes() != (snapshot / name).read_bytes()
            for name in names
        ):
            raise ValueError("File modificato durante la generazione")
        with os.fdopen(os.open(target, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600), "wb") as stream:
            stream.write(result)
    return target

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="Cartella privata con testi revisionati e registro")
    args = parser.parse_args()
    directory = args.directory.resolve()
    if directory.is_relative_to(ROOT) or not directory.is_dir():
        parser.error("Usare una cartella privata esterna al repository")
    try:
        target = generate(directory)
    except (ValueError, OSError) as exc:
        parser.exit(1, f"BLOCCATO: {exc}\n")
    print(f"Candidato privato generato: {target.name}. Verifica umana finale obbligatoria.")

if __name__ == "__main__":
    main()
