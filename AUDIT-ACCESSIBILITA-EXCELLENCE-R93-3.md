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

## R93.3.6 — Gate documentale e candidato collaudo 97 (16 dicembre 2026)

Confermato via API il successo del run 96 sul commit `8931de635add36d186999c4c7f4d577930c6059e`. La revisione OCR resta aperta: nessuna nuova pagina approvata. Il registro privato non viene caricato sul repository pubblico. Il nuovo script `scripts/verifica-revisione-statuto.py` verifica l'originale e il registro privato, richiedendo 15 testi non vuoti, due identificativi distinti di revisori per pagina, data, esito e impronta SHA256 di ciascun testo corretto, assenza di incertezze e approvazione associativa riferita al manifest delle 15 impronte. Non verifica veridicità di identità, correttezza linguistica, firme o fedeltà effettiva: resta indispensabile il confronto umano.

### Procedura privata
1. Conservare il PDF originale invariato; riprendere la cartella locale di OCR prodotta con `scripts/prepara-trascrizione-statuto.py`. Non inserire testi, dati personali o evidenze private nel repository.
2. Correggere `pagina-01.txt` fino a `pagina-15.txt` confrontandole con le corrispondenti scansioni, senza ipotizzare le parti illeggibili. Registrare i dubbi nel campo `incertezze`. I due revisori devono controllare indipendentemente i testi finali, compresi titoli, articoli, numerazione, firme e timbri pertinenti.
3. Per ogni riga di `revisione.json`, compilare `revisore_1` e `revisore_2` con oggetti contenenti `id` (identificativo privato distinto), `data` (AAAA-MM-GG), `esito` (verificata), `sha256_testo` (impronta dei byte del testo finale). Solo dopo il confronto effettivo e la risoluzione di tutti i dubbi impostare `approvata` a true e `incertezze` a lista vuota; aggiornare l'impronta e ripetere entrambe le revisioni dopo qualsiasi modifica.
4. Registrare l'effettiva deliberazione associativa in `approvazione_associativa` con `esito: approvata`, `riferimento`, `data` e `sha256_manifest_testi`. Il manifest si calcola concatenando, in ordine crescente, le righe `n:sha256(testobytes)\n` (n da 1 a 15 senza zeri iniziali) e applicando SHA256 al risultato UTF-8. Non compilare campi fittizi.
5. Eseguire `python scripts/verifica-revisione-statuto.py /percorso/privato/trascrizione`. Codice 1: non procedere. Codice 0: sola completezza del registro, non autorizzazione di rilascio. Rigenerare e revisionare l'HTML semantico dai testi approvati, verificarne la fedeltà e accessibilità e controllare i dati personali prima di un eventuale collegamento.

### Matrice evidenze manuali (da compilare, nessun esito presunto)
| ID | Prova | Evidenza minima | Stato |
| --- | --- | --- | --- |
| M01 | Navigazione tastiera a 320/1440 CSS px, Tab/Shift+Tab, Escape, menu e skip link | Controllo, pagina, ordine, focus visibile e non oscurato | Aperto |
| M02 | Zoom nativo 200% e 400% e spaziatura del testo | Browser/versione, viewport iniziale, zoom, contenuto accessibile, screenshot | Aperto |
| M03 | Contrasto testuale, componenti interattivi e indicatori di focus | Colori misurati, rapporto, criterio applicabile, stato | Aperto |
| M04 | Windows High Contrast reale | Sistema/versione, schema colori, controlli raggiungibili e focus | Aperto |
| M05 | NVDA e VoiceOver reali | Versioni, pagine, percorso, titoli/landmark e annunci dinamici osservati | Aperto |
| M06 | Statuto: 15 pagine confrontate e approvazione associativa | Registro privato completo, risultato gate e approvazione effettiva | Aperto |
| M07 | HTML statutario dopo approvazione | Confronto finale con testo, semantica, tastiera, contrasto e screen reader | Aperto |

