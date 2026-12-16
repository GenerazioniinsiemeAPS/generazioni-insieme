#!/usr/bin/env python3
"""Proxy Chromium per focus dello skip link con colori forzati, non verifica visiva WCAG."""
import json
import os
from pathlib import Path
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from threading import Thread
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

server = ThreadingHTTPServer(("127.0.0.1", 0), partial(Quiet, directory=str(ROOT)))
Thread(target=server.serve_forever, daemon=True).start()
origin = f"http://127.0.0.1:{server.server_port}"
paths = sorted(ROOT.glob("*.html")) + sorted((ROOT/"format").glob("*.html"))
report = {"limite": "Emulazione Chromium, non contrasto misurato o screen reader reale", "stati": [], "errori": []}
try:
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH") or None, args=["--no-sandbox"])
        for width in (320, 1440):
            ctx = browser.new_context(viewport={"width": width, "height": 900}, forced_colors="active", reduced_motion="reduce")
            ctx.route("**/*", lambda route: route.continue_() if route.request.url.startswith((origin+"/", "data:", "blob:")) else route.abort())
            page = ctx.new_page()
            for path in paths:
                rel = path.relative_to(ROOT).as_posix()
                try:
                    page.goto(origin+"/"+rel, wait_until="load")
                    page.keyboard.press("Tab")
                    details = page.evaluate("""() => {
                      const el=document.activeElement, s=getComputedStyle(el), r=el.getBoundingClientRect();
                      const hit=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);
                      return {forced:matchMedia('(forced-colors: active)').matches,
                        skip:el.matches('.skip'), outline:s.outline, color:s.color,
                        background:s.backgroundColor, rect:r.toJSON(),
                        ok:el.matches('.skip') && s.outlineStyle!=='none' &&
                          parseFloat(s.outlineWidth)>=3 && s.visibility==='visible' &&
                          Number(s.opacity)>0 && r.width>0 && r.height>0 &&
                          r.left>=0 && r.top>=0 && r.right<=innerWidth && r.bottom<=innerHeight &&
                          !!hit && el.contains(hit) && document.documentElement.scrollWidth<=innerWidth+1};
                    }""")
                    page.keyboard.press("Enter")
                    details["destinazione"] = page.evaluate("location.hash === '#contenuto'")
                    details["ok"] = details["ok"] and details["forced"] and details["destinazione"]
                    report["stati"].append({"pagina": rel, "larghezza": width, **details})
                    if not details["ok"]:
                        report["errori"].append(f"{rel} {width}px: {details}")
                except Exception as exc:
                    report["errori"].append(f"{rel} {width}px: {exc}")
            ctx.close()
        browser.close()
except Exception as exc:
    report["errori"].append(str(exc))
finally:
    if not paths or len(report["stati"]) != 2 * len(paths):
        report["errori"].append("Matrice colori forzati incompleta")
    server.shutdown()
    server.server_close()
    out = ROOT/".audit"
    out.mkdir(exist_ok=True)
    (out/"colori-forzati.json").write_text(json.dumps(report, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
print(f"Colori forzati: {len(report['stati'])} stati, {len(report['errori'])} errori")
if report["errori"]:
    raise SystemExit(1)
