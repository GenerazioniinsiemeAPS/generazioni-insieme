# Manutenzione del codice — R91

## Standard in vigore sul ramo di manutenzione

- UTF-8; indentazione di due spazi per HTML, CSS e JavaScript, quattro per Python.
- Larghezza indicativa 100 caratteri, senza spezzare contenuti significativi.
- Conservare comportamento, contenuti editoriali, SEO e regole di sicurezza.
- Nessun merge sul ramo di produzione senza autorizzazione esplicita.

## HTML — R91.8

Le 26 pagine sono consolidate con il serializzatore condiviso
scripts/formato_html.py. Il formato strutturale è predefinito.
GI_HTML_FORMAT=0 è riservato alla diagnosi. Contenuti misti e preformattati
restano compatti ove necessario.
Il controllo CI esegue la migrazione sul runner e richiede un diff vuoto.
Il collaudo 66 ha avuto esito positivo.
Non eseguire lo script storico integra-menu-risorse.py per la migrazione:
contiene riferimenti redazionali precedenti alla separazione 1.0.1.

## CSS e JavaScript — R91.9

Cinque file consolidati con Prettier 3.6.2: due spazi, larghezza 100,
punto e virgola. I tre JavaScript hanno superato il confronto AST
Acorn 8.15.0. La revisione lessicale del CSS principale ha riscontrato
normalizzazioni di decimali, virgolette, selettori e terminatori.
Collaudo automatico 68 positivo; non equivale a confronto visivo
manuale completo.

## Python — R91.10

23 sorgenti formattati con Black 25.11.0, quattro spazi, larghezza 100
e target Python 3.12. Il candidato del collaudo 69 ha superato confronto
AST, compilazione e idempotenza. Il consolidamento è avvenuto in
Codespaces, commit cd337ea, con Black e git diff --check positivi.
Collaudo automatico 70 e verifica fonti 63 positivi.
Per controllare il formato, in un ambiente con Black 25.11.0:
`python -m black --check --line-length 100 --target-version py312 scripts/`.
La procedura temporanea che stampava i candidati nei log è rimossa;
restano i test funzionali e di compilazione.
Nessuna nuova dipendenza operativa del sito.
Codespaces arrestato; l'archiviazione permane fino all'eliminazione.

## Controlli residui

Configurazioni JSON, YAML e XML; revisione commenti funzionali;
manuale definitivo; collaudo generale sul candidato finale.
Nessuna nuova pubblicazione autorizzata.

## R91.11 — Configurazioni

I dieci JSON risultano già indentati a due spazi e sintatticamente validi.
I cinque workflow YAML sono già ordinati: lasciati invariati per preservare
trigger, permessi, espressioni e blocchi shell. La sitemap XML usa ora due
spazi, anche nel generatore SEO. URL, ordine e namespace invariati.
La verifica automatica di rigenerazione resta attiva; collaudo da completare.