Prove locali del nuovo gate: 9/9 test sintetici riusciti, sintassi Python verificata. Copertura: registro completo sintetico, revisore duplicato, testo modificato, pagina duplicata, incertezza aperta, approvazione mancante, originale alterato, testo assente e bozza non approvata. Aggiunto il test sintetico alla suite Qualità sito; nessun dato OCR nella CI. Nessun cambiamento alle pagine, al PDF o ai criteri automatici esistenti. Collaudo 97 da eseguire sul nuovo commit del ramo Excellence; verificare i quattro job e artefatti. Restano necessari i controlli manuali, non è consentita alcuna pubblicazione o merge.


## R93.3.7 — Consuntivo collaudo 97 e passaggio ai controlli manuali (16 dicembre 2026)

Collaudo n. 97, run [49873279048](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/49873279048), commit `143f3f71400d6d2007dd5e161d318c80b611db94`: esito **success** (19:33–19:40 CET, 7m 16s). Verificati via API e log tutti i quattro job (Chromium, audit, Firefox, WebKit) e il nuovo passo sintetico del gate statutario: **9/9 test superati**. Questo risultato non implica approvazione umana dello statuto.

### Evidenze riesaminate
Tutti i quattro ZIP sono stati scaricati; SHA256 confrontati con i digest dell'API GitHub, tutti coincidenti; verifica CRC senza errori.
| Artefatto | ID | Esito |
| --- | --- | --- |
| anteprime-premium-elite | 17035838729 | 52 PNG decodificabili; non revisione visiva integrale |
| audit-accessibilita-risorse | 17035756780 | 3 JSON letti e verificati |
| indice-ricerca-excellence | 17035588093 | 23 voci, JSON identico al candidato |
| indice-ricerca-candidato-html5 | 17033788605 | 23 voci, SHA256 JSON `31b3ee1a7bfee5489924da1f4288e76449baf1be1473965b2e177a8905e4deb1` |

- Audit axe-core 4.14.1: 26 pagine / 158 stati, zero violazioni, zero segnalazioni incomplete, zero superamenti budget e zero errori; geometria marchio 104/104.
- Compatibilità: 104 layout e 52 stati tastiera/spaziatura per browser (312 layout, 156 stati complessivi, zero errori).
- Colori forzati Chromium: 52/52 esiti positivi, zero errori.
- PDF originale: 15 pagine senza testo estraibile, lingua/titolo assenti, non taggato; impronta SHA256 `77270327212dbf3593af54a90a81e4033d180af90666a67b2f2c2894a20ad2ec` confermata, originale invariato.
- Artefatti non scaduti al controllo, scadenza prevista 23 dicembre 2026.

### Passaggio operativo
Non avviare un nuovo collaudo solamente per questo aggiornamento documentale. Verifiche M01–M07 della R93.3.6 ancora aperte. Priorità: (1) riprendere la trascrizione privata e sottoporla ai due revisori, senza pubblicare OCR o informazioni personali; (2) eseguire le prove manuali su un'anteprima locale del commit collaudato, iniziando da tastiera e zoom in browser reale, poi contrasto/Windows High Contrast e lettori di schermo. Registrare per ogni prova data, commit, pagina, ambiente, operazioni, risultato, difetto eventuale ed evidenza privata. Non usare il sito pubblico su una revisione differente come prova del candidato. (3) Solo con evidenze positive, approvazione associativa e HTML statutario validato, preparare il successivo candidato tecnico e il relativo collaudo.

Questa annotazione non modifica pagine, PDF, workflow, sicurezza o configurazione di produzione. Non dichiara conformità WCAG 2.2 AA integrale; nessun merge, nessun deployment o pubblicazione autorizzata.


## R93.3.8 — Anteprima locale vincolata al collaudo 97 e pre-verifica visiva (16 dicembre 2026)

Esaminate composizioni della parte iniziale delle 52 schermate del run 97 (26 pagine a 390 e 1440 px): marchio, barra di navigazione, comandi leggibilità e titoli coerenti; nessuna evidente sovrapposizione in queste porzioni. Non sono state esaminate a scala nativa tutte le sezioni lunghe, né stati dinamici o focus. Non chiude M01–M05.

