"""Serializzazione HTML condivisa; migrazione della formattazione in due fasi."""

import os

from bs4 import BeautifulSoup, NavigableString, Tag


# Non separare i contenuti misti (testo e tag inline): gli spazi sono significativi.
STRUCTURAL = frozenset(
    {
        "html",
        "head",
        "body",
        "main",
        "header",
        "footer",
        "section",
        "article",
        "div",
        "nav",
        "ul",
        "ol",
        "dl",
    }
)
BLOCK = STRUCTURAL | frozenset(
    {
        "meta",
        "title",
        "link",
        "h1",
        "h2",
        "h3",
        "h4",
        "h5",
        "h6",
        "p",
        "li",
        "dt",
        "dd",
        "form",
        "figure",
        "hr",
        "script",
        "style",
    }
)
PRESERVE = frozenset({"pre", "textarea", "script", "style", "code", "svg", "math", "template"})


def format_html(soup):
    """Formatta solo contenitori strutturali; lascia intatti testo e contenuti inline."""
    # Lavora su una copia per non modificare l'albero del chiamante.
    document = BeautifulSoup(str(soup), "html.parser")

    def visit(node, depth):
        if node.name in PRESERVE:
            return
        children = list(node.children)
        tags = [child for child in children if isinstance(child, Tag)]
        # Modifica gli spazi soltanto fra figli strutturali compatibili.
        safe = (
            node.name in STRUCTURAL
            and bool(tags)
            and all(child.name in BLOCK for child in tags)
            and all(
                isinstance(child, Tag)
                or (type(child) is NavigableString and not str(child).strip())
                for child in children
            )
        )
        for child in tags:
            visit(child, depth + 1)
        # Ricostruisce la sola indentazione; i tag rimangono nello stesso ordine.
        if safe:
            for child in children:
                if type(child) is NavigableString:
                    child.extract()
            for child in tags:
                child.insert_before(NavigableString("\n" + "  " * (depth + 1)))
            node.append(NavigableString("\n" + "  " * depth))

    for root in document.find_all("html", recursive=False):
        visit(root, 0)
    return str(document)


def serialize_html(soup):
    """Formato strutturale predefinito; 0 solo per diagnosi."""
    if os.environ.get("GI_HTML_FORMAT", "1") != "0":
        return format_html(soup)
    return str(soup)
