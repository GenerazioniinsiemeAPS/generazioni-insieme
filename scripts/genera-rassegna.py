#!/usr/bin/env python3
"""Genera soltanto l'HTML locale da una selezione editoriale revisionata."""
import argparse, datetime, html, json, re
from pathlib import Path
from urllib.parse import urlsplit
ROOT=Path(__file__).resolve().parents[1]
FONTI={"Forum Terzo Settore":{"www.forumterzosettore.it"},"Cantiere Terzo Settore":{"www.cantiereterzosettore.it"},"CSVnet":{"csvnet.it","www.csvnet.it"}}
MESI="gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre".split()
def label(s):
 d=datetime.date.fromisoformat(s)
 return f"{d.day} {MESI[d.month-1]} {d.year}"
def render(page,data):
 selected=datetime.date.fromisoformat(data["selezione"])
 if selected>datetime.date.today():raise ValueError("Selezione futura")
 rows=data["notizie"]
 if not 3<=len(rows)<=8:raise ValueError("Da 3 a 8 schede")
 seen=set();cards=[]
 for n in sorted(rows,key=lambda x:x["data"],reverse=True):
  if n.get("approvata") is not True:raise ValueError("Scheda non revisionata")
  d=datetime.date.fromisoformat(n["data"])
  if d>selected:raise ValueError("Articolo futuro rispetto alla selezione")
  u=urlsplit(n["url"])
  if u.scheme!="https" or u.netloc not in FONTI.get(n["fonte"],set()) or not u.path.strip("/") or u.fragment or n["url"] in seen or any(ord(c)<33 for c in n["url"]):raise ValueError("Link non ammesso o duplicato")
  seen.add(n["url"])
  for k,lim in (("categoria",80),("fonte",80),("titolo",150),("sintesi",400)):
   if not isinstance(n[k],str) or not n[k].strip() or len(n[k])>lim:raise ValueError("Campo non valido: "+k)
  e=lambda k:html.escape(n[k],quote=True)
  cards.append(f'<article class="news-card"><a class="news-story" href="{e("url")}" target="_blank" rel="noopener noreferrer"><p class="eyebrow">{e("categoria")}</p><p class="news-meta">{e("fonte")} · <time datetime="{e("data")}">{label(n["data"])}</time></p><h3>{e("titolo")}</h3><p>{e("sintesi")}</p><span class="news-read">Leggi la notizia originale (nuova scheda)</span></a></article>')
 # Le apostrofi tipografiche restano inalterate; escape HTML per i dati.
 page,n=re.subn(r'(<div class="news-track" id="news-track"[^>]*>).*?(</div><button class="news-arrow news-next")',lambda m:m[1]+"".join(cards)+m[2],page,flags=re.S)
 if n!=1:raise ValueError("Contenitore rassegna non univoco")
 page,n=re.subn(r'(Selezione del )<time datetime="[^"]+">.*?</time>',lambda m:m[1]+f'<time datetime="{data["selezione"]}">{label(data["selezione"])}</time>',page)
 if n!=1:raise ValueError("Data selezione mancante")
 page,n=re.subn(r'<span id="news-position">1 di \d+</span>',f'<span id="news-position">1 di {len(rows)}</span>',page)
 if n!=1:raise ValueError("Contatore mancante")
 return page
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--verifica",action="store_true");a=p.parse_args()
 f=ROOT/"index.html";original=f.read_text(encoding="utf-8")
 output=render(original,json.loads((ROOT/"dati/rassegna-approvata.json").read_text(encoding="utf-8")))
 if a.verifica:
  if output!=original:raise SystemExit("Rassegna da rigenerare")
 else:f.write_text(output,encoding="utf-8")
 print("Rassegna revisionata: verifica completata; nessun deployment")
