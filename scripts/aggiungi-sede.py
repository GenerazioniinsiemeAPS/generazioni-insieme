#!/usr/bin/env python3
"""Inserisce una sede effettivamente aperta e autorizzata. Eseguire il generatore dopo."""
import argparse,json,re
from pathlib import Path
P=Path(__file__).resolve().parents[1]/'dati/sedi.json'
p=argparse.ArgumentParser();p.add_argument('--id',required=True);p.add_argument('--citta',required=True);p.add_argument('--paese',required=True);p.add_argument('--indirizzo',required=True);p.add_argument('--tipo',default='Sede territoriale');p.add_argument('--email',default='');p.add_argument('--telefono',default='');p.add_argument('--nota',default='');p.add_argument('--conferma',action='store_true',required=True);a=p.parse_args();d=vars(a);d.pop('conferma');data=json.loads(P.read_text());
if not re.fullmatch('[a-z0-9-]+',a.id) or any(x['id']==a.id for x in data):p.error('ID duplicato o non valido')
for k,v in d.items():
 if len(v)>250 or (k in ('id','citta','paese','indirizzo','tipo') and not v.strip()):p.error('Campo non valido: '+k)
if a.email and not re.fullmatch(r'[A-Za-z0-9._+%-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}',a.email):p.error('Email non valida')
if a.telefono and not re.fullmatch(r'\+?[0-9]{6,16}',a.telefono):p.error('Telefono non valido')
data.append(d);P.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n');print('Sede aggiunta alla bozza:',a.citta)
