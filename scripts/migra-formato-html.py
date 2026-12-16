"""Migrazione esplicita delle pagine HTML, con controlli prima della scrittura."""

import argparse
from pathlib import Path

from bs4 import BeautifulSoup, NavigableString, Tag
from formato_html import BLOCK, PRESERVE, STRUCTURAL, format_html


def fingerprint(node):
    """Confronta l'albero, ignorando solo spazi nei contenitori formattabili."""
    if not isinstance(node, Tag):
        return (type(node).__name__, str(node))
    children = list(node.children)
    tags = [child for child in children if isinstance(child, Tag)]
    safe = (
        node.name in STRUCTURAL
        and bool(tags)
        and all(child.name in BLOCK for child in tags)
        and all(
            isinstance(child, Tag) or (type(child) is NavigableString and not str(child).strip())
            for child in children
        )
    )
    if node.name in PRESERVE:
        return (node.name, str(node))
    return (
        node.name,
        node.attrs,
        tuple(
            fingerprint(child)
            for child in children
            if not (safe and type(child) is NavigableString and not str(child).strip())
        ),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--applica", action="store_true")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    pending = []
    for path in sorted(root.glob("*.html")):
        source = path.read_text(encoding="utf-8")
        original = BeautifulSoup(source, "html.parser")
        result = format_html(original)
        converted = BeautifulSoup(result, "html.parser")
        if fingerprint(original) != fingerprint(converted):
            raise SystemExit(f"Integrita non verificata: {path.name}")
        if format_html(converted) != result:
            raise SystemExit(f"Formato non ripetibile: {path.name}")
        if result != source:
            pending.append((path, result))
        print(f"{path.name}: {len(source.splitlines())} -> {len(result.splitlines())}")
    if args.applica:
        for path, result in pending:
            path.write_text(result, encoding="utf-8")
    print(f"Pagine da modificare: {len(pending)}; applica={args.applica}")


if __name__ == "__main__":
    main()
