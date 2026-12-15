# Manuale tecnico di manutenzione — R91

Stato: candidato sul ramo di manutenzione, non autorizzato alla pubblicazione.
Base verificata: commit 2e59196, collaudo tecnico 73 e fonti bandi 66 positivi.

## Standard dei sorgenti

| Formato | File | Regola |
| --- | ---: | --- |
| HTML | 26 | Due spazi, serializzazione strutturale |
| CSS | 2 | Due spazi, Prettier 3.6.2 |
| JavaScript | 3 | Due spazi, Prettier 3.6.2 |
| Python | 23 | Quattro spazi, Black 25.11.0, target 3.12 |
| JSON | 10 | Due spazi, UTF-8 |
| YAML | 5 | Due spazi, preservare blocchi shell ed espressioni |
| XML | 1 | Due spazi, namespace invariato |

Totale: 70 file verificati sotto il profilo della formattazione.
UTF-8; larghezza indicativa 100 caratteri, salvo contenuti significativi.
Non separare arbitrariamente testo misto, stringhe, tag inline o espressioni.
I commenti in italiano spiegano finalità, vincoli e protezioni, non ogni istruzione.
La revisione mirata non equivale a un audit semantico riga per riga di ogni file.

## Mappa operativa

- assets/site.js: navigazione, accessibilità, modulo mailto, rassegna.
- assets/portale.js: catalogo, ricerca locale, elenco e mappa delle sedi.
- scripts/formato_html.py: serializzazione condivisa, strutturale per default.
- scripts/genera-pagine.py: pagine statiche da dati JSON.
- scripts/configura-seo.py: metadati, robots.txt e sitemap XML.
- scripts/genera-rassegna.py: rassegna da selezione approvata.
- scripts/aggiorna-bandi.py: acquisizione da fonti istituzionali.
- scripts/gestisci-bandi-manuali.py: segnalazioni redazionali.
- scripts/importa-scheda-approvata.py: importazione di materiali approvati.
- scripts/aggiungi-sede.py: registrazione di sedi autorizzate.
- scripts/raccogli-rassegna.py: coda di proposte, non pubblicazione.
- scripts/verifica-*.py e scripts/test-*.py: controlli automatici.

Non eseguire lo script storico integra-menu-risorse.py per la migrazione:
contiene riferimenti redazionali precedenti alla separazione 1.0.1.

## Ambiente e verifiche locali

Usare un clone sul ramo di lavoro, Python 3.12 e un ambiente virtuale.
Installare le dipendenze di test indicate nel workflow qualità.
Eseguire dalla radice del repository:

```sh
python scripts/test-formato-html.py
python scripts/migra-formato-html.py
python scripts/genera-pagine.py
python scripts/configura-seo.py
git diff --exit-code
python scripts/test-bandi.py
python scripts/test-bandi-manuali.py
python scripts/test-importazione.py
python scripts/gestisci-bandi-manuali.py --verifica
python scripts/test-sedi-seo.py
python scripts/verifica-sito.py
python scripts/verifica-catalogo.py
python scripts/verifica-sicurezza.py
python scripts/test-rassegna.py
python scripts/genera-rassegna.py --verifica
python -m compileall -q scripts
```

Il controllo del diff richiede una base di lavoro pulita.
I generatori scrivono file locali: non eseguirli direttamente sul ramo
di produzione. GI_HTML_FORMAT=0 è riservato alla diagnosi.
Per il controllo Black, se installato nella versione indicata:

```sh
python -m black --check --line-length 100 --target-version py312 scripts/
```

Il workflow qualità esegue anche Chromium, Firefox, WebKit e audit
automatico delle risorse e accessibilità. Non attivare workflow di
proposta o pubblicazione per un semplice collaudo.

## Registro dei risultati

- HTML: collaudo 66 positivo.
- CSS/JS: equivalenza AST JavaScript, revisione lessicale CSS, collaudo 68 positivo.
- Python: candidato 69 con AST, compilazione, idempotenza; commit cd337ea
  consolidato tramite Codespaces e collaudo 70 positivo.
- Rimozione procedura temporanea: collaudo 71 positivo.
- XML e SEO: collaudo 72, verifica principale positiva; WebKit ha segnalato
  un errore interno di navigazione. Causa originaria non accertata.
- Collaudo 73: tutti e quattro i job positivi, inclusi Firefox e WebKit.
- Fonti bandi 66: positivo, non prova disponibilità di tutte le fonti.
- La procedura temporanea Python che stampava candidati nei log è rimossa.

## Presidi e limiti

I controlli automatici non attestano conformità GDPR, WCAG completa,
equivalenza visiva manuale o assenza assoluta di vulnerabilità.
Non inserire segreti, credenziali o dati non autorizzati nel repository pubblico.
Le segnalazioni dei bandi non costituiscono valutazioni di ammissibilità.
Codespaces arrestato; l'archiviazione resta occupata finché non viene eliminato.
Non modificare budget o permessi per la sola manutenzione.

## Chiusura e rilascio

Eseguire il collaudo sul commit finale e verificare le anteprime.
L'aggiornamento giornaliero dell'Osservatorio bandi sul ramo main ha
un problema distinto, da risolvere separatamente.
Verificare le differenze con main e l'integrazione dei rami prima del rilascio.
Conservare il commit di produzione precedente come riferimento di ripristino.
Ogni modifica alla produzione richiede autorizzazione esplicita.

## R92.2 — Osservatorio bandi

Collaudi 75 e 68 positivi sul candidato ef9eb23; Roma Capitale non verificabile
per redirect non autorizzato durante la lettura di robots.txt. La configurazione
successiva esclude Roma dalle richieste automatiche, conserva il collegamento
istituzionale e le eventuali segnalazioni precedenti, e mantiene possibile
l'inserimento redazionale manuale. I codici 0, 3 e 2 indicano rispettivamente
successo di tutte le fonti automatiche, esito parziale e nessuna fonte automatica
verificata. Nessuna proposta automatica in caso di esito parziale.
Collaudo del candidato aggiornato ancora necessario; main non modificato.
