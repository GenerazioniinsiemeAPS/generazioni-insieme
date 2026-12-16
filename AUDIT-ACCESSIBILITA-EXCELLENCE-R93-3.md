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

## R93.3.3 — Consuntivo 94 e candidato 95 (15 dicembre 2026)
Run 94 (49594526412), commit 1af631f6e1b0b6c27f652c42fef20159e8879d18: quattro job riusciti. Artefatto audit 16905943738 scaricato e analizzato: 158 stati, zero violazioni axe, zero budget superati, zero errori; 312 layout (104 per Chromium, Firefox, WebKit), 156 stati tastiera/spaziatura (52 per browser). 52 segnalazioni incomplete color-contrast, nei due stati di ingrandimento per ciascuna delle 26 pagine: sfondo non determinabile per parziale occlusione del marchio. Non classificare come difetti di contrasto confermati né ignorarle. Candidato CSS: minimi flessibili e ritorno a capo marchio/controlli; test geometrico indipendente su frammenti di testo e hit test, conservando axe e registrando esiti. Esito da verificare in run 95, nessuna deroga. Il test geometrico è un proxy e non sostituisce contrasto e zoom reali.

PDF: 15 pagine, non cifrato, 0 pagine con testo estraibile, lingua/titolo assenti, MarkInfo e StructTreeRoot assenti. SHA256 77270327212dbf3593af54a90a81e4033d180af90666a67b2f2c2894a20ad2ec. Aggiunto controllo bloccante dell'impronta originale. Nessuna riscrittura del PDF, nessun testo statutario inventato. Protocollo versione accessibile: acquisire copia esatta originale e verificare impronta; produrre trascrizione/OCR locale come bozza non pubblica, conservando numerazione, articoli, punteggiatura e allegati; confronto visivo pagina per pagina da due revisori, registrando incertezze senza indovinare; approvazione associativa prima di collegarla; generare HTML semantico italiano e, se necessario, PDF taggato con ordine lettura e metadati; test screen reader, contrasto, navigazione e fedeltà. Solo dopo approvazione aggiungere collegamento distinto all'originale. Nessuna trascrizione validata disponibile in questa fase. Nessuna modifica istituzionale, merge o deployment. Run 95 da avviare manualmente.

## R93.3.4 — Consolidamento 95 e candidato 96 (16 dicembre 2026)

Run 95 (49596291404), commit c7cb2cd, quattro job riusciti. Scaricati tutti e quattro gli ZIP: impronte SHA256 coincidenti con i digest dell'API GitHub, CRC verificati. L'audit contiene 26 pagine / 158 stati, zero violazioni axe, zero segnalazioni incomplete, zero errori e zero budget superati; tutte le 104 verifiche geometriche del marchio positive. I due indici contengono 23 percorsi distinti e JSON byte per byte identico (SHA256 31b3ee1a7bfee5489924da1f4288e76449baf1be1473965b2e177a8905e4deb1); le 52 anteprime PNG sono decodificabili. Non implica revisione visiva di ciascuna anteprima o conformità completa.

Originale statutario acquisito dal ramo Excellence: 8.188.725 byte, 15 pagine, SHA256 77270327212dbf3593af54a90a81e4033d180af90666a67b2f2c2894a20ad2ec coincidente con il PDF del run 95. Eseguito lo script locale con OCR italiano: tutte le 15 pagine producono testo, 55.487 caratteri complessivi, nessuna approvata. Bozza privata fuori dal repository, HTML con indice per pagina, file di testo separati e registro per due revisori. Nessun testo OCR o PDF aggiuntivo caricato nel repository. Verificata struttura minima HTML (lingua, main, titoli, ancore delle 15 pagine) e impronta originale dopo OCR. Non verificata fedeltà: non usare come testo ufficiale.

Candidato 96: aggiunto controllo Chromium in modalità colori forzati a 320/1440 CSS px, verifica attivazione emulazione, primo Tab sullo skip link, outline esplicito, visibilità geometrica/hit test, reflow documento e destinazione Enter. Report separato colori-forzati.json nell'artefatto audit esistente, matrice incompleta bloccante. Nessun controllo ridotto. Sintassi Python e lettura YAML verificate localmente; il browser locale non era eseguibile, quindi l'esito della nuova prova resta da confermare in GitHub Actions.

