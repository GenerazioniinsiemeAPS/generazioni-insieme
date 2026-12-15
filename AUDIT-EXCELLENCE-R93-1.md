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