### Strumento locale per prove manuali
Il candidato 97 ha `indicizzabile: true`, quindi il generatore di pacchetti anteprima protetta non lo esporta (correttamente). Non ridurre tale protezione. Aggiunto `scripts/avvia-collaudo-locale.py` indipendente dalla CI: serve in sola lettura 55 risorse allowlist del commit `143f3f71400d6d2007dd5e161d318c80b611db94`, con controllo delle impronte Git blob; verifica aggiuntiva SHA256 del PDF originale, blocco prima dell'avvio se un file manca o differisce. Serve solo su 127.0.0.1:8765; nessuna directory list, file interni, script operativi o dati non autorizzati; risposte noindex/no-store e robots locale Disallow. Il server non è un hosting di produzione. Non modificare la configurazione originale.

Prove locali: 3/3 test sintetici (`scripts/test-collaudo-locale.py` su Linux) con casi positivi e negativi: integrità, file alterato o assente, symlink, GET/HEAD, JSON, robots, header noindex, esclusione percorsi interni e traversal, rifiuto Host non locale e POST. Confrontati con il tree del commit i byte dei 38 file testuali acquisiti via GitHub API: tutte le impronte coincidono; nessun riferimento locale diretto src/href/poster mancante nei file HTML. Restano da verificare end-to-end le 55 risorse estratte in un unico pacchetto, il comportamento browser sul server e le tecnologie assistive reali. Nessun test automatico sostituito.

Procedura Windows: scaricare ZIP del nuovo commit R93.3.8 (solo ramo Excellence), estrarre in una cartella privata, aprire PowerShell nella cartella estratta (quella con index.html). Se Python 3 è già presente, eseguire:
```powershell
py -3 scripts\avvia-collaudo-locale.py . --verifica
py -3 scripts\avvia-collaudo-locale.py .
```
Aprire http://127.0.0.1:8765/; Ctrl+C per arresto. Non esporre in rete, non inviare email, non usare dati personali reali o seguire i link esterni durante il test. Le prove M01 e M02 iniziano su Home, Cerca, Scrivici, Privacy, Trasparenza e Progettazione europea, poi si estendono a tutte le pagine. Per M03–M05 registrare misure e versioni effettive secondo matrice precedente; nessun esito presunto.

### Osservazione editoriale bloccante prima del rilascio
La pagina `intervista.html` del candidato mostra un avviso esplicito che chiede verifica della versione definitiva, data e autorizzazione dell'interessato; nel contempo contiene il testo e il ritratto, meta robots index,follow e una voce nel catalogo pubblico. È un rischio di pubblicazione di contenuti ancora da confermare, indipendente dal collaudo WCAG. Richiedere conferma associativa documentata oppure concordare un candidato che sostituisca la bozza con una pagina neutra e aggiorni i percorsi/indice; non presumere consenso. Nessuna modifica editoriale in questa fase.

Statuto: rispetto al run 97 nessuna approvazione umana aggiuntiva, bozza OCR da recuperare in sede privata e verificare da due revisori. M01–M07 aperti. Il collaudo 97 resta baseline per il sito; non richiedere run 98 solo per questo strumento esterno al runtime. Nessun merge, pubblicazione o modifica alle pagine.


## R93.3.9 — Sospensione editoriale dell’intervista e generatore HTML statutario privato (16 dicembre 2026)