### Verifiche complementari da chiudere prima della pubblicazione
| Area | Procedura | Evidenza richiesta |
| --- | --- | --- |
| Focus e colori forzati | Windows High Contrast reale, Tab/Shift+Tab, menu, modali, ricerca; controllare focus non oscurato e indicatori | Pagina, controllo, screenshot, browser, esito |
| Zoom reale e spaziatura | Zoom 200/400% in browser desktop, testo/spaziatura personalizzati; verificare assenza di contenuti o comandi non raggiungibili | Browser, viewport iniziale, zoom, difetti |
| Contrasto | Misurare testo, componenti e stati focus/hover ove necessario; non basarsi soltanto su axe | Coppia colori, rapporto, criterio, schermata |
| Tecnologie assistive | NVDA/Firefox o Chrome e VoiceOver/Safari, titoli, landmark, navigazione, aggiornamenti ricerca e status dei componenti | Versioni, azioni, annunci reali |
| Documento | Due revisori confrontano le 15 pagine OCR con il PDF originale, registrano divergenze, firme/timbri, numerazione, allegati e dubbi, poi approvazione associativa; test HTML accessibile | Registro per pagina e approvazione, prova con lettore di schermo |
| Pubblicazione | Solo dopo esiti e autorizzazione esplicita | Nessun merge, nessun deploy in questa fase |

Avviare manualmente il workflow Qualità sito sul ramo sviluppo/r93-premium-elite-excellence; verificare tutti i job e i quattro artefatti, incluso il nuovo rapporto. Non rieseguire semplicemente il run 95, che punta al commit precedente.


## R93.3.5 — Consuntivo collaudo 96 (16 dicembre 2026)

Collaudo n. 96, run [49841190578](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/49841190578), commit `8931de635add36d186999c4c7f4d577930c6059e`, ramo `sviluppo/r93-premium-elite-excellence`: conclusione **success**, quattro job completati con successo (verifica Chromium, audit, Firefox, WebKit). Confermati dai log 52 stati tastiera/spaziatura per ciascun browser (156 complessivi). Il passo colori forzati ha esito positivo.

### Evidenze riesaminate
Tutti e quattro gli ZIP sono stati scaricati; SHA256 coincidenti con i digest dell'API GitHub, controllo CRC senza errori.
| Artefatto | ID | Esito |
| --- | --- | --- |
| audit-accessibilita-risorse | 17020217307 | Tre JSON leggibili, esiti dettagliati sotto |
| anteprime-premium-elite | 17020960374 | 52 PNG decodificati; non equivale a revisione visiva |
| indice-ricerca-candidato-html5 | 17020746227 | JSON leggibile, 23 voci |
| indice-ricerca-excellence | 17018194745 | JSON identico byte per byte al candidato, SHA256 31b3ee1a7bfee5489924da1f4288e76449baf1be1473965b2e177a8905e4deb1 |

- Audit axe-core 4.14.1: 26 pagine, 158 stati, zero violazioni, zero segnalazioni incomplete, zero errori e zero superamenti del budget.
- Colori forzati: 52/52 stati positivi, 26 pagine a 320 e 1440 CSS px, zero errori; emulazione Chromium, non prova Windows High Contrast reale né certificazione.
- Statuto: 15 pagine senza testo estraibile, lingua/titolo assenti, MarkInfo/StructTreeRoot assenti; SHA256 originale confermato. Nessuna modifica al PDF.
- Artefatti disponibili secondo API fino al 23 dicembre 2026.

### Gate R93.3.5 — completamento manuale prima di qualsiasi rilascio
| Controllo | Stato | Condizione di chiusura |
| --- | --- | --- |
| Collaudo automatico 96 | Superato sul commit indicato | Nessun nuovo test necessario per questa sola annotazione documentale |
| Fedeltà statuto OCR | Aperto, 0/15 pagine approvate nell'ultimo registro | Due revisori, confronto con originale e approvazione associativa |
| Zoom reale e spaziatura | Aperto | Evidenza manuale per pagine, viewport, zoom e difetti |
| Contrasto e focus non oscurato | Aperto | Misure e verifica visiva, anche con Windows High Contrast |
| Screen reader | Aperto | Evidenze NVDA e VoiceOver con versioni, annunci e percorsi |
| Pubblicazione | Non autorizzata | Chiudere le verifiche e ottenere autorizzazione esplicita |

Prossima priorità: revisione documentale delle 15 pagine dello statuto e raccolta delle evidenze manuali nella matrice della fase R93.3.4. Non confondere OCR con testo statutario autentico. Nessuna modifica funzionale, nessun merge, nessun deployment; il collaudo 96 si riferisce al commit precedente a questa annotazione.
