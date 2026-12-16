# R93.1.1 — Inventario e primo audit semantico

Data: 15 dicembre 2026. Base: 02d365462d3b848c52f0c5f524998f99865d009f.
Esame statico mirato; nessun nuovo collaudo eseguito in questa fase.

## Inventario
26 HTML, 23 Python, 2 CSS, 3 JS, 10 JSON, 5 YAML, 1 XML.
Le evidenze Premium Elite 77/70 sono riutilizzate per il codice invariato.
Nessun audit semantico integrale ancora attestato.

## Registro iniziale
| ID | Priorità proposta | Evidenza | Azione e prova |
| --- | --- | --- | --- |
| A01 | Alta | portale.js: Promise.all per indice e pagine; un errore HTTP di una pagina rende indisponibile tutta la ricerca | Gestire indisponibilità parziale con avviso esplicito; test browser con risposta 503 simulata |
| A02 | Media | portale.js: ricerca scarica e analizza le pagine al primo utilizzo | Misurare costo, valutare indice pre-generato senza regressioni; non ottimizzare alla cieca |
| A03 | Alta, verifica | workflow qualità: dipendenze dirette versionate e azioni fissate a SHA; immagine browser per tag, nessun lockfile rilevato | Inventario transitivo, verifica vulnerabilità e riproducibilità; non affermare vulnerabilità senza evidenza |
| A04 | Media | aggiungi-sede.py: due scritture consecutive su JSON correlati | Verificare consistenza in caso di interruzione, validazione prima della proposta e test isolati |
| A05 | Alta, verifica | statuto PDF pubblico, 8188725 byte; riserva istituzionale già registrata | Verifica autorizzazioni e dati personali da parte dell'associazione; valutare accessibilità e peso separatamente |
| A06 | Media | audit automatico e anteprime disponibili non equivalgono a verifica manuale integrale | Completare matrice 26 pagine e stati interattivi in R93.2–3 |
| A07 | Media | verifica-sicurezza.py controlla markup e fixture, non intestazioni HTTP o vulnerabilità dipendenze | Estendere verifica in R93.5, senza dichiarare falle non dimostrate |

## Presidi osservati
Rendering dinamico tramite textContent e percorsi locali validati; controllo
robots.txt e redirect nelle fonti bandi; workflow qualità con permessi di lettura;
proposte redazionali separate e condizionate. Queste evidenze non certificano
sicurezza completa. Nessun intervento sulla produzione.

## Prossimo passo
R93.1.2: riprodurre A01 con fixture sintetiche e verificare una soluzione
che conservi risultati disponibili e segnali esplicitamente l'indice parziale.
Proseguire poi con revisione dei generatori, workflow e controlli rimanenti.

## R93.1.2 — Esito A01
Collaudo 78, run 49553974224, commit 5dfa05d7d03968f8b49052a975929a1c918e0ebc, 15 dicembre 2026.
Quattro job positivi. Log Chromium, Firefox e WebKit confermano il messaggio
R93.1.2: indisponibilita parziale, totale e ripristino superati.
104 layout per browser, zero errori; audit 54 stati, zero violazioni
automatiche, zero budget superati, zero errori. A01 risolto nel perimetro
dei test eseguiti. Non attestata conformità manuale integrale.

## R93.1.3.A — Baseline A02
Al primo caricamento completo: 23 HTML indicizzati (189990 byte) e
4 JSON (1825 byte), totale 191815 byte non compressi e 27 fetch espliciti.
Esclusi caricamento iniziale della pagina e altre risorse del browser.
Non sono misure di latenza, compressione HTTP o traffico reale.
Le ricerche successive riutilizzano la promise quando l'indice è completo.