Decisione espressa dall'utente: sostituire temporaneamente l'intervista con una pagina neutra, preservando la versione nella cronologia Git. Candidato sul solo ramo Excellence: `intervista.html` mantiene l'URL ma mostra lo stato di aggiornamento, senza testo, ritratto o attribuzione della bozza; metadati title/description/OG neutralizzati. Rimossa la scheda dal catalogo (2 schede residue), aggiornata l'alternativa noscript di sala stampa e rigenerate le sole due righe interessate dell'indice (23 pagine); mantenuti navigazione, URL e sitemap. Rimossa dall'albero corrente la risorsa dedicata `assets/presidente.png` senza riferimenti nelle pagine; immagini istituzionali distinte non modificate. La versione precedente resta nel commit `78a59c7997248a432584a527aadf0d8d93806b5d` e nella cronologia: non si tratta di cancellazione retroattiva di contenuti Git o da eventuali altre copie. Gate editoriale temporaneo aggiunto alla CI; prova browser aggiornata per confermare assenza della scheda e dei risultati della vecchia bozza, visibilità pagina neutra e collegamento alla sala stampa. Non ripristinare la bozza senza autorizzazione documentata.

Statuto: aggiunto `scripts/genera-html-statuto.py`, che richiede il registro privato completo, ricontrolla originale, testi e impronte con snapshot temporaneo, non sovrascrive un candidato esistente e produce esclusivamente nella cartella privata `statuto-candidato.html` con indice di 15 pagine, lingua italiana, testo escapato e impronte. Non deduce titoli/articoli o integra lacune. La normalizzazione CRLF/CR a LF è dichiarata; i paragrafi seguono le separazioni dei testi revisionati. Il candidato deve essere revisionato semanticamente e con lettore di schermo prima di trasferirlo nel sito. Nessun dato OCR nella CI o nell'albero del repository. Nessuna nuova approvazione umana: M06/M07 restano aperti.

Verifiche locali: 9/9 test gate preesistenti, 5/5 nuovi test HTML privato, 4/4 test editoriali sintetici (18 complessivi), sintassi Python e lettura YAML positive. Indice verificato con parser DOM lxml: 23/23 righe coerenti; confronto con indice HTML5 del run 97 prima delle modifiche coincidente su tutte le 23 righe, solo due aggiornate. Il parser ufficiale html5lib, serializzatore BeautifulSoup e browser non disponibili per verifica completa locale in questa sessione: affidati al collaudo 98, preservando tutte le prove esistenti eccetto l'aspettativa sul contenuto volutamente sospeso. Il server locale R93.3.8 rimane vincolato esclusivamente allo ZIP del commit 97 (non a questo nuovo candidato); dopo run 98 predisporre nuova impronta e anteprima per M01–M05. Nessun esito manuale presunto.

Avviare manualmente il **collaudo 98** sul nuovo commit del ramo `sviluppo/r93-premium-elite-excellence` tramite Qualità sito, senza pubblicazione. Verificare tutti i job, i quattro artefatti, le nuove prove e l'assenza del contenuto editoriale sospeso. Nessuna modifica allo statuto PDF, nessun merge, deployment o cambiamento del ramo main.


## R93.4.0 — Consolidamento collaudo 98 e anteprima locale aggiornata (16 dicembre 2026)

Collaudo n. 98, run [49877275781](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/49877275781), commit `9d5a2c52c2af20d407946ba656878a98a33b1b3d`: **success**, 19:52:48–19:55:57 CET (3m 9s). Tutti i quattro job confermati; 9 test gate statutario, 5 test generatore HTML privato e 4 test editoriali superati nella CI. Generatori e serializzazione senza differenze, indice HTML5 ufficiale coerente. Catalogo: 2 schede; indice: 23 pagine. Nuove prove browser per pagina neutra, assenza della scheda e dei risultati della vecchia bozza riuscite su Chromium, Firefox e WebKit.

### Evidenze
Tutti gli ZIP scaricati e verificati: SHA256 coincidenti con digest API, CRC validi.
| Artefatto | ID | Esito |
| --- | --- | --- |
| indice-ricerca-excellence | 17038030148 | 23 voci, JSON SHA256 `76ff2de6e1dc9677f896d7d97fae2ca4778caae3f013673576e7584ede554219` |
| indice-ricerca-candidato-html5 | 17037225982 | JSON identico byte per byte |
| audit-accessibilita-risorse | 17037071481 | Tre JSON letti |
| anteprime-premium-elite | 17036892706 | 52 PNG decodificabili; esaminate per intero le due schermate della pagina intervista |

