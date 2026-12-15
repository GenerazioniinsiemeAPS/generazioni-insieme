# R93.3 — Accessibilità avanzata Excellence

Baseline: run 91, commit bd0c180. 26 pagine, 54 stati axe, zero violazioni automatiche. Obiettivo progettuale WCAG 2.2 AA, da verificare, non certificato.

## Matrice di accettazione
| Area | Verifica prevista | Stato |
| --- | --- | --- |
| Tastiera | Tab e Shift+Tab, focus visibile, menu, Escape, skip link, assenza trappole | Da eseguire |
| Reflow | 320 CSS px, zoom 200% e 400%, spaziatura testo, contenuti non tagliati | Da eseguire |
| Leggibilità | Privacy, intervista, progettazione europea a scala nativa | Da eseguire |
| Contrasto | Testo, controlli, focus, modalità contrasto e colori forzati | Da eseguire |
| Stati dinamici | Ricerca vuota, risultati, errori, filtri, carosello, mappa e moduli | Da eseguire |
| Tecnologie assistive | Lettura titoli, landmark, nomi, annunci e ordine con screen reader reale | Da eseguire |
| Documenti | Inventario PDF, struttura, ordine lettura e alternative accessibili | Da eseguire |

Conservare suite esistente, non ridurre criteri; documentare esiti, evidenze, limitazioni e difetti per pagina. Test automatici non sostituiscono valutazione umana e tecnologie assistive. Non dichiarare conformità legale o certificazione prima delle verifiche. Nessuna modifica istituzionale, nessuna pubblicazione, nessun merge. Prima attività: inventario dei test esistenti e ampliamento controllato degli stati dinamici e tastiera.

## R93.3.1 — Estensione suite automatica
Aggiunti 52 stati per browser (26 pagine a 320/1440 CSS px): main unico, primo Tab sullo skip link, indicatore focus (proxy CSS), Tab/Shift+Tab, destinazione skip link e overflow documento con spaziatura testo (line-height 1.5, letter-spacing .12em, word-spacing .16em, margine paragrafi 2em). Aggiunti controlli role=status su ricerca, archivio, mappa e modulo e attivazione da tastiera di ricerca, avanti rassegna e marker mappa. Tutti i test precedenti, inclusi click, conservati. Controlli parziali relativi a WCAG 2.2 1.4.10, 1.4.12, 2.1.1, 2.4.1, 2.4.7 e 4.1.3. Restano clipping locale, zoom reale, focus non oscurato, percorso completo, screen reader, PDF e lettura manuale. Nessuna modifica produzione. Collaudo da eseguire; nessuna pubblicazione.

## R93.3.1.A — Focus skip link
Run 92 (49591403610), commit a982aa1: 104 layout per browser completati; tutti e tre si fermano al primo nuovo controllo focus su aprilia-si-racconta.html a 320 px. Audit axe positivo. Il CSS precedente aveva regole :focus-visible; causa esatta non dimostrata. Candidato: outline esplicito su .skip:focus, colori ad alto contrasto, posizione interna al viewport e modalità forced-colors. Il controllo richiede outline di almeno 3 px, rettangolo nel viewport, visibilità, opacità positiva e hit test centrale; registra geometria e stile in caso di errore, senza ignorarlo. Gli altri test restano invariati. Il test geometrico non sostituisce verifica visiva e contrasto manuale. Run 93 necessario; nessuna pubblicazione.

## R93.3.2.A — Consolidamento e candidato collaudo 94
Run 93 (49592550715), commit 6eb3e9f: successo confermato via API. Quattro artefatti presenti e non scaduti: indice-ricerca-excellence, audit-accessibilita-risorse, anteprime-premium-elite, indice-ricerca-candidato-html5. Contenuto degli ZIP non riesaminato in questa fase. Nuovi stati axe su tutte le pagine a partire da 390 px: contrasto attivo, raddoppio dei font calcolati, reflow 320 CSS px, stato combinato. Overflow documento e clipping orizzontale esplicito su elementi testuali sono controlli bloccanti; diagnostica con pagina e stato. Raddoppio CSS e viewport sono proxy, non zoom nativo al 200/400%; controlli manuali e colori forzati restano aperti. Inventario PDF con SHA256, pagine, testo estraibile, lingua, titolo, MarkInfo e StructTreeRoot; assenze registrate come criticità, non prova di conformità, errori di lettura bloccanti. Originale statutario invariato. Suite browser precedente conservata. Nessun merge, deployment o pubblicazione. Esecuzione del candidato da verificare nel collaudo 94.
