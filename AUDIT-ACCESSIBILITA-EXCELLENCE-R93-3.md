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