158 stati / 26 pagine: zero violazioni axe, zero segnalazioni incomplete, zero errori e zero budget superati; 104/104 verifiche geometriche marchio. 312 layout e 156 stati tastiera/spaziatura complessivi, zero errori. Colori forzati Chromium 52/52. Statuto originale: 15 pagine, senza testo estraibile, non taggato, impronta SHA256 `77270327212dbf3593af54a90a81e4033d180af90666a67b2f2c2894a20ad2ec` confermata. Artefatti disponibili fino al 23 dicembre 2026. Non si tratta di certificazione WCAG.

Intervista: nelle due anteprime, la pagina neutra è leggibile e presenta titoli, avviso e collegamento alla sala stampa, senza testo o ritratto della bozza. Confermato nuovo indice con titolo neutro. Rimane il blocco editoriale temporaneo; nessuna autorizzazione di ripristino presunta.

### Anteprima locale e prove manuali
Aggiornato il manifest del server locale alle 54 risorse del commit 98 (quattro impronte aggiornate e ritratto dedicato escluso). Nessun cambiamento runtime del portale; 3/3 test sintetici del server nuovamente superati. Non è stato eseguito il server con tutte le 54 risorse reali in questa sessione.

Per eseguire M01–M05 su Windows, scaricare ZIP di questo aggiornamento del ramo Excellence, estrarre in una cartella privata, aprire PowerShell nella cartella estratta con index.html ed eseguire `py -3 scripts\avvia-collaudo-locale.py . --verifica`, poi `py -3 scripts\avvia-collaudo-locale.py .` (Python 3 necessario). Aprire http://127.0.0.1:8765/ e non esporre in rete. Il controllo deve confermare 54 risorse e commit 9d5a2c5 prima di avviare le prove. Registrare per ogni verifica pagina, versione browser/sistema, zoom, sequenza di azioni e screenshot. Non inserire dati personali reali o inviare email.

Prima sequenza: Home → Tab (skip link visibile) → Invio (contenuto), menu/Shift+Tab/Escape, ricerca senza risultati, poi zoom nativo 200% e 400% su Home, Cerca, Privacy, Trasparenza, Scrivici e Progettazione europea, estendendo alle altre pagine. Verificare assenza di contenuti tagliati o focus oscurato, non chiudere l'esito senza evidenza. Proseguire con misure di contrasto, Windows High Contrast, NVDA e VoiceOver secondo M03–M05.

M06/M07: recuperare privatamente la bozza OCR della R93.3.4; nessuna pagina approvata in più. Dopo doppio confronto umano e approvazione associativa, eseguire il gate e il generatore HTML privato; verificare il candidato con lettori di schermo e fedeltà prima di ogni collegamento pubblico. Se la bozza non è disponibile, rigenerarla dall'originale verificato con lo script già predisposto; non caricarla nel repository pubblico.

Non avviare collaudo 99 solo per annotazione e aggiornamento manifest. Proseguire dopo le evidenze manuali e la gestione statutaria; nessun merge, deployment, modifica al ramo main o pubblicazione.


## R93.4.1 — Verifica indipendente dell'archivio integrale (16 dicembre 2026)

Scaricato lo ZIP GitHub del commit `3f7bd189224ca1a3ddd106007b053c12708d1731` (13.149.995 byte; 126 file). Verifica indipendente sul contenuto estratto dall'archivio: hash Git blob SHA-1 calcolato su ciascuna delle 54 risorse elencate nel manifest del server locale, **54/54 coincidenti, zero discrepanze**. Verificata anche l'impronta Git del server locale stesso (`1fccb5348596aaa4a149da1fe4cce89981146d87`). Confermata l'assenza del ritratto dedicato `assets/presidente.png` nell'albero del candidato; nessuna modifica alle altre immagini istituzionali.

