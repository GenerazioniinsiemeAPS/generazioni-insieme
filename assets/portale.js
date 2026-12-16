"use strict";
(() => {
  const $ = (id) => document.getElementById(id);
  // Ricerca senza distinzione di maiuscole e accenti.
  const normalize = (s) =>
    String(s ?? "")
      .normalize("NFD")
      .replace(/[\u0300-\u036f]/g, "")
      .toLowerCase();
  const match = (row, q) => {
    const haystack = normalize(Object.values(row).join(" "));
    return normalize(q)
      .trim()
      .split(/\s+/)
      .filter(Boolean)
      .every((word) => haystack.includes(word));
  };
  async function data(path) {
    const r = await fetch(path, { credentials: "same-origin" });
    if (!r.ok) throw Error("Risorsa non disponibile");
    return r.json();
  }
  // Accetta solo percorsi relativi compatibili con il catalogo locale.
  function localPath(s) {
    return (
      typeof s === "string" &&
      /^(?:[a-z0-9-]+\/)*[a-z0-9][a-z0-9._-]*$/i.test(s) &&
      !s.split("/").includes("..")
    );
  }
  // Inserisce i dati come testo, non come markup HTML.
  function element(tag, text) {
    const n = document.createElement(tag);
    if (text) n.textContent = text;
    return n;
  }
  function card(row) {
    const a = element("article");
    a.className = "card";
    if (row.tipo === "foto" && localPath(row.percorso)) {
      const im = element("img");
      im.src = row.percorso;
      im.alt = row.descrizione || row.titolo;
      im.loading = "lazy";
      a.append(im);
    }
    a.append(element("h3", row.titolo), element("p", row.descrizione || ""));
    if (row.categoria || row.anno || row.territorio)
      a.append(element("p", [row.categoria, row.anno, row.territorio].filter(Boolean).join(" · ")));
    if (localPath(row.percorso)) {
      const l = element("a", "Consulta");
      l.href = row.percorso;
      l.setAttribute("aria-label", "Consulta: " + row.titolo + (/\.pdf$/i.test(row.percorso) ? " (PDF)" : ""));
      l.className = "btn secondary";
      a.append(l);
    }
    return a;
  }
  function emptyCatalog(box, query, rows) {
    const panel = element("div");
    panel.className = "catalog-empty";
    const noPhotos = box.dataset.catalogo === "foto" && !rows.some((x) => x.tipo === "foto");
    panel.append(
      element("h3", noPhotos ? "Archivio fotografico in preparazione" : "Nessun risultato"),
      element(
        "p",
        noPhotos
          ? "Le fotografie saranno disponibili dopo la verifica delle autorizzazioni alla pubblicazione."
          : query.trim()
            ? "Prova a modificare il filtro di ricerca."
            : "Nessun contenuto disponibile al momento.",
      ),
    );
    return panel;
  }
  // Filtra il catalogo per tipologia e aggiorna il conteggio dei risultati.
  const catalogBoxes = [...document.querySelectorAll("[data-catalogo]")];
  if (catalogBoxes.length)
    data("dati/catalogo-pubblico.json")
      .then((rows) => {
        const render = () => {
          let n = 0;
          for (const box of catalogBoxes) {
            const found = rows.filter(
              (x) => x.tipo === box.dataset.catalogo && match(x, $("catalogo-cerca").value),
            );
            n += found.length;
            box.replaceChildren(
              ...(found.length
                ? found.map(card)
                : [emptyCatalog(box, $("catalogo-cerca").value, rows)]),
            );
          }
          $("catalogo-stato").textContent = n + " contenuti";
        };
        $("catalogo-cerca").addEventListener("input", render);
        render();
      })
      .catch(() => ($("catalogo-stato").textContent = "Catalogo non disponibile. Riprova."));
  // Mantiene consultabile l’elenco anche quando mancano le coordinate.
  if ($("mappa-sedi"))
    Promise.all([data("dati/sedi.json"), data("dati/coordinate-sedi.json").catch(() => ({}))])
      .then(([rows, coords]) => {
        const render = () => {
          const found = rows.filter((x) => match(x, $("mappa-filtro").value));
          const points = [];
          let count = 0;
          $("mappa-sedi").replaceChildren(
            ...found.map((x) => {
              const a = card({
                titolo: x.citta + " — " + x.paese,
                descrizione: x.tipo + " · " + x.indirizzo + " · " + (x.nota || ""),
                percorso: "sedi.html",
              });
              a.id = "mappa-sede-" + x.id;
              a.tabIndex = -1;
              const aperta = x.stato === "aperta";
              const status = element("p", aperta ? "Sede aperta e confermata" : "Sede da validare");
              status.className = "world-seat-status";
              a.append(status);
              const l = element("a", "Apri mappa della sede");
              l.setAttribute("aria-label", "Apri mappa della sede: " + x.citta + " — " + x.paese);
              l.href =
                "https://www.openstreetmap.org/search?query=" +
                encodeURIComponent(x.indirizzo + " " + x.paese);
              const p = element("p");
              p.append(l);
              a.append(p);
              // Posiziona i marcatori soltanto con coordinate cittadine valide.
              const c = Object.hasOwn(coords, x.id) ? coords[x.id] : null;
              if (
                c &&
                Number.isFinite(c.lat) &&
                Number.isFinite(c.lon) &&
                Math.abs(c.lat) <= 90 &&
                Math.abs(c.lon) <= 180 &&
                c.precisione === "citta"
              ) {
                const b = element("button");
                b.type = "button";
                b.className =
                  "world-marker " + (aperta ? "world-marker-open" : "world-marker-pending");
                b.setAttribute(
                  "aria-label",
                  "Vai alla scheda di " +
                    x.citta +
                    " (posizione indicativa) — " +
                    (aperta ? "sede aperta" : "da validare"),
                );
                b.title = x.citta + " — " + (aperta ? "sede aperta" : "da validare");
                b.style.left = ((c.lon + 180) / 360) * 100 + "%";
                b.style.top = ((90 - c.lat) / 180) * 100 + "%";
                b.addEventListener("click", () => a.focus());
                points.push(b);
                count++;
              }
              return a;
            }),
          );
          $("mappa-punti").replaceChildren(...points);
          $("mappa-stato").textContent =
            found.length + " sedi nell’elenco · " + count + " città sulla mappa";
          if (!found.length)
            $("mappa-sedi").append(element("p", "Nessuna sede corrisponde alla ricerca."));
        };
        $("mappa-filtro").addEventListener("input", render);
        render();
      })
      .catch(() => {
        $("mappa-stato").textContent = "Dati non disponibili. Consulta l’elenco delle sedi.";
      });
  function category(p) {
    if (p === "bandi.html") return "bandi";
    if (["intervista.html", "sala-stampa.html"].includes(p)) return "notizie";
    if (["archivio.html", "trasparenza.html", "libri.html"].includes(p)) return "documenti";
    if (["sedi.html", "nel-mondo.html"].includes(p)) return "sedi";
    if (["attivita.html", "aprilia-si-racconta.html", "progettazione-europea.html"].includes(p))
      return "progetti";
    return "altro";
  }
  if ($("ricerca")) {
    let promise;
    const load = () =>
      (promise ??= (async () => {
        let partial = false;
        let available = 0;
        // Conserva i risultati disponibili anche se una fonte non risponde.
        async function recover(task, fallback, valid, count = true) {
          try {
            const value = await task();
            if (!valid(value)) throw Error("Formato non valido");
            if (count) available++;
            return value;
          } catch {
            partial = true;
            return fallback;
          }
        }
        const rowsValid = (rows) =>
          Array.isArray(rows) && rows.every((x) => x && typeof x === "object" && !Array.isArray(x));
        const [paths, catalog, bandi, manuali] = await Promise.all([
          recover(
            () => data("dati/indice-pagine.json"),
            [],
            (x) => Array.isArray(x) && x.length > 0 && new Set(x).size === x.length && x.every((p) => typeof p === "string" && /^[a-z0-9][a-z0-9-]*\.html$/.test(p) && !["redazione.html", "modulistica.html", "cerca.html"].includes(p)),
            false,
          ),
          recover(() => data("dati/catalogo-pubblico.json"), [], rowsValid),
          recover(
            () => data("dati/bandi.json"),
            { segnalazioni: [], archivio: [] },
            (x) => x && rowsValid(x.segnalazioni) && rowsValid(x.archivio),
          ),
          recover(() => data("dati/bandi-manuali.json"), [], rowsValid),
        ]);
        // Validate static rows against the authorized public page list.
        let staticRows = null;
        if (paths.length) {
          try {
            const index = await data("dati/indice-ricerca.json");
            if (!Array.isArray(index) || index.length !== paths.length || !index.every((row, i) =>
              row && Object.keys(row).length === 5 && row.percorso === paths[i] &&
              row.tipo === category(paths[i]) && ["titolo", "descrizione", "testo"].every((key) => typeof row[key] === "string")
            )) throw Error("Indice non valido");
            staticRows = index;
            available++;
          } catch { /* Ripristina la lettura delle pagine originali. */ }
        }
        const list = staticRows ?? await Promise.all(
          paths.map((p) =>
            recover(
              async () => {
                const r = await fetch(p);
                if (!r.ok) throw Error(p);
                const doc = new DOMParser().parseFromString(await r.text(), "text/html");
                return {
                  titolo: doc.querySelector("h1")?.textContent || p,
                  descrizione: doc.querySelector('meta[name="description"]')?.content || "",
                  testo: doc.querySelector("main")?.textContent || "",
                  tipo: category(p),
                  percorso: p,
                };
              },
              null,
              (x) => x !== null,
            ),
          ),
        );
        if (!available) throw Error("Indice non disponibile");
        return {
          partial,
          rows: [
            ...catalog,
            ...[...new Map([...bandi.segnalazioni, ...manuali].map((x) => [x.url, x])).values()].map(
              (x) => ({
                titolo: x.titolo,
                descrizione: "Segnalazione da verificare · " + x.fonte,
                tipo: "bandi",
                percorso: "bandi.html",
              }),
            ),
            ...bandi.archivio.map((x) => ({
              titolo: x.titolo,
              descrizione: "Archivio · " + x.stato + " · " + x.scadenza + " · " + x.nota,
              tipo: "bandi",
              percorso: "bandi.html",
            })),
            ...list.filter(Boolean),
          ],
        };
      })());
    // Ignora le risposte asincrone appartenenti a una ricerca precedente.
    let seq = 0;
    const search = async () => {
      const id = ++seq;
      $("ricerca-stato").textContent = "Ricerca in corso…";
      try {
        const { rows, partial } = await load();
        if (id !== seq) return;
        // Le ricerche successive riprovano le risorse mancanti.
        if (partial) promise = null;
        const q = $("ricerca").value,
          t = $("ricerca-tipo").value;
        const found = rows.filter((x) => (!t || x.tipo === t) && match(x, q));
        $("ricerca-risultati").replaceChildren(...found.map(card));
        $("ricerca-stato").textContent =
          found.length + " risultati" +
          (partial ? " · Ricerca parziale: alcune risorse non disponibili. Riprova." : "");
      } catch {
        if (id !== seq) return;
        promise = null;
        $("ricerca-risultati").replaceChildren();
        $("ricerca-stato").textContent = "Indice non disponibile. Riprova.";
      }
    };
    $("ricerca-avvia").addEventListener("click", search);
    $("ricerca-tipo").addEventListener("change", search);
    $("ricerca").addEventListener("keydown", (ev) => {
      if (ev.key === "Enter") search();
    });
  }
})();
