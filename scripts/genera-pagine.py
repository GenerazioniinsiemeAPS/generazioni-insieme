#!/usr/bin/env python3
"""Genera HTML statico da JSON. Nessuna richiesta a terzi da parte dei visitatori."""
import json, html, re
from pathlib import Path
from urllib.parse import urlsplit, quote
from bs4 import BeautifulSoup
from formato_html import serialize_html

ROOT = Path(__file__).resolve().parents[1]


def read(n):
    return json.loads((ROOT / "dati" / n).read_text())


# Esegue l'escape dei dati prima di inserirli nel markup.
def e(v):
    return html.escape(str(v), quote=True)


# Ammette solo URL HTTPS con host autorizzato e senza credenziali.
def official(url, hosts):
    u = urlsplit(url)
    if u.scheme != "https" or u.hostname not in hosts or u.username or u.password:
        raise ValueError("URL non istituzionale: " + url)
    return e(url)


# Sostituisce la sola area generata, conservando il resto della pagina.
def render(name, body):
    p = ROOT / name
    s = BeautifulSoup(p.read_text(), "html.parser")
    m = s.select_one("#contenuti-generati")
    m.clear()
    m.append(BeautifulSoup(body, "html.parser"))
    p.write_text(serialize_html(s))


def hero(k, t, d):
    return f'<div class="page-hero sage"><div class="wrap"><p class="eyebrow">{e(k)}</p><h1>{e(t)}</h1><p class="lead">{e(d)}</p></div></div>'


def main():
    sources = {x["id"]: x for x in read("fonti-bandi.json")}
    data = read("bandi.json")
    sites = read("sedi.json")
    ids = set()
    cards = []
    for x in sites:
        if not re.fullmatch(r"[a-z0-9-]+", x["id"]) or x["id"] in ids:
            raise ValueError("ID sede non valido o duplicato")
        ids.add(x["id"])
        for k in ("citta", "paese", "indirizzo", "tipo"):
            if not isinstance(x.get(k), str) or not x[k].strip() or len(x[k]) > 250:
                raise ValueError("Campo sede non valido: " + k)
        contact = ""
        if x.get("email"):
            if not re.fullmatch(r"[A-Za-z0-9._+%-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", x["email"]):
                raise ValueError("Email non valida")
            contact += f'<p><a href="mailto:{e(x["email"])}">{e(x["email"])}</a></p>'
        if x.get("telefono"):
            if not re.fullmatch(r"\+?[0-9]{6,16}", x["telefono"]):
                raise ValueError("Telefono non valido")
            contact += f'<p><a href="tel:{e(x["telefono"])}">{e(x["telefono"])}</a></p>'
        cards.append(
            f'<article class="card" id="sede-{e(x["id"])}"><p class="eyebrow">{e(x["paese"])}</p><h3>{e(x["citta"])}</h3><p><strong>{e(x["tipo"])}</strong><br>{e(x["indirizzo"])}</p>{contact}<p>{e(x.get("nota",""))}</p><a class="btn secondary" href="https://www.google.com/maps/search/?api=1&amp;query={quote(x["indirizzo"]+" "+x["paese"],safe="")}">Apri mappa esterna: {e(x["citta"])} — {e(x["paese"])}</a></article>'
        )
    render(
        "sedi.html",
        hero(
            "Una rete di comunità",
            "Le nostre sedi",
            "Radici locali, una prospettiva italiana ed europea.",
        )
        + '<section><div class="wrap"><h2>Sedi e recapiti</h2><p>Qui sono riportate soltanto le sedi comunicate dall’associazione. Aprilia è un territorio di progetto: non è indicata come sede aperta senza conferma.</p><div class="opportunity-grid">'
        + "".join(cards)
        + '</div><p class="buttons"><a class="btn" href="scrivici.html">Proponi una collaborazione territoriale</a></p></div></section>',
    )
    portals = "".join(
        f'<article class="card"><p class="eyebrow">Fonte istituzionale</p><h3>{e(x["name"])}</h3><p>{e(x["note"])}</p><a class="btn secondary" href="{official(x["portal"],x["hosts"]+["bandiavvisi.regione.lazio.it"])}">Consulta il portale — {e(x["name"])}</a></article>'
        for x in sources.values()
    )
    entries = []
    manual = read("bandi-manuali.json")
    # Le segnalazioni redazionali sono indipendenti dall'acquisizione automatica.
    seen = set()
    for x in [*manual, *data["segnalazioni"]]:
        if x["url"] in seen:
            continue
        seen.add(x["url"])
        src = sources[x["fonte"]]
        entries.append(
            f'<article class="card"><p class="eyebrow">{e(src["name"])}{(" · segnalazione redazionale" if x in manual else "")}</p><h3>{e(x["titolo"])}</h3><p class="tag">Da verificare · scadenza non confermata</p><p>Verificare destinatari, termini, RUNTS, territorio e requisiti sul documento ufficiale.</p><a class="btn secondary" href="{official(x["url"],src["hosts"])}" aria-label="Leggi l’avviso ufficiale: {e(x["titolo"])}">Leggi l’avviso ufficiale</a></article>'
        )
    archive = "".join(
        f'<li><a href="{official(x["url"],sources[x["fonte"]]["hosts"])}">{e(x["titolo"])}</a> — {e(x["stato"])} ({e(x["scadenza"])}) · {e(x["nota"])}</li>'
        for x in data["archivio"]
    )
    status = (
        "; ".join(f'{sources[x["id"]]["name"]}: {x["stato"]}' for x in data["fonti"])
        or "Rilevazione automatica non ancora attivata."
    )
    render(
        "bandi.html",
        hero(
            "Osservatorio opportunità",
            "Bandi e finanziamenti",
            "Un punto di partenza per orientarsi tra gli avvisi pubblici del Terzo Settore.",
        )
        + '<section><div class="wrap"><h2>Fonti ufficiali</h2><div class="opportunity-grid">'
        + portals
        + '</div><p><a href="https://www.regione.lazio.it/cittadini/sociale-famiglie/opportunita-ets">Altre opportunità regionali per ETS</a> · <a href="progettazione-europea.html">Programmi europei</a></p></div></section><section class="sage"><div class="wrap"><h2>Segnalazioni da verificare</h2><p class="notice">Nessun avviso è qualificato come aperto o ammissibile automaticamente. I collegamenti sono informativi e non sostituiscono il bando ufficiale. Ultimo controllo: '
        + e(data["ultimo_controllo"] or "non eseguito")
        + ". "
        + e(status)
        + '</p><div class="opportunity-grid">'
        + (
            "".join(entries)
            or "<p>Nessuna segnalazione acquisita. Consulta direttamente i portali ufficiali.</p>"
        )
        + "</div><h2>Archivio e precedenti</h2><ul>"
        + archive
        + "</ul><p><strong>Prima di candidarsi:</strong> verificare iscrizione RUNTS, statuto, sede richiesta, termini, eventuali partner e budget. Nessuna domanda viene inviata dal sito.</p></div></section>",
    )


if __name__ == "__main__":
    main()