Statuto PDF originale effettivamente estratto: 8.188.725 byte, SHA256 `77270327212dbf3593af54a90a81e4033d180af90666a67b2f2c2894a20ad2ec`, coincidente con il collaudo 98. Nessun testo OCR o candidato HTML aggiunto al repository. Integrità documentale verificata, non approvazione della trascrizione.

Limite della sessione: l'archivio scaricato nell'ambiente browser non è accessibile all'ambiente di esecuzione Python; non è stato possibile avviare il server reale del candidato né eseguire le prove manuali su di esso. Il controllo indipendente delle 54 impronte non sostituisce il comando `--verifica` e la prova interattiva locale. M01–M05 restano aperti; M06–M07 restano aperti in attesa di doppio confronto umano, approvazione associativa e verifica semantica del candidato HTML privato.

Anteprima verificata: [ZIP del commit 3f7bd18](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/archive/3f7bd189224ca1a3ddd106007b053c12708d1731.zip). Il codice e l'archivio del portale non sono stati modificati da questa annotazione. Non richiedere un nuovo run per il solo aggiornamento documentale. Collaudo 99 subordinato a interventi sostanziali o a nuove evidenze da integrare nelle prove. Nessun merge, deployment, modifica al ramo main o pubblicazione.


## R93.4.2 — Contrasto mirato e rinforzo dei segnaposto (16 dicembre 2026)

Campionamento indipendente delle anteprime PNG originali del collaudo 98 a 390 px: Home, Cerca, Privacy, Trasparenza, Scrivici, Progettazione europea, Interviste e contributi. Per le regioni a sfondo uniforme sono state identificate coppie RGB di primo piano/sfondo non antialias, comparate anche con il CSS; rapporti calcolati dalla luminanza relativa sRGB. Riferimento: [WCAG 2.2, 1.4.3](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) e [1.4.11](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html). Non è un audit completo di M03: non si deducono misure su gradienti, stati dinamici o altre pagine dal campione.

| Campione (run 98) | Primo piano / sfondo | Rapporto |
| --- | --- | --- |
| Home, occhiello hero | #f9d6a5 / #203d2d | 8,60:1 |
| Home, titolo hero | #ffffff / #203d2d | 11,89:1 |
| Home, testo hero | #f6eadb / #203d2d | 10,02:1 |
| Home e Cerca, CTA | #ffffff / #a94510 | 5,92:1 |
| Cerca e Scrivici, segnaposto browser | #757575 / #ffffff | 4,61:1 |
| Cerca e Scrivici, bordo campi su bianco | #748579 / #ffffff | 3,91:1 |
| Cerca, bordo su crema | #748579 / #fcf7ed | 3,66:1 |
| Cerca, etichetta su crema | #263d31 / #fcf7ed | 10,96:1 |
| Cerca, nota | #52645a / #fcf7ed | 5,91:1 |
| Privacy, testo evidenziato nell'avviso | #a94d1a / #fff4e7 | 5,14:1 |
| Privacy, testo evidenziato su crema | #a94d1a / #fcf7ed | 5,23:1 |
| Privacy e Interviste, lead | #52645a / #e5ede3 | 5,27:1 |
| Trasparenza e Progettazione europea, lead | #52645a / #ffffff | 6,31:1 |
| Trasparenza, dati RUNTS e avviso progetto | #263d31 / #e5ede3 | 9,78:1 |
| Scrivici, etichetta | #263d31 / #ffffff | 11,70:1 |
| Progettazione europea, avviso bozza | #75420e / #f9e5c8 | 6,72:1 |
| Interviste, occhiello | #a94510 / #e5ede3 | 4,95:1 |
| Interviste, footer | #ffffff / #233c2e | 11,95:1 |

