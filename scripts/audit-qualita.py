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
                # R93.3.2.A: contrasto e reflow in stati aggiuntivi.
                if width == 390:
                    for mode in ("contrasto", "testo-200", "reflow-320", "combinato"):
                        page.reload(wait_until="networkidle")
                        page.set_viewport_size({"width": 320 if mode in ("reflow-320", "combinato") else 390, "height": 900})
                        if mode in ("contrasto", "combinato"):
                            button = page.locator('[data-accessibility="contrast"]')
                            button.evaluate("el => el.click()")
                            expect(button).to_have_attribute("aria-pressed", "true")
                        if mode in ("testo-200", "combinato"):
                            page.evaluate("""() => {
                              const nodes = [...document.querySelectorAll('body, body *')];
                              const sizes = nodes.map(e => parseFloat(getComputedStyle(e).fontSize));
                              nodes.forEach((e,i) => {
                                if (Number.isFinite(sizes[i])) e.style.setProperty('font-size', sizes[i]*2+'px','important');
                              });
                            }""")
                        geometry = page.evaluate("""() => ({
                          viewport: innerWidth, document: document.documentElement.scrollWidth,
                          clipped: [...document.querySelectorAll('main p, main h1, main h2, main h3, main button, main a')]
                            .filter(e => e.getClientRects().length && e.clientWidth > 0 &&
                              ['hidden','clip'].includes(getComputedStyle(e).overflowX) &&
                              e.scrollWidth > e.clientWidth + 1)
                            .map(e => ({tag:e.tagName,text:e.textContent.trim().slice(0,100)}))
                        })""")
                        if geometry["document"] > geometry["viewport"] + 1 or geometry["clipped"]:
                            report["errori"].append(f"{rel}: {mode}: {geometry}")
                        # Check each rendered brand text fragment, not just its container.
                        brand = page.evaluate("""() => {
                          const el = document.querySelector('.brand > span');
                          if (!el) return {ok:false, reason:'brand missing'};
                          const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
                          const failures = [];
                          let node, fragments = 0;
                          while ((node = walker.nextNode())) {
                            if (!node.textContent.trim()) continue;
                            const range = document.createRange();
                            range.selectNodeContents(node);
                            for (const r of range.getClientRects()) {
                              if (!r.width || !r.height) continue;
                              fragments++;
                              const x = r.left + r.width / 2, y = r.top + r.height / 2;
                              const hit = document.elementFromPoint(x,y);
                              if (r.left < -1 || r.right > innerWidth+1 ||
                                  r.top < -1 || r.bottom > innerHeight+1 || !hit || !el.contains(hit))
                                failures.push({rect:r.toJSON(),hit:hit?.className || hit?.tagName || null});
                            }
                          }
                          return {ok:fragments>0 && failures.length===0, fragments, failures};
                        }""")
                        if not brand["ok"]:
                            report["errori"].append(f"{rel}: {mode}: brand: {brand}")
                        audit(page, rel, geometry["viewport"], mode, resources)
                        report["risultati"][-1]["brand_geometria"] = brand
                        if mode in ("contrasto", "combinato"):
                            button.evaluate("el => el.click()")
                            expect(button).to_have_attribute("aria-pressed", "false")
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
