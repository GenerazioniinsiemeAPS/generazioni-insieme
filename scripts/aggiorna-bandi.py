#!/usr/bin/env python3
"""Legge solo fonti HTTPS ufficiali; non scarica allegati, non invia candidature."""
import json, re, urllib.request, urllib.robotparser, urllib.error, datetime, sys
from pathlib import Path
from urllib.parse import urljoin, urlsplit, urlunsplit
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
UA = "GenerazioniInsiemeAPS-Bandi/1.0"
KEY = re.compile(
    r"associazion|terzo settore|\bAPS\b|\bETS\b|volontariat|co[- ]?progett|co[- ]?programmaz|intergenerazion|inclusione sociale|cittadinanza attiva|contribut[io]|finanziament",
    re.I,
)
EXCLUDE = re.compile(
    r"graduatori|esito|liquidazion|aggiudicazion|nomina commission|elenco beneficiari|selezione n\. ?\d+ figura",
    re.I,
)
AVV = re.compile(
    r"avvis|band[oi]|manifestazione|contribut|finanziament|co[- ]?progett|co[- ]?programmaz|opportunit",
    re.I,
)


class SourceUnavailable(ValueError):
    """Fonte esterna non verificabile in sicurezza."""


class RestrictedRedirect(urllib.request.HTTPRedirectHandler):
    def __init__(self, hosts):
        self.hosts = hosts

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        u = urlsplit(newurl)
        if u.scheme != "https" or u.hostname not in self.hosts or u.username or u.password:
            raise SourceUnavailable(
                "Redirect non autorizzato verso host " + (u.hostname or "(assente)")
            )
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def fetch(url, hosts):
    u = urlsplit(url)
    if u.scheme != "https" or u.hostname not in hosts or u.username or u.password:
        raise ValueError("URL non autorizzato")
    op = urllib.request.build_opener(RestrictedRedirect(hosts))
    with op.open(
        urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,text/plain"}),
        timeout=15,
    ) as r:
        b = r.read(3_000_001)
        if len(b) > 3_000_000:
            raise SourceUnavailable("Risposta troppo grande")
        return b.decode(r.headers.get_content_charset() or "utf-8", errors="replace")


def get_source(src):
    u = urlsplit(src["url"])
    robots = urlunsplit((u.scheme, u.netloc, "/robots.txt", "", ""))
    rp = urllib.robotparser.RobotFileParser()
    try:
        rp.parse(fetch(robots, src["hosts"]).splitlines())
    except urllib.error.HTTPError as ex:
        if ex.code != 404:
            raise SourceUnavailable(f"Verifica robots.txt non riuscita (HTTP {ex.code})") from ex
        rp.parse([])
    except (OSError, SourceUnavailable) as ex:
        raise SourceUnavailable("Verifica robots.txt non riuscita: " + str(ex)) from ex
    if not rp.can_fetch(UA, src["url"]):
        raise SourceUnavailable("robots.txt non consente lettura")
    try:
        return fetch(src["url"], src["hosts"])
    except (OSError, SourceUnavailable) as ex:
        raise SourceUnavailable("Acquisizione pagina non riuscita: " + str(ex)) from ex


def extract(src, html):
    soup = BeautifulSoup(html, "html.parser")
    scope = soup.select_one("main") or soup
    links = {}
    count = 0
    for a in scope.select("a[href]"):
        title = " ".join(a.stripped_strings)
        url = urljoin(src["url"], a["href"])
        u = urlsplit(url)
        if (
            u.scheme != "https"
            or u.hostname not in src["hosts"]
            or u.username
            or u.password
            or not any(u.path.startswith(p) for p in src["paths"])
        ):
            continue
        if u.path == urlsplit(src["url"]).path or len(title) < 20 or len(title) > 400:
            continue
        count += 1
        # Le schede regionali possono avere un titolo amministrativo generico:
        # usa solo il contesto della singola scheda, mai quello di tutta la pagina.
        context = title
        for card in a.parents:
            if card.name in ("main", "body", "html"):
                break
            if card.name not in ("li", "article", "div"):
                continue
            text = " ".join(card.stripped_strings)
            if len(text) > 3500:
                break
            related = set()
            for link in card.select("a[href]"):
                v = urlsplit(urljoin(src["url"], link["href"]))
                if (
                    v.scheme == "https"
                    and v.hostname in src["hosts"]
                    and any(v.path.startswith(p) for p in src["paths"])
                ):
                    related.add((v.path, v.query))
            if related != {(u.path, u.query)}:
                break
            if len(text) > len(title) and (KEY.search(text) or EXCLUDE.search(text)):
                context = text
                break
        # In caso di titolo generico regionale e contesto non identificabile, non
        # perdere l'avviso: resta comunque una segnalazione da verificare.
        generic = src["id"] == "lazio" and bool(
            re.match(r"avviso pubblico\s*[-–—]\s*determinazione", title, re.I)
        )
        if not (AVV.search(context) and (KEY.search(context) or generic)) or EXCLUDE.search(
            context
        ):
            continue
        url = urlunsplit((u.scheme, u.netloc, u.path, u.query, ""))
        links[url] = {"fonte": src["id"], "titolo": title, "url": url, "stato": "da-verificare"}
    if not count:
        raise SourceUnavailable("Nessun collegamento compatibile: verificare struttura della fonte")
    return list(links.values())[:40]


def main():
    p = ROOT / "dati/bandi.json"
    data = json.loads(p.read_text())
    sources = json.loads((ROOT / "dati/fonti-bandi.json").read_text())
    prev = data["segnalazioni"]
    out = []
    states = []
    # Le fonti manuali non generano richieste di rete né errori di acquisizione.
    if any(type(src.get("automatico", True)) is not bool for src in sources):
        raise ValueError("Modalità di acquisizione non valida")
    automatic = sum(src.get("automatico", True) for src in sources)
    failed = 0
    for src in sources:
        if not src.get("automatico", True):
            out += [x for x in prev if x["fonte"] == src["id"]]
            states.append({"id": src["id"], "stato": "consultazione esclusivamente manuale"})
            continue
        try:
            found = extract(src, get_source(src))
            out += found
            states.append({"id": src["id"], "stato": "controllo riuscito", "numero": len(found)})
        except (SourceUnavailable, OSError) as e:
            failed += 1
            out += [x for x in prev if x["fonte"] == src["id"]]
            states.append(
                {
                    "id": src["id"],
                    "stato": "fonte non verificata; consultazione manuale necessaria; mantenute eventuali segnalazioni precedenti",
                }
            )
            print(src["id"], type(e).__name__, str(e)[:160], file=sys.stderr)
    data.update(
        ultimo_controllo=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="minutes"),
        fonti=states,
        segnalazioni=out,
    )
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(states, ensure_ascii=False))
    # Un esito parziale non equivale a una verifica completa delle fonti.
    if not automatic or failed == automatic:
        return 2
    return 3 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
