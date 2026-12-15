#!/usr/bin/env python3
"""Transazione recuperabile per i due JSON delle sedi; uso locale a scrittore unico."""
import json
import os
import tempfile
from pathlib import Path

NAMES = ("sedi.json", "coordinate-sedi.json")
JOURNAL = ".sedi-transazione.json"


def validate(data, coords):
    if not isinstance(data, list) or not isinstance(coords, dict):
        raise ValueError("Formato sedi non valido")
    ids = [row["id"] for row in data]
    if len(ids) != len(set(ids)) or not set(coords).issubset(ids):
        raise ValueError("ID sedi duplicati o coordinate orfane")


def atomic_write(path, content):
    fd, name = tempfile.mkstemp(prefix=".sedi-", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(content)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(name, path)
    finally:
        if os.path.exists(name):
            os.unlink(name)


def encode(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def check(root):
    if (root / JOURNAL).exists():
        raise ValueError("Transazione sedi incompleta: eseguire aggiungi-sede.py --ripristina")
    validate(*(json.loads((root / name).read_bytes()) for name in NAMES))


def recover(root):
    journal = root / JOURNAL
    if not journal.exists():
        check(root)
        return
    original = json.loads(journal.read_bytes())
    if not isinstance(original, dict) or set(original) != set(NAMES):
        raise ValueError("Registro transazione non valido")
    old = [original[name].encode("utf-8") for name in NAMES]
    validate(*(json.loads(value) for value in old))
    for name, value in zip(NAMES, old):
        atomic_write(root / name, value)
    journal.unlink()
    check(root)


def commit(root, data, coords):
    check(root)
    validate(data, coords)
    original = {name: (root / name).read_bytes().decode("utf-8") for name in NAMES}
    journal = root / JOURNAL
    atomic_write(journal, encode(original))
    try:
        for name, value in zip(NAMES, (data, coords)):
            atomic_write(root / name, encode(value))
    except BaseException:
        recover(root)
        raise
    journal.unlink()
    check(root)
