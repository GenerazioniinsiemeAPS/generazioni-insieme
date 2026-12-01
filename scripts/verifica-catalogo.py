#!/usr/bin/env python3
"""Verifica schede pubbliche, percorsi locali e riferimenti del portale."""
import json,re
from pathlib import Path
from bs4 import BeautifulSoup
R=Path(__file__).resolve().parents[1]
def read(n):return json.loads((R/'dati'/n).read_text(encoding='utf-8'))
def valid_path(s):
 if not isinstance(s,str) or not re.fullmatch(r'(?:[a-zA-Z0-9-]+/)*[a-zA-Z0-9][a-zA-Z0-9._-]*',s):return False
 p=(R/s).resolve()
 return p.is_relative_to(R) and p.is_file()
seen=set()
for x in read('catalogo-pubblico.json'):
 assert isinstance(x.get('id'),str) and re.fullmatch('[a-z0-9-]+',x['id']) and x['id'] not in seen,x
 seen.add(x['id'])
 assert x.get('tipo') in ('foto','documenti','notizie'),x['id']
 assert isinstance(x.get('titolo'),str) and x['titolo'].strip(),x['id']
 assert isinstance(x.get('descrizione'),str),x['id']
 assert valid_path(x.get('percorso')),x['id']
 if x['tipo']=='foto':
  assert x.get('autorizzazione_pubblicazione') is True,x['id']
  assert x['descrizione'].strip(),x['id']
  assert Path(x['percorso']).suffix.lower() in ('.jpg','.jpeg','.png','.webp'),x['id']
paths=read('indice-pagine.json')
assert len(paths)==len(set(paths))
for p in paths:assert valid_path(p) and p.endswith('.html'),p
assert 'redazione.html' not in paths
for p in sorted((R/'format').glob('*.html')):
 s=BeautifulSoup(p.read_text(encoding='utf-8'),'html.parser')
 assert len(s.select('h1'))==1 and s.select_one('[contenteditable="true"]') and s.select_one('#stampa'),p.name
 assert s.select_one('meta[name=robots]')['content']=='noindex,nofollow',p.name
 for a in s.select('[href],[src]'):
  u=a.get('href') or a.get('src')
  assert (p.parent/u).resolve().is_relative_to(R) and (p.parent/u).is_file(),(p.name,u)
 assert p.with_suffix('.rtf').read_text(encoding='utf-8').startswith('{\\rtf1'),p.name
print(f'Catalogo: {len(seen)} schede; indice: {len(paths)} pagine; format: {len(list((R/"format").glob("*.rtf")))}; verifiche superate')

# Coordinate facoltative: solo città di sedi presenti nell'archivio.
sedi={x['id'] for x in read('sedi.json')}
coords=read('coordinate-sedi.json')
assert isinstance(coords,dict) and set(coords)<=sedi
for key,c in coords.items():
 assert c.get('precisione')=='citta' and isinstance(c.get('nota'),str) and c['nota'].strip(),key
 assert type(c.get('lat')) in (int,float) and -90<=c['lat']<=90,key
 assert type(c.get('lon')) in (int,float) and -180<=c['lon']<=180,key
print(f'Coordinate indicative: {len(coords)} città; verifica superata')
