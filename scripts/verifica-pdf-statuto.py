#!/usr/bin/env python3
"""Inventario strutturale PDF: non certifica PDF/UA o WCAG."""
import hashlib
import json
from pathlib import Path
from pypdf import PdfReader

root = Path(__file__).resolve().parents[1]
path = root / "documenti/statuto-generazioni-insieme-aps-2025.pdf"
out = root / ".audit"
out.mkdir(exist_ok=True)
report = {"file": str(path.relative_to(root)), "esito": "revisione manuale necessaria"}
try:
    report["sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
    report["sha256_originale_atteso"] = "77270327212dbf3593af54a90a81e4033d180af90666a67b2f2c2894a20ad2ec"
    report["originale_invariato"] = report["sha256"] == report["sha256_originale_atteso"]
    if not report["originale_invariato"]:
        raise ValueError("Impronta originale statutario cambiata: revisione esplicita necessaria")
    reader = PdfReader(path, strict=False)
    report["cifrato"] = reader.is_encrypted
    if reader.is_encrypted:
        raise ValueError("PDF cifrato: struttura non verificabile")
    catalog = reader.trailer["/Root"]
    mark = catalog.get("/MarkInfo")
    mark = mark.get_object() if mark else {}
    report.update({
        "pagine": len(reader.pages),
        "lingua": str(catalog.get("/Lang", "")),
        "titolo": str((reader.metadata or {}).get("/Title", "")),
        "marked": bool(mark.get("/Marked", False)),
        "struct_tree_root": "/StructTreeRoot" in catalog,
        "caratteri_estratti_per_pagina": [len((p.extract_text() or "").strip()) for p in reader.pages],
        "manuale": ["ordine lettura", "semantica tag", "testo alternativo", "fedelta OCR", "screen reader", "contrasto"]
    })
    report["criticita"] = [k for k in ("lingua", "titolo", "marked", "struct_tree_root") if not report[k]]
    report["pagine_senza_testo"] = [i+1 for i,n in enumerate(report["caratteri_estratti_per_pagina"]) if n == 0]
    if not report["pagine"]:
        raise ValueError("PDF senza pagine")
except Exception as exc:
    report["errore"] = str(exc)
    raise
finally:
    (out / "statuto-pdf.json").write_text(json.dumps(report, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False))