Segnaposto: sul campione Chromium 98 il testo risulta sopra la soglia 4,5:1 ma con margine ridotto, e il colore predefinito può variare con il motore. Introdotto colore esplicito `var(--muted)` e opacità 1 per input e textarea con segnaposto, senza modificare etichette, contenuti, dati o comportamento dei moduli. Su sfondo bianco contrasto atteso 6,31:1 in modalità normale (#52645a) e 11,89:1 in modalità alto contrasto (#203d2d); in colori forzati usato `FieldText` della palette di sistema, senza disattivare la gestione nativa.

Aggiunto a `scripts/verifica-browser.py` controllo dei colori effettivamente calcolati, del rapporto e dell'opacità del segnaposto ai quattro viewport già previsti, modalità normale e alto contrasto, ripristinando lo stato iniziale. Copertura attesa: 5 campi (Archivio, Cerca, Nel mondo, Sala stampa, Scrivici) × 4 viewport × 2 modalità = 40 verifiche per motore, 120 complessive in Chromium/Firefox/WebKit. Soglie interne più severe: 6:1 e 10:1; fallimento esplicito per copertura insufficiente. Preservate le verifiche preesistenti. Sintassi Python/JS e cinque verifiche sintetiche della funzione di contrasto (casi positivi, colore marginale, opacità, ripristino e alpha) riuscite localmente; confermata copertura dei cinque controlli nel DOM statico. Browser reali non disponibili nell'esecutore locale: esiti nuovi da confermare nel collaudo 99. Le misure della tabella sono precedenti alla correzione, non nuove schermate del candidato.

Richiedere **collaudo 99** con Qualità sito sul ramo Excellence, senza pubblicazione. Dopo il risultato verificare job, artefatti, log con 40 controlli per motore, anteprime e colori forzati; ripuntare il manifest del server locale solo al candidato collaudato. M01–M05 restano aperti; M06–M07 attendono revisione e approvazione umana dello statuto, che non è stato modificato. La pagina neutra Interviste resta in vigore. Nessun merge, deployment, modifica al ramo main o pubblicazione.


## R93.4.3 — Consolidamento del collaudo 99 (16 dicembre 2026)

Run [49880191808](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/49880191808), commit `3ef4d1527feb513499398c3c67f4f09099ffdf7b`, 20:06:33–20:09:27 CET (2m 54s), **success**, ramo `sviluppo/r93-premium-elite-excellence`. Tutti e quattro i job conclusi con successo: verifica, Compatibilità Firefox, Compatibilità WebKit, audit tecnico. Confermati nei log **40 controlli del contrasto segnaposto per ciascuno dei tre motori, 120/120** alle soglie interne 6:1 e 10:1; 104 layout e 52 stati tastiera/spaziatura per motore, 312 e 156 complessivi, zero errori. Gate statutario 9+5 test ed editoriale 4 test superati. Nessun deployment.

### Artefatti
Tutti e quattro gli ZIP scaricati: SHA256 coincidenti con digest API, CRC validi, provenienza dal commit 99 confermata, scadenza 23 dicembre 2026.

| Artefatto | ID | Esito |
| --- | --- | --- |
| audit-accessibilita-risorse | 17039320351 | Tre JSON letti e verificati |
| anteprime-premium-elite | 17038586506 | 52/52 PNG decodificabili |
| indice-ricerca-excellence | 17037587771 | 23 voci |
| indice-ricerca-candidato-html5 | 17037304846 | JSON identico rispetto all'altro indice: SHA256 `76ff2de6e1dc9677f896d7d97fae2ca4778caae3f013673576e7584ede554219` |

Audit axe: 158 stati, zero violazioni, zero segnalazioni incomplete, zero budget superati, zero errori. Emulazione Chromium colori forzati: 52 stati, zero errori; non prova Windows High Contrast reale. Esaminate visivamente le due schermate mobile Cerca e Scrivici: i segnaposto appaiono leggibili. Nei PNG aggiornati rilevato #52645a su #ffffff nelle regioni dei segnaposto di entrambe le pagine (rapporto 6,31:1), a conferma del miglioramento rispetto a 4,61:1 del run 98. Non è certificazione WCAG né chiusura dell'intera prova manuale di contrasto.

Statuto originale PDF: 15 pagine senza testo estraibile, non taggato, SHA256 invariata `77270327212dbf3593af54a90a81e4033d180af90666a67b2f2c2894a20ad2ec`. Nessun OCR pubblicato e nessuna approvazione umana presunta. La pagina neutra Interviste rimane in vigore, gate editoriale positivo.

### Anteprima locale vincolata al candidato 99
Confrontato il manifest di 54 risorse con il tree Git completo del commit 99: 53 impronte invariate, solo `assets/style.css` aggiornato a `442ea9f4d774a1bf687530a9d9559a1bca71801e`. Ripuntato il server locale al commit 99, mantenendo l'elenco di 54 risorse. Tre test sintetici del server nuovamente superati (integrità, symlink, limitazioni HTTP). Non è stata eseguita l'intera anteprima con le 54 risorse reali in questa sessione.

Per eseguire le verifiche manuali scaricare lo ZIP di questo aggiornamento del ramo Excellence, estrarlo privatamente, aprire PowerShell nella cartella estratta (Python 3 necessario): `py -3 scripts\avvia-collaudo-locale.py . --verifica`, poi `py -3 scripts\avvia-collaudo-locale.py .`; aprire http://127.0.0.1:8765/ . Verificare che siano indicate 54 risorse e commit 3ef4d15. Non pubblicare né esporre in rete. Conservare evidenze delle verifiche manuali M01–M05; completare M06–M07 con doppio confronto umano e approvazione associativa dello statuto.

**Non avviare il collaudo 100 per il solo aggiornamento documentale e del manifest.** Il candidato automatico 99 è verde; il rilascio resta subordinato alle prove manuali e alla gestione statutaria. Nessun merge, modifica al ramo main o pubblicazione.


## R93.4.4 — Riacquisizione originale e preparazione fascicolo di revisione (16 dicembre 2026)

Originale PDF fornito in allegato: 8.188.725 byte, 15 pagine, SHA256 `77270327212dbf3593af54a90a81e4033d180af90666a67b2f2c2894a20ad2ec`, identico all'originale verificato nel collaudo 99. Rendering di tutte le pagine a 300 dpi; orientamento verificato visivamente mediante composizione delle 15 pagine. OCR locale Tesseract 5.5.0, modello italiano tessdata_fast (Git blob `edbffbe0e51892b240630b5eeabededa7e7c9c4f` verificato), PSM 3. Prodotti 15 testi non vuoti (55.505 caratteri inclusi spazi e a capo, 7.888 parole riconosciute, 302 con punteggio di confidenza inferiore a 80/100). Tale punteggio è solo un indicatore di priorità, non percentuale di accuratezza. Rilevato almeno un errore di riconoscimento durante il confronto preliminare del titolo della pagina 1; nessuna correzione arbitraria né approvazione umana presunta.

Predisposto fascicolo di revisione al di fuori del repository: copia originale verificata, anteprime delle 15 scansioni, confronto HTML a fianco del testo OCR con navigazione per pagina, 15 TXT modificabili, registro JSON e tabella CSV delle priorità, istruzioni per doppia revisione. Validati corrispondenza byte dell'originale, contenuto delle 15 sezioni HTML rispetto ai TXT, decodifica delle scansioni e CRC archivio. Il gate statutario esistente, applicato al registro del fascicolo con l'originale allegato, restituisce correttamente **0/15 pagine approvate** e blocco per doppia revisione e approvazione mancanti. Il fascicolo non è il candidato HTML statutario finale e non sostituisce il PDF. Nessun testo OCR, scansione, registro privato o dato di revisori inserito su GitHub.

M06: bozza nuovamente disponibile per il confronto umano; restano doppia revisione delle 15 pagine e approvazione effettiva associativa. M07 e M01–M05 restano aperti. Il collaudo 99 continua a essere la baseline automatica, non avviare il collaudo 100 per questo solo aggiornamento documentale. PDF e pagine del portale invariati; nessun merge, pubblicazione o modifica al ramo main.