### Proposta da verificare
Indice statico pre-generato delle 23 pagine pubbliche autorizzate,
mantenendo separati catalogo, bandi automatici e manuali. Percorso normale:
4 fetch anziché 27, riduzione teorica 85,19%. Fallback al meccanismo
A01 esistente in caso di indice assente o non valido, senza perdita di
risultati disponibili. Verificare equivalenza di titoli, descrizioni,
testo e categorie, esclusioni, aggiornamento deterministico e freschezza.
Controllare tutte le automazioni che modificano HTML, incluso bandi,
sedi e rassegna, prima dell'integrazione. Non duplicare dati riservati.
Testare casi ordinari, fallback, errori parziali/totali, recupero,
concorrenza, richieste effettive e dimensione del nuovo indice.
Nessuna promessa di riduzione della latenza senza misurazione.
Stato A02: baseline misurata, soluzione proposta; codice non modificato.

## R93.1.3.G — Consolidamento artefatti e riserva integrazione runtime
15 dicembre 2026; collaudo 81, run 49566355689, commit eb7fc63b1b955f689108fe3096815264807e910b. Quattro job positivi; test generatore, misura, sicurezza e browser positivi. Tre ZIP scaricati e verificati (CRC). Indice: 23 percorsi univoci, 48985 byte; blob Git 5b3bd55c4fe76f14ba4b7e8716b20977c62e7a95 identico al file nel ramo. Riduzione del 74,22% rispetto ai soli 189990 byte HTML originari; non è una misura di latenza. Audit axe-core 4.14.1: 26 pagine, 54 stati, zero violazioni automatiche, errori o superamenti del budget di 1572864 byte. Anteprime: 28 PNG decodificabili, 14 pagine a 390 e 1440 px; non ancora revisione visiva integrale.

Riserva A02: assets/portale.js usa ancora indice-pagine.json e fetch delle pagine; il nuovo indice è generato e archiviato, non ancora utilizzato dal percorso normale. A02 resta aperto. Prossimo passo R93.1.4: integrare lettura statica con validazione e fallback A01, verificare aggiornamento delle automazioni, equivalenza e richieste effettive prima di dichiarare risolto A02. R93.2 design system segue il completamento dell'audit tecnico, con matrice visiva 26 pagine desktop/mobile. Nessuna pubblicazione o attivazione autorizzata.

## R93.1.4 — Candidato integrazione runtime (da collaudare)
Indice statico validato contro la lista autorizzata, cinque richieste JSON previste (inclusa lista di controllo), fallback HTML per indice assente o non valido. Conservate gestione parziale, retry e fonti dinamiche. Test browser aggiunti per equivalenza DOM, conteggio richieste e fallback; esito da acquisire. Workflow bandi e nuova sede rigenerano e includono l'indice nelle proposte; qualità verifica freschezza dopo i generatori. Rassegna periodica raccoglie soltanto proposte; dopo approvazione e rigenerazione HTML eseguire genera-indice-ricerca.py --genera e --verifica prima del commit. Analogo obbligo per modifiche manuali e SEO. Collaudo fonti live lavora su copia effimera e non pubblica. Nessuna garanzia runtime di freschezza in caso di distribuzione incoerente; presidio CI e rigenerazione obbligatoria. A02 aperto fino a collaudo positivo. Nessuna pubblicazione.

## R93.1.4.A — Correzione parser (candidato)
Collaudo 82 (49570477884): audit positivo, tre browser negativi per equivalenza DOM. Analizzate strutturalmente le 23 pagine: spaziature, noscript, textarea e tabelle. Sostituito get_text con parser HTML5 e traversata nodi testo; fixture aggiunta. Dipendenze fissate nei workflow che generano indice. Il collaudo manuale Excellence esporta prima un candidato JSON e ripristina il file versionato; la verifica di freschezza resta obbligatoria e blocca il job se il file non coincide. Importare il candidato soltanto dopo esame e ripetere collaudo integrale. Nessuna equivalenza browser ancora attestata. Nessuna pubblicazione.

