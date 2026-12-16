#!/usr/bin/env python3
from pathlib import Path
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from threading import Thread
from playwright.sync_api import sync_playwright, expect
import os, sys, re

ROOT = Path(__file__).resolve().parents[1]
ENGINE = os.environ.get("GI_BROWSER", "chromium")
if ENGINE not in ("chromium", "firefox", "webkit"):
    raise ValueError("Browser non ammesso")


class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


server = ThreadingHTTPServer(("127.0.0.1", 0), partial(Quiet, directory=str(ROOT)))
Thread(target=server.serve_forever, daemon=True).start()
origin = f"http://127.0.0.1:{server.server_port}"
errors = []
count = 0
placeholder_count = 0
link_name_count = 0
try:
    with sync_playwright() as pw:
        options = (
            {"executable_path": os.environ.get("CHROMIUM_PATH") or None, "args": ["--no-sandbox"]}
            if ENGINE == "chromium"
            else {}
        )
        browser = getattr(pw, ENGINE).launch(**options)
        ctx = browser.new_context(viewport={"width": 1440, "height": 900}, reduced_motion="reduce")
        page = ctx.new_page()
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on(
            "request",
            lambda r: (
                errors.append("Richiesta esterna: " + r.url)
                if not r.url.startswith(origin + "/") and not r.url.startswith("data:")
                else None
            ),
        )
        ctx.route(
            "**/*",
            lambda r: (
                r.continue_()
                if r.request.url.startswith(origin + "/") or r.request.url.startswith("data:")
                else r.abort()
            ),
        )
        page.on(
            "response",
            lambda r: errors.append(f"Risorsa {r.status}: {r.url}") if r.status >= 400 else None,
        )
        for w in (1440, 768, 390, 320):
            page.set_viewport_size({"width": w, "height": 900})
            for p in sorted(ROOT.glob("*.html")):
                page.goto(origin + "/" + p.name, wait_until="load")
                count += 1
                # R93.4.6: nomi dei link espliciti anche fuori dal contesto visivo.
                specific_links = {
                    "bandi.html": ["Consulta il portale — Regione Lazio", "Consulta il portale — Roma Capitale",
                                   "Consulta il portale — Comune di Aprilia"],
                    "link-utili.html": ["Sito del Ministero del Lavoro", "Sito della Regione Lazio",
                                        "Sito di Roma Capitale", "Sito del Comune di Aprilia", "Sito dell’Unione europea",
                                        "Portale Erasmus+", "Portale Funding & Tenders", "Sito del Garante privacy"],
                    "sala-stampa.html": ["Consulta la presentazione istituzionale", "Contatta l’associazione per la stampa"],
                    "sedi.html": ["Apri mappa esterna: Roma — Italia"],
                }
                for name in specific_links.get(p.name, []):
                    expect(page.get_by_role("link", name=name, exact=True)).to_be_visible()
                    link_name_count += 1
                # R93.4.2: inspect computed placeholder style in both readability modes.
                placeholder_checks = page.evaluate("""() => {
  const fields = [...document.querySelectorAll('main .field input[placeholder], main .field textarea[placeholder]')];
  const body = document.body;
  const wasHigh = body.classList.contains('high-contrast');
  const linear = n => {
    const s = n / 255;
    return s <= 0.04045 ? s / 12.92 : ((s + 0.055) / 1.055) ** 2.4;
  };
  const luminance = color => {
    const values = color.match(/[0-9.]+/g)?.map(Number);
    if (!values || values.length !== 3 || !color.startsWith('rgb('))
      throw Error('Colore RGB opaco atteso: ' + color);
    return values.map(linear).reduce((sum, v, i) => sum + v * [0.2126, 0.7152, 0.0722][i], 0);
  };
  const checks = [];
  try {
    for (const high of [false, true]) {
      body.classList.toggle('high-contrast', high);
      for (const el of fields) {
        const placeholder = getComputedStyle(el, '::placeholder');
        const foreground = placeholder.color;
        const background = getComputedStyle(el).backgroundColor;
        const a = luminance(foreground), b = luminance(background);
        const ratio = (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05);
        checks.push({ id: el.id, high, foreground, background, opacity: placeholder.opacity,
          ratio, valid: placeholder.opacity === '1' && ratio >= (high ? 10 : 6) });
      }
    }
  } finally {
    body.classList.toggle('high-contrast', wasHigh);
  }
  return checks;
}""")
                placeholder_count += len(placeholder_checks)
                for check in placeholder_checks:
                    if not check["valid"]:
                        errors.append(f"{p.name} {w}px: contrasto segnaposto {check}")
                # Exercise real lazy loading before capturing a full-page image.
                # Scroll each visible content image into view, then wait for decode.
                # Do not replace lazy loading in production markup.
                for img in page.locator("main img").all():
                    if img.is_visible():
                        source = img.get_attribute("src")
                        try:
                            img.scroll_into_view_if_needed(timeout=10000)
                            # Wait for the lazy request to finish before decode.
                            handle = img.element_handle(timeout=10000)
                            try:
                                page.wait_for_function(
                                    "el => el.complete && el.naturalWidth > 0 && el.naturalHeight > 0",
                                    arg=handle, timeout=10000,
                                )
                                handle.evaluate("""async el => {
                                  let timer;
                                  try {
                                    await Promise.race([
                                      el.decode(),
                                      new Promise((_, reject) => {
                                        timer = setTimeout(() => reject(Error("Timeout decode")), 10000);
                                      })
                                    ]);
                                    if (!el.complete || !el.naturalWidth || !el.naturalHeight)
                                      throw Error("Immagine non decodificata: " + el.src);
                                  } finally {
                                    clearTimeout(timer);
                                  }
                                }""")
                            finally:
                                handle.dispose()
                        except Exception as exc:
                            raise RuntimeError(
                                f"{ENGINE}: {p.name} {w}px: immagine {source!r}: {exc}"
                            ) from exc
                page.evaluate("window.scrollTo(0, 0)")
                if p.name == "libri.html":
                    covers = page.locator("main img.book-cover-photo")
                    expect(covers).to_have_count(2)
                    for cover in covers.all():
                        expect(cover).to_be_visible()
                        assert cover.evaluate("el => el.complete && el.naturalWidth > 0"), "Copertina non caricata"
                if p.name in ("modulistica.html", "redazione.html"):
                    assert page.locator("footer").evaluate(
                        "el => el.getBoundingClientRect().bottom + scrollY >= innerHeight - 1"
                    ), "Footer non allineato al fondo"
                if page.evaluate("document.documentElement.scrollWidth>innerWidth+1"):
                    details = page.evaluate(
                        """() => ({viewport:innerWidth,documentWidth:document.documentElement.scrollWidth,
       elements:[...document.querySelectorAll('main *,header *,footer *')].map(e=>({e,r:e.getBoundingClientRect()}))
       .filter(({e,r})=>r.width>0&&r.right>innerWidth+1&&!e.closest('.budget'))
       .slice(0,12).map(({e,r})=>({tag:e.tagName,cls:String(e.className),right:Math.round(r.right),width:Math.round(r.width)}))})"""
                    )
                    errors.append(f"{p.name} {w}: overflow {details}")
                if (
                    ENGINE == "chromium"
                    and w in (1440, 390)

                ):
                    out = Path(os.environ.get("GI_SCREENSHOTS", str(ROOT / ".anteprime")))
                    out.mkdir(exist_ok=True)
                    page.screenshot(
                        path=str(out / f"{p.stem}-{w}.png"), full_page=True, animations="disabled"
                    )
        page.set_viewport_size({"width": 390, "height": 844})
        page.goto(origin + "/bandi.html")
        expect(page.locator("#roma-consultazione a")).to_have_count(3)
        page.keyboard.press("Tab")
        expect(page.locator(".skip")).to_be_focused()
        page.keyboard.press("Enter")
        assert page.evaluate("location.hash") == "#contenuto"
        m = page.locator(".menu")
        expect(m).to_have_text("Menu")
        expect(m).to_have_accessible_name("Apri menu")
        m.focus()
        page.keyboard.press("Enter")
        expect(m).to_have_attribute("aria-expanded", "true")
        page.keyboard.press("Escape")
        expect(m).to_have_attribute("aria-expanded", "false")
        expect(m).to_be_focused()
        page.goto(origin + "/sedi.html")
        expect(page.locator("#sede-roma")).to_be_visible()
        page.goto(origin + "/scrivici.html")
        expect(page.locator("button[type=submit]")).to_be_enabled()
        assert page.locator("form [name]").count() == 0

        # Verifica dei comandi di leggibilità e navigazione nei menu.
        page.goto(origin + "/index.html")
        m = page.locator(".menu")
        m.click()
        # Menu mobile aperto nel flusso: niente sovrapposizione alla Home.
        for width in (320, 390, 768):
            page.set_viewport_size({"width": width, "height": 844})
            assert page.evaluate(
                """() => {
    const nav=document.querySelector('.navlinks'), header=document.querySelector('header'), main=document.querySelector('main');
    return nav.classList.contains('open') && getComputedStyle(nav).position==='static' &&
     nav.getBoundingClientRect().bottom<=header.getBoundingClientRect().bottom+1 &&
     header.getBoundingClientRect().bottom<=main.getBoundingClientRect().top+1 &&
     document.documentElement.scrollWidth<=innerWidth+1;
   }"""
            )
        page.set_viewport_size({"width": 390, "height": 844})
        trigger = page.locator(".nav-trigger").filter(has_text="Risorse")
        trigger.focus()
        trigger.press("ArrowDown")
        expect(trigger).to_have_attribute("aria-expanded", "true")
        expect(page.locator(".nav-group.open .nav-submenu a").first).to_be_focused()
        page.keyboard.press("Escape")
        expect(trigger).to_have_attribute("aria-expanded", "false")
        expect(trigger).to_be_focused()
        page.keyboard.press("Escape")
        expect(m).to_have_attribute("aria-expanded", "false")
        for control, cls in [("text", "large-text"), ("contrast", "high-contrast")]:
            button = page.locator('[data-accessibility="' + control + '"]')
            button.click()
            expect(button).to_have_attribute("aria-pressed", "true")
            assert page.locator("body").evaluate("(el,cls)=>el.classList.contains(cls)", cls)
            assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1")
            button.click()
            expect(button).to_have_attribute("aria-pressed", "false")
        page.set_viewport_size({"width": 1440, "height": 900})
        expect(m).to_be_hidden()
        page.set_viewport_size({"width": 390, "height": 844})

        # R93.3.1: independent keyboard and text-spacing probes.
        accessibility_count = 0
        for width in (320, 1440):
            page.set_viewport_size({"width": width, "height": 900})
            for path in sorted(ROOT.glob("*.html")):
                page.goto(origin + "/" + path.name, wait_until="load")
                label = f"{ENGINE}: {path.name} {width}px"
                expect(page.locator("main")).to_have_count(1)
                page.keyboard.press("Tab")
                expect(page.locator(".skip")).to_be_focused()
                # Explicit focus styling and geometry, independent of :focus-visible heuristics.
                probe_focus = """() => {
                    const el = document.activeElement, s = getComputedStyle(el);
                    const r = el.getBoundingClientRect();
                    const outline = s.outlineStyle !== 'none' && parseFloat(s.outlineWidth) >= 3;
                    const inside = r.width > 0 && r.height > 0 && r.left >= 0 &&
                        r.top >= 0 && r.right <= innerWidth && r.bottom <= innerHeight;
                    const hit = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2);
                    return {ok: outline && inside && s.visibility === 'visible' &&
                        Number(s.opacity) > 0 && !!hit && el.contains(hit),
                        outline: s.outline, color: s.color, background: s.backgroundColor,
                        rect: r.toJSON(), hit: hit?.tagName, focusVisible: el.matches(':focus-visible')};
                }"""
                details = page.evaluate(probe_focus)
                if not details["ok"]:
                    errors.append(label + ": focus skip link: " + repr(details))
                page.keyboard.press("Tab")
                assert page.evaluate("!document.activeElement.matches('.skip,body,html')"), label + ": Tab non avanza"
                page.keyboard.press("Shift+Tab")
                expect(page.locator(".skip")).to_be_focused()
                page.keyboard.press("Enter")
                assert page.evaluate("location.hash") == "#contenuto", label + ": skip link"
                spacing = page.add_style_tag(content="""
                    main, main * {
                      line-height: 1.5 !important;
                      letter-spacing: .12em !important;
                      word-spacing: .16em !important;
                    }
                    main p { margin-bottom: 2em !important; }
                """)
                try:
                    if page.evaluate("document.documentElement.scrollWidth > innerWidth + 1"):
                        errors.append(label + ": overflow documento con spaziatura testo")
                finally:
                    spacing.evaluate("el => el.remove()")
                accessibility_count += 1
        print(f"R93.3.1: {accessibility_count} stati tastiera e spaziatura testo verificati")
        page.set_viewport_size({"width": 390, "height": 844})
        for name, status in (
            ("cerca.html", "#ricerca-stato"),
            ("archivio.html", "#catalogo-stato"),
            ("nel-mondo.html", "#mappa-stato"),
            ("scrivici.html", "#form-feedback"),
        ):
            page.goto(origin + "/" + name)
            expect(page.locator(status)).to_have_attribute("role", "status")
        page.goto(origin + "/cerca.html")
        page.locator("#ricerca").fill("inesistente-zz-890")
        page.locator("#ricerca-avvia").press("Enter")
        expect(page.locator("#ricerca-stato")).to_have_text("0 risultati")
        page.goto(origin + "/index.html")
        page.locator("#news-next").press("Enter")
        expect(page.locator("#news-position")).to_have_text(re.compile(r"^2 di \d+$"))
        page.goto(origin + "/nel-mondo.html")
        page.get_by_role("button", name="Vai alla scheda di Roma (posizione indicativa) — da validare").press("Enter")
        expect(page.locator("#mappa-sede-roma")).to_be_focused()

        # Funzioni del nuovo portale: dati reali, fixture isolate e nessuna pubblicazione.
        page.goto(origin + "/cerca.html")
        page.locator("#ricerca").fill("statuto 2025")
        page.locator("#ricerca-tipo").select_option("documenti")
        page.locator("#ricerca-avvia").click()
        expect(
            page.locator(
                '#ricerca-risultati a[href="documenti/statuto-generazioni-insieme-aps-2025.pdf"]'
            )
        ).to_be_visible(timeout=15000)
        expect(page.locator('#ricerca-risultati a[href="documenti/statuto-generazioni-insieme-aps-2025.pdf"]')).to_have_accessible_name(
            "Consulta: Statuto Generazioni Insieme APS 2025 (PDF)"
        )
        link_name_count += 1
        page.locator("#ricerca").fill("patrocinio")
        page.locator("#ricerca-avvia").click()
        expect(page.locator("#ricerca-stato")).not_to_have_text("Ricerca in corso…")
        expect(
            page.locator(
                '#ricerca-risultati a[href^="format/"],#ricerca-risultati a[href="modulistica.html"],#ricerca-risultati a[href="redazione.html"]'
            )
        ).to_have_count(0)
        page.locator("#ricerca-tipo").select_option("bandi")
        page.locator("#ricerca").fill("Comunità Solidali 2026")
        page.locator("#ricerca-avvia").click()
        expect(
            page.locator("#ricerca-risultati").get_by_text("Comunità Solidali 2026", exact=True)
        ).to_be_visible()
        page.locator("#ricerca").fill("inesistente-zz-890")
        page.locator("#ricerca").press("Enter")
        expect(page.locator("#ricerca-stato")).to_have_text("0 risultati")
        # Equivalenza del testo e percorso normale senza richieste HTML.
        probe_static = ctx.new_page()
        try:
            probe_static.goto(origin + "/cerca.html")
            assert probe_static.evaluate("""async () => {
              const paths = await (await fetch("dati/indice-pagine.json")).json();
              const rows = await (await fetch("dati/indice-ricerca.json")).json();
              const dom = await Promise.all(paths.map(async p => {
                const d = new DOMParser().parseFromString(await (await fetch(p)).text(), "text/html");
                return [p, d.querySelector("h1")?.textContent || p, d.querySelector('meta[name="description"]')?.content || "", d.querySelector("main")?.textContent || ""];
              }));
              return rows.length === paths.length && rows.every((r,i) => JSON.stringify([r.percorso,r.titolo,r.descrizione,r.testo]) === JSON.stringify(dom[i]));
            }"""), "Indice statico non equivalente al DOM"
            requested = []
            probe_static.on("request", lambda req: requested.append(req.url))
            probe_static.locator("#ricerca").fill("statuto 2025")
            probe_static.locator("#ricerca-avvia").click()
            expect(probe_static.locator("#ricerca-stato")).to_have_text(re.compile(r"^\d+ risultati$"))
            assert len([u for u in requested if "/dati/" in u]) == 5, requested
            assert not any(u.endswith(".html") for u in requested), requested
            probe_static.route("**/dati/indice-ricerca.json", lambda route: route.fulfill(json=[]))
            probe_static.reload()
            requested.clear()
            probe_static.locator("#ricerca").fill("statuto 2025")
            probe_static.locator("#ricerca-avvia").click()
            expect(probe_static.locator("#ricerca-stato")).to_have_text(re.compile(r"^\d+ risultati$"))
            assert any(u.endswith("/associazione.html") for u in requested), requested
            print("R93.1.4: equivalenza DOM, cinque richieste JSON e fallback schema superati")
        finally:
            probe_static.close()
        # Fixture HTTP isolate dai controlli ordinari: nessun dato reale modificato.
        probe = ctx.new_page()
        probe.on("pageerror", lambda e: errors.append(str(e)))
        blocked = {"associazione.html", "indice-ricerca.json"}
        try:

            def unavailable(route):
                url = route.request.url
                if not url.startswith(origin + "/"):
                    route.abort()
                elif url.rsplit("/", 1)[-1] in blocked:
                    route.fulfill(status=503, body="Test indisponibilita")
                else:
                    route.continue_()

            probe.route("**/*", unavailable)
            probe.goto(origin + "/cerca.html")
            query = probe.locator("#ricerca")
            submit = probe.locator("#ricerca-avvia")
            status = probe.locator("#ricerca-stato")
            results = probe.locator("#ricerca-risultati")
            statute = results.locator('a[href="documenti/statuto-generazioni-insieme-aps-2025.pdf"]')
            query.fill("statuto 2025")
            submit.click()
            expect(status).to_contain_text("Ricerca parziale")
            expect(statute).to_be_visible()
            blocked.add("attivita.html")
            submit.click()
            expect(status).to_contain_text("Ricerca parziale")
            expect(statute).to_be_visible()
            blocked.clear()
            submit.click()
            expect(status).to_have_text(re.compile(r"^\d+ risultati$"))
            expect(statute).to_be_visible()

            blocked.update({"catalogo-pubblico.json", "indice-ricerca.json"})
            probe.reload()
            query.fill("statuto")
            submit.click()
            expect(status).to_contain_text("Ricerca parziale")
            blocked.update(
                {"indice-pagine.json", "bandi.json", "bandi-manuali.json"}
            )
            submit.click()
            expect(status).to_have_text("Indice non disponibile. Riprova.")
            expect(results.locator("article")).to_have_count(0)
            blocked.clear()
            query.fill("statuto 2025")
            submit.click()
            expect(status).to_have_text(re.compile(r"^\d+ risultati$"))
            expect(statute).to_be_visible()
            print("R93.1.2: indisponibilita parziale, totale e ripristino superati")
        finally:
            probe.close()
        page.goto(origin + "/archivio.html")
        expect(
            page.locator(
                '[data-catalogo="documenti"] a[href="documenti/statuto-generazioni-insieme-aps-2025.pdf"]'
            )
        ).to_be_visible()
        expect(page.locator('[data-catalogo="documenti"] a[href="documenti/statuto-generazioni-insieme-aps-2025.pdf"]')).to_have_accessible_name(
            "Consulta: Statuto Generazioni Insieme APS 2025 (PDF)"
        )
        link_name_count += 1
        page.locator("#catalogo-cerca").fill("inesistente-zz")
        expect(page.locator("#catalogo-stato")).to_have_text("0 contenuti")
        expect(page.locator('[data-catalogo="foto"] .catalog-empty')).to_be_visible()
        expect(page.locator('[data-catalogo="documenti"] .catalog-empty')).to_be_visible()
        # Foto di test solo in memoria, mai aggiunte all'archivio reale.
        page.route(
            "**/dati/catalogo-pubblico.json",
            lambda route: route.fulfill(
                json=[
                    {
                        "id": "test",
                        "tipo": "foto",
                        "titolo": "Album prova",
                        "descrizione": "Immagine di test",
                        "categoria": "Evento",
                        "anno": 2026,
                        "percorso": "assets/logo-web.webp",
                    }
                ]
            ),
        )
        page.goto(origin + "/archivio.html")
        expect(page.locator('[data-catalogo="foto"] img')).to_have_attribute(
            "alt", "Immagine di test"
        )
        expect(page.locator('[data-catalogo="foto"] a[href="assets/logo-web.webp"]')).to_have_accessible_name("Consulta: Album prova")
        link_name_count += 1
        page.unroute("**/dati/catalogo-pubblico.json")
        page.goto(origin + "/sala-stampa.html")
        # La bozza intervista non deve essere distribuita nel candidato pubblico.
        expect(page.locator('[data-catalogo="notizie"] a[href="intervista.html"]')).to_have_count(0)
        expect(page.locator('[data-catalogo="notizie"] .catalog-empty')).to_be_visible()
        page.goto(origin + "/intervista.html")
        expect(page.locator("main h1")).to_have_text("Interviste e contributi")
        expect(page.locator("main img")).to_have_count(0)
        expect(page.locator('main a[href="sala-stampa.html"]')).to_be_visible()
        page.goto(origin + "/cerca.html")
        page.locator("#ricerca").fill("liste d'attesa")
        page.locator("#ricerca-avvia").click()
        expect(page.locator("#ricerca-stato")).to_have_text(re.compile(r"^\d+ risultati$"))
        expect(page.locator('#ricerca-risultati a[href="intervista.html"]')).to_have_count(0)
        page.goto(origin + "/index.html")
        track = page.locator("#news-track")
        toggle = page.locator("#news-toggle")
        position = page.locator("#news-position")
        import json

        count_news = len(json.loads((ROOT / "dati/rassegna-approvata.json").read_text())["notizie"])
        expect(track.locator(".news-card")).to_have_count(count_news)
        assert track.locator('a[href^="https://"][target="_blank"]').count() == count_news
        expect(toggle).to_have_text("Riprendi scorrimento")
        page.locator("#news-next").click()
        expect(position).to_have_text(f"2 di {count_news}")
        assert track.evaluate("el=>el.scrollLeft>0")
        page.locator("#news-prev").click()
        expect(position).to_have_text(f"1 di {count_news}")
        page.clock.install()
        toggle.click()
        expect(toggle).to_have_text("Pausa scorrimento")
        page.clock.run_for(8200)
        expect(position).to_have_text(f"2 di {count_news}")
        toggle.click()
        expect(toggle).to_have_text("Riprendi scorrimento")
        page.clock.run_for(8200)
        expect(position).to_have_text(f"2 di {count_news}")
        page.locator("#news-prev").click()
        expect(position).to_have_text(f"1 di {count_news}")
        page.goto(origin + "/sala-stampa.html")
        expect(page.locator('a[href="index.html#rassegna-terzo-settore"]')).to_be_visible()
        page.goto(origin + "/index.html")
        expect(page.locator("#home-mappa")).to_have_attribute("href", "nel-mondo.html")
        page.locator("#home-mappa").click()
        expect(page).to_have_url(origin + "/nel-mondo.html")
        expect(page.locator("#mappa-mondiale-esterna")).to_have_attribute(
            "href", "https://www.openstreetmap.org/#map=2/20/0"
        )
        page.goto(origin + "/contatti.html")
        expect(page.locator("#contatti-mappa")).to_have_attribute("href", "nel-mondo.html")
        expect(page.locator(".contact-map a")).to_be_visible()
        assert (
            page.locator(".contact-map").bounding_box()["height"] < 250
        ), "Riquadro contatti troppo alto"
        page.goto(origin + "/nel-mondo.html")
        expect(page.locator("h1.world-title")).to_have_text("Generazioni Insieme nel mondo")
        page.goto(origin + "/nel-mondo.html")
        expect(
            page.locator("#mappa-sedi").get_by_role("heading", name="Roma — Italia")
        ).to_be_visible()
        expect(
            page.locator('#mappa-sedi a[href^="https://www.openstreetmap.org/search?query="]')
        ).to_be_visible()
        expect(page.locator('#mappa-sedi a[href="sedi.html"]')).to_have_accessible_name("Consulta: Roma — Italia")
        expect(page.locator('#mappa-sedi a[href^="https://www.openstreetmap.org/search?query="]')).to_have_accessible_name(
            "Apri mappa della sede: Roma — Italia"
        )
        link_name_count += 2
        marker = page.get_by_role(
            "button", name="Vai alla scheda di Roma (posizione indicativa) — da validare"
        )
        expect(marker).to_be_visible()
        marker.click()
        expect(page.locator("#mappa-sede-roma")).to_be_focused()
        page.locator("#mappa-filtro").fill("inesistente-zz")
        expect(page.locator("#mappa-stato")).to_have_text(
            "0 sedi nell’elenco · 0 città sulla mappa"
        )
        expect(marker).to_have_count(0)
        page.locator("#mappa-filtro").fill("Italia")
        expect(marker).to_be_visible()
        expect(page.locator(".world-marker-pending")).to_have_count(1)
        # Sede fittizia esclusivamente in memoria: verifica indicatore rosso e filtro.
        import json

        sedi_fixture = json.loads((ROOT / "dati/sedi.json").read_text())
        coords_fixture = json.loads((ROOT / "dati/coordinate-sedi.json").read_text())
        sedi_fixture.append(
            {
                "id": "test-aperta",
                "citta": "Citta prova",
                "paese": "Paese prova",
                "indirizzo": "Indirizzo prova",
                "tipo": "Sede territoriale",
                "stato": "aperta",
            }
        )
        coords_fixture["test-aperta"] = {"lat": 12.34, "lon": -45.67, "precisione": "citta"}
        page.route("**/dati/sedi.json", lambda r: r.fulfill(json=sedi_fixture))
        page.route("**/dati/coordinate-sedi.json", lambda r: r.fulfill(json=coords_fixture))
        page.goto(origin + "/nel-mondo.html")
        opened = page.get_by_role(
            "button", name="Vai alla scheda di Citta prova (posizione indicativa) — sede aperta"
        )
        expect(opened).to_be_visible()
        assert (
            opened.evaluate("el=>getComputedStyle(el,'::before').backgroundColor")
            == "rgb(199, 25, 38)"
        )
        opened.click()
        expect(page.locator("#mappa-sede-test-aperta")).to_be_focused()
        page.locator("#mappa-filtro").fill("Paese prova")
        expect(opened).to_be_visible()
        expect(page.locator(".world-marker-pending")).to_have_count(0)
        page.unroute("**/dati/sedi.json")
        page.unroute("**/dati/coordinate-sedi.json")
        # Collegamento istituzionale RUNTS in entrambe le pagine, senza richieste esterne.
        for name in ("link-utili.html", "trasparenza.html"):
            page.goto(origin + "/" + name)
            runts = page.locator("#runts-ufficiale")
            expect(runts).to_be_visible()
            expect(runts).to_have_attribute(
                "href", "https://servizi.lavoro.gov.it/runts/it-it/Ricerca-enti"
            )
            expect(runts).to_have_accessible_name("Consulta il registro RUNTS")
            if name == "trasparenza.html":
                for value in ("96626670580", "154761", "G08480 del 3 luglio 2025", "7 luglio 2025"):
                    expect(page.locator("main").get_by_text(value, exact=True)).to_be_visible()
                expect(page.locator("main .notice")).to_contain_text(
                    "Iscrizione riscontrata nella scheda ufficiale RUNTS"
                )
                expect(page.locator(".transparency-grid > .card")).to_have_count(4)
                expect(page.locator(".runts-details dt")).to_have_count(6)
                for width in (320, 390, 768, 1440):
                    page.set_viewport_size({"width": width, "height": 900})
                    assert page.evaluate(
                        """() => {
      const grid=document.querySelector('.transparency-grid'), cards=[...grid.children], lead=cards[0].getBoundingClientRect(), rest=cards.slice(1).map(x=>x.getBoundingClientRect());
      return Math.abs(lead.width-grid.getBoundingClientRect().width)<2 && rest.every(r=>r.top>=lead.bottom) &&
       (innerWidth<=850 || rest.every(r=>Math.abs(r.top-rest[0].top)<2)) &&
       getComputedStyle(cards[0].querySelector('h2')).overflowWrap==='normal' && document.documentElement.scrollWidth<=innerWidth+1;
     }"""
                    ), f"Trasparenza: layout non conforme a {width}px"
                page.set_viewport_size({"width": 390, "height": 844})
        login_url = "https://github.com/login?return_to=%2FGenerazioniinsiemeAPS%2Fredazione-generazioni-insieme"
        for name in ("modulistica.html", "redazione.html"):
            page.goto(origin + "/" + name)
            expect(page.locator("main h1")).to_have_text("Risorse istituzionali")
            expect(page.locator('a[href="' + login_url + '"]')).to_have_count(0)
            expect(
                page.locator(
                    'main form,main input,main textarea,main [contenteditable],a[download],a[href^="format/"]'
                )
            ).to_have_count(0)
            assert page.locator('input[type="password"]').count() == 0
        assert page.request.get(origin + "/format/lettera-istituzionale.html").status == 404
        assert page.request.get(origin + "/format/lettera-istituzionale.rtf").status == 404
        page.goto(origin + "/index.html")
        assert page.locator('a[href="' + login_url + '"]').count() == 0
        photo = page.locator(".hero-visual img")
        expect(photo).to_be_visible()
        assert photo.evaluate("el=>el.complete&&el.naturalWidth>0")
        print(
            "Funzioni portale: ricerca, archivio, sala stampa, mappa e separazione redazionale superate"
        )
        nojs = browser.new_context(
            java_script_enabled=False, viewport={"width": 390, "height": 844}
        )
        p = nojs.new_page()
        p.goto(origin + "/scrivici.html")
        expect(p.locator("button[type=submit]")).to_be_disabled()
        expect(p.locator('.navlinks a[href="archivio.html"]')).to_be_visible()
        expect(p.locator('.navlinks a[href="bandi.html"]')).to_be_visible()
        assert p.evaluate("document.documentElement.scrollWidth<=innerWidth+1")
        nojs.close()
        assert link_name_count >= 61, f"Copertura nomi link insufficiente: {link_name_count}"
        print(f"Nomi accessibili collegamenti: {link_name_count} verifiche")
        assert placeholder_count >= 40, f"Copertura segnaposto insufficiente: {placeholder_count}"
        print(f"Contrasto segnaposto: {placeholder_count} verifiche (normale >=6:1, alto contrasto >=10:1)")
        browser.close()
except Exception as e:
    errors.append(str(e))
finally:
    server.shutdown()
    server.server_close()
print(f"Browser: {ENGINE}; layout: {count}; errori: {len(errors)}")
print("\n".join(errors))
sys.exit(bool(errors))

