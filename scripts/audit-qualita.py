#!/usr/bin/env python3
"""Audit automatico locale: non attesta conformità WCAG o Core Web Vitals reali."""
import json
import sys
import os
from pathlib import Path
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from threading import Thread
from urllib.parse import unquote, urlsplit
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[1]
AXE = Path(sys.argv[1]).resolve()
BUDGET = 1536 * 1024
TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"]
report = {
    "strumento": "axe-core 4.14.1",
    "criteri": TAGS,
    "budget_risorse_byte": BUDGET,
    "risultati": [],
    "errori": [],
}


class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


server = ThreadingHTTPServer(("127.0.0.1", 0), partial(Quiet, directory=str(ROOT)))
Thread(target=server.serve_forever, daemon=True).start()
origin = f"http://127.0.0.1:{server.server_port}"


def audit(page, path, width, state, resources):
    page.add_script_tag(path=str(AXE))
    result = page.evaluate(
        """async tags => {
      const r=await axe.run(document,{runOnly:{type:'tag',values:tags},resultTypes:['violations','incomplete','passes']});
      const compact=items=>items.map(x=>({id:x.id,impact:x.impact,help:x.help,
        nodes:x.nodes.map(n=>({target:n.target,summary:n.failureSummary}))}));
      return {violazioni:compact(r.violations),manuale:compact(r.incomplete),regole_superate:r.passes.length};
    }""",
        TAGS,
    )
    total = sum(resources.values())
    record = {
        "pagina": path,
        "larghezza": width,
        "stato": state,
        "risorse_byte_non_compresse": total,
        "numero_risorse": len(resources),
        "risorse_maggiori": sorted(resources.items(), key=lambda x: x[1], reverse=True)[:5],
        "budget_superato": total > BUDGET,
        **result,
    }
    report["risultati"].append(record)
    print(
        f"{path} {width} {state}: {len(result['violazioni'])} regole violate, "
        f"{len(result['manuale'])} da verificare manualmente, {total} byte",
        flush=True,
    )


try:
    with sync_playwright() as pw:
        browser = pw.chromium.launch(
            executable_path=os.environ.get("CHROMIUM_PATH") or None, args=["--no-sandbox"]
        )
        paths = sorted(ROOT.glob("*.html")) + sorted((ROOT / "format").glob("*.html"))
        for width in (1440, 390):
            for path in paths:
                rel = path.relative_to(ROOT).as_posix()
                ctx = browser.new_context(
                    viewport={"width": width, "height": 900}, reduced_motion="reduce"
                )
                page = ctx.new_page()
                resources = {}

                def request(route):
                    url = route.request.url
                    if url.startswith(origin + "/"):
                        p = (ROOT / unquote(urlsplit(url).path).lstrip("/")).resolve()
                        if p.is_relative_to(ROOT) and p.is_file():
                            resources[p.relative_to(ROOT).as_posix()] = p.stat().st_size
                        route.continue_()
                    elif url.startswith(("data:", "blob:")):
                        route.continue_()
                    else:
                        report["errori"].append(
                            f"{rel}: richiesta esterna {urlsplit(url).hostname}"
                        )
                        route.abort()

                ctx.route("**/*", request)
                page.on("pageerror", lambda e: report["errori"].append(f"{rel}: {e}"))
                page.goto(origin + "/" + rel, wait_until="networkidle")
                audit(page, rel, width, "iniziale", resources)
                if width == 390 and rel == "index.html":
                    page.locator(".menu").click()
                    expect(page.locator(".menu")).to_have_attribute("aria-expanded", "true")
                    audit(page, rel, width, "menu-aperto", resources)
                if width == 390 and rel == "cerca.html":
                    page.locator("#ricerca").fill("statuto 2025")
                    page.locator("#ricerca-avvia").click()
                    expect(
                        page.locator(
                            '#ricerca-risultati a[href="documenti/statuto-generazioni-insieme-aps-2025.pdf"]'
                        )
                    ).to_be_visible(timeout=15000)
                    audit(page, rel, width, "risultati-ricerca", resources)
                ctx.close()
        browser.close()
except Exception as e:
    report["errori"].append(str(e))
finally:
    server.shutdown()
    server.server_close()
    out = ROOT / ".audit"
    out.mkdir(exist_ok=True)
    (out / "rapporto.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
n = sum(len(x["violazioni"]) for x in report["risultati"])
b = sum(x["budget_superato"] for x in report["risultati"])
print(
    f"Audit: {len(report['risultati'])} stati; violazioni per regola/pagina: {n}; budget superati: {b}; errori: {len(report['errori'])}"
)
sys.exit(bool(n or b or report["errori"]))
