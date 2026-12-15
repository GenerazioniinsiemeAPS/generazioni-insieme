#!/usr/bin/env python3
"""Registra una sede aperta e autorizzata con coordinate della città; non pubblica."""
import argparse, json, re, math, sys
from sedi_transazione import check, recover, commit
from pathlib import Path

R = Path(__file__).resolve().parents[1] / "dati"
P = R / "sedi.json"
C = R / "coordinate-sedi.json"
if sys.argv[1:] == ["--ripristina"]:
    recover(R)
    print("Ripristino sedi completato")
    sys.exit(0)
check(R)
p = argparse.ArgumentParser()
for k in ("id", "citta", "paese", "indirizzo"):
    p.add_argument("--" + k, required=True)
p.add_argument("--tipo", default="Sede territoriale")
p.add_argument("--email", default="")
p.add_argument("--telefono", default="")
p.add_argument("--nota", default="")
p.add_argument("--lat", type=float, required=True, help="Latitudine verificata della città")
p.add_argument("--lon", type=float, required=True, help="Longitudine verificata della città")
p.add_argument("--conferma", action="store_true", required=True)
a = p.parse_args()
d = vars(a).copy()
d.pop("conferma")
lat = d.pop("lat")
lon = d.pop("lon")
data = json.loads(P.read_text())
coords = json.loads(C.read_text())
if not re.fullmatch("[a-z0-9-]+", a.id) or any(x["id"] == a.id for x in data) or a.id in coords:
    p.error("ID duplicato o non valido")
for k, v in d.items():
    if len(v) > 250 or (k in ("id", "citta", "paese", "indirizzo", "tipo") and not v.strip()):
        p.error("Campo non valido: " + k)
if a.email and not re.fullmatch(r"[A-Za-z0-9._+%-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", a.email):
    p.error("Email non valida")
if a.telefono and not re.fullmatch(r"\+?[0-9]{6,16}", a.telefono):
    p.error("Telefono non valido")
if (
    not math.isfinite(lat)
    or not math.isfinite(lon)
    or not -90 <= lat <= 90
    or not -180 <= lon <= 180
):
    p.error("Coordinate non valide")
d["stato"] = "aperta"
data.append(d)
coords[a.id] = {
    "lat": lat,
    "lon": lon,
    "precisione": "citta",
    "nota": "Posizione indicativa della città, non indirizzo esatto della sede.",
}
commit(R, data, coords)
print("Sede aperta aggiunta alla bozza con indicatore rosso:", a.citta)
