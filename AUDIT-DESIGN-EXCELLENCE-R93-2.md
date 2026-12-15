# R93.2.1 — Baseline grafica Design System Excellence
15 dicembre 2026. Evidenza: run 87, commit 08f5459, artefatto 16900990221. Esame preliminare delle 28 anteprime in mosaico: non equivale a verifica puntuale della leggibilità o degli stati interattivi.

## Direzione proposta
Conservare logo, palette verde salvia/verde scuro/avorio e accento terracotta, titoli serif e corpo sans-serif. Uniformare ritmo verticale, larghezza dei testi, gerarchia di azioni primarie/secondarie e componenti. Non modificare contenuti istituzionali o accesso redazionale.

## Matrice
| Pagina | Anteprime 1440/390 | Priorità di revisione |
| --- | --- | --- |
| index | presenti | gerarchia hero, ritmo e CTA |
| archivio | presenti | schede e ricerca |
| bandi | presenti | leggibilità avvisi e fonti |
| cerca | presenti | campi, risultati e stato |
| contatti | presenti | gerarchia recapiti e CTA |
| link-utili | presenti | uniformità schede e lunghezza mobile |
| modulistica | presenti | footer su pagina breve; mantenere separazione |
| nel-mondo | presenti | mappa e leggibilità mobile |
| privacy | presenti | navigabilità testo lungo |
| redazione | presenti | footer su pagina breve; mantenere separazione |
| sala-stampa | presenti | schede e gerarchia editoriale |
| scrivici | presenti | spaziatura modulo |
| sedi | presenti | schede e CTA |
| trasparenza | presenti | struttura documentale e densità mobile |
| aprilia-si-racconta | da acquisire | pagina progetto |
| associazione | da acquisire | identità |
| attivita | da acquisire | schede |
| collaborazioni | da acquisire | CTA |
| consiglio-direttivo | da acquisire | gerarchia istituzionale |
| diventa-socio | da acquisire | percorso adesione |
| intervista | da acquisire | leggibilità |
| libri | da acquisire | catalogo |
| missione-valori | da acquisire | tipografia |
| partecipa | da acquisire | CTA |
| progettazione-europea | da acquisire | tabelle |
| volontariato | da acquisire | percorso partecipazione |

## Accettazione
Estendere acquisizione Chromium a tutte le 26 pagine: 52 PNG a 1440 e 390 px. Conservare controlli layout a 320/390/768/1440 e tutti i test funzionali. Dopo acquisizione, esame puntuale prima delle modifiche CSS, poi confronto prima/dopo e nuovo collaudo. Nessuna modifica grafica ancora applicata. Nessuna pubblicazione.

## R93.2.2 — Revisione baseline 88 e candidato CSS
Esaminate tutte le 52 immagini in sette mosaici, 26 pagine a 1440/390 px. Verifica di composizione complessiva, non prova di leggibilità a scala nativa per ogni paragrafo o di stati interattivi. Identità osservata: serif, verde scuro/salvia, avorio, arancio bruciato; mantenuti i colori effettivi e font locali.
| Pagina | Osservazione / indirizzo |
| --- | --- |
| Aprilia si racconta | Foto intera, avviso e tre schede; conservare gerarchia e immagine |
| Archivio | Schede e filtro leggibili nella composizione; uniformare geometria |
| Associazione | Citazione separata; ritmo sezioni |
| Attività | Tre schede in colonna mobile; ritmo |
| Bandi | Fonti, avvisi e archivio distinti; preservare gerarchia |
| Cerca | Modulo semplice; spaziatura campi |
| Collaborazioni | Schede e CTA; geometria condivisa |
| Consiglio direttivo | Foto e segnaposto esistenti; non alterare dati o immagini |
| Contatti | Recapiti e mappa esterna distinti; mantenere struttura |
| Diventa socio | Procedura numerata e CTA; ritmo |
| Home | Hero foto/testo, missione, rassegna e mappa; preservare composizione |
| Intervista | Testo lungo; misura di lettura |
| Libri | Copertine e schede editoriali; preservare immagini |
| Link utili | Griglia densa, lunga in mobile; uniformare schede |
| Missione e valori | Tre schede; geometria e ritmo |
| Modulistica | Footer non ancorato al fondo su pagina breve; correggere |
| Nel mondo | Mappa, legenda e scheda; preservare interazione |
| Partecipa | Tre percorsi; mantenere CTA |
| Privacy | Testo molto lungo; verifica puntuale a scala nativa ancora necessaria |
| Progettazione europea | Sezioni lunghe e tabella; mantenere reflow |
| Redazione | Footer non ancorato al fondo; mantenere gateway |
| Sala stampa | Schede e filtro; uniformare geometria |
| Scrivici | Modulo e nota; ritmo campi |
| Sedi | Scheda territoriale e CTA; geometria |
| Trasparenza | RUNTS e documenti; mantenere gerarchia |
| Volontariato | Guida e CTA; ritmo sezioni |

Implementazione candidata: soli CSS condivisi, token di ritmo/raggio/ombra, footer a fondo viewport su pagine brevi (non fisso), titoli pagina, schede, misura articolo, campi e pulsanti. Nessun cambio HTML/JS/JSON, colori, font o contenuti. Controlli di contrasto, tastiera, testo grande, layout e 52 nuove anteprime da rieseguire; confronto visivo prima/dopo e revisione puntuale ancora aperti. Nessuna pubblicazione.