## R93.1.5 — Consolidamento collaudo 85 e riesame residui
15 dicembre 2026; run 49576918032, commit 21380046cebde183472c07a1ea1da0323521a3c6, quattro job positivi. Log dei tre browser confermano equivalenza DOM, cinque richieste JSON, fallback schema, indisponibilità parziale/totale e ripristino; 104 layout per browser, zero errori. A02 chiuso nel perimetro validato; A01 riconfermato. Da 27 a 5 fetch (-81,48%); indice 57235 byte contro 189990 byte dei soli HTML (-69,87%); non misure di latenza. Quattro ZIP verificati CRC; i due indici identici, blob 5216335b188454639383827c73676158d92580c2, SHA256 31b3ee1a7bfee5489924da1f4288e76449baf1be1473965b2e177a8905e4deb1. Audit 26 pagine/54 stati, zero violazioni automatiche, errori, segnalazioni manuale del motore e superamenti budget; massimo 695625 byte (libri.html), budget 1572864. 28 PNG verificati, 14 pagine a due larghezze; non revisione visiva completa.

### Residui e condizioni di avanzamento
| ID | Stato e destinazione |
| --- | --- |
| A01 | Chiuso nel perimetro testato; regressione superata nel run 85 |
| A02 | Chiuso nel perimetro testato; rigenerazione e verifica indice obbligatorie a ogni modifica HTML, verifica automazioni in condizioni reali ancora da completare |
| A03 | Aperto, inventario transitivo e vulnerabilità/riproducibilità in R93.5; nuove dipendenze HTML5 fissate, non attestata assenza di vulnerabilità |
| A04 | Aperto: riesame di aggiungi-sede.py conferma due scritture consecutive; test-sedi-seo.py copre input, duplicati e generazione su copia, non interruzione tra scritture. Test isolato e mitigazione prima della chiusura R93.1 |
| A05 | Riserva istituzionale aperta; autorizzazioni e dati personali da verificare dall'associazione, accessibilità PDF e peso in R93.3–4 |
| A06 | Aperto: matrice visiva 26 pagine desktop/mobile e verifiche manuali in R93.2–3 |
| A07 | Aperto: intestazioni HTTP e dipendenze in R93.5 |

R93.1 non ancora chiuso integralmente: completare A04 e riesame dei rischi/automazioni, senza attestare assenza di criticità non verificate. Nessun rilascio, merge o attivazione autorizzati.

## R93.1.6 — A04: candidato transazione recuperabile
Scritture atomiche per singolo JSON, registro locale delle versioni precedenti, ripristino esplicito con --ripristina, rollback su eccezione e blocco verifica-sito in presenza di registro incompleto o coordinate orfane. Test isolato con terminazione del processo dopo la prima sostituzione, blocco delle verifiche e nuovo inserimento dopo ripristino byte per byte. Limiti: scrittore unico, non atomicità simultanea dei due file, non garanzia contro perdita di alimentazione; non pubblicare o versionare registro e temporanei. A04 in attesa di collaudo. Nessun dato reale modificato. R93.1 resta aperto fino a verifica; A03/A05/A06/A07 restano nelle fasi assegnate.

## R93.1.7 — Consolidamento run 87
Commit 08f5459ca4eab9b8eb28f90461832ba853cbb7ac; run 49580827708, quattro job positivi, durata 1m35s. Test sedi/SEO: 5 test positivi; incluso arresto del processo e ripristino. A04 chiuso nel perimetro scrittore unico e recupero testato; non atomicità simultanea, concorrenza o perdita di alimentazione. A01/A02 riconfermati dalla suite. Quattro ZIP verificati CRC; indici identici 57235 byte, SHA256 31b3ee1a7bfee5489924da1f4288e76449baf1be1473965b2e177a8905e4deb1; 28 PNG decodificabili. Audit iniziale R93.1 concluso nel perimetro previsto, con riserve trasferite: A03/A07 a R93.5, A05 a verifica istituzionale e R93.3–4, A06 a R93.2–3. Verifica delle automazioni in condizioni reali resta aperta prima dell'accettazione finale. Nessuna pubblicazione.
