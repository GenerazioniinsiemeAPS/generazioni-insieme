#!/usr/bin/env python3
"""Coda di soli link/date, nessun articolo copiato, nessuna scrittura sul sito."""
import datetime, email.utils, json, urllib.request, urllib.robotparser, xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
AGENT = "GenerazioniInsiemeRassegna"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        raise ValueError("Redirect non consentito")


OPENER = urllib.request.build_opener(NoRedirect())


def fetch(url, host, limit):
    u = urlsplit(url)
    if u.scheme != "https" or u.netloc != host:
        raise ValueError("Host non ammesso")
    with OPENER.open(urllib.request.Request(url, headers={"User-Agent": AGENT}), timeout=10) as r:
        data = r.read(limit + 1)
    if len(data) > limit:
        raise ValueError("Risorsa troppo grande")
    return data


def parse_feed(raw, host):
    if b"<!DOCTYPE" in raw.upper() or b"<!ENTITY" in raw.upper():
        raise ValueError("XML non ammesso")
    root = ET.fromstring(raw)
    out = []
    seen = set()
    for item in root.findall("./channel/item")[:40]:
        link = (item.findtext("link") or "").strip()
        u = urlsplit(link)
        if (
            u.scheme != "https"
            or u.netloc != host
            or not u.path.strip("/")
            or u.fragment
            or link in seen
            or any(ord(c) < 33 for c in link)
        ):
            continue
        try:
            d = email.utils.parsedate_to_datetime(item.findtext("pubDate") or "").date()
        except (TypeError, ValueError, OverflowError):
            continue
        if not datetime.date.today() - datetime.timedelta(days=45) <= d <= datetime.date.today():
            continue
        seen.add(link)
        out.append({"url": link, "data": d.isoformat(), "stato": "da-revisionare"})
    return out[:15]


def collect(s):
    if not s.get("abilitata") or not s.get("autorizzazione", "").strip():
        return {
            "fonte": s["nome"],
            "stato": "consultazione manuale; autorizzazione da verificare",
            "archivio": s["archivio"],
            "proposte": [],
        }
    host = urlsplit(s["feed"]).netloc
    if host not in {"www.forumterzosettore.it", "www.cantiereterzosettore.it"}:
        raise ValueError("Feed non previsto")
    robots = urllib.robotparser.RobotFileParser()
    robots.parse(
        fetch("https://" + host + "/robots.txt", host, 131072).decode("utf-8").splitlines()
    )
    if not robots.can_fetch(AGENT, s["feed"]):
        raise ValueError("robots.txt non consente il feed")
    return {
        "fonte": s["nome"],
        "stato": "da-revisionare",
        "proposte": parse_feed(fetch(s["feed"], host, 1048576), host),
    }


if __name__ == "__main__":
    results = []
    failed = False
    for s in json.loads((ROOT / "dati/fonti-rassegna.json").read_text()):
        try:
            results.append(collect(s))
        except Exception as e:
            failed = True
            results.append(
                {
                    "fonte": s["nome"],
                    "stato": "fonte non verificata",
                    "errore": type(e).__name__,
                    "archivio": s["archivio"],
                    "proposte": [],
                }
            )
    out = ROOT / ".rassegna"
    out.mkdir(exist_ok=True)
    (out / "proposte.json").write_text(
        json.dumps(
            {"data": datetime.date.today().isoformat(), "fonti": results},
            ensure_ascii=False,
            indent=2,
        )
        + "\n"
    )
    print("Rapporto proposte; nessuna modifica al sito")
    raise SystemExit(int(failed))
