# R91.4 — Formattazione condivisa dei generatori HTML

Prima fase, ramo isolato. I quattro generatori usano scripts/formato_html.py.
La serializzazione preesistente rimane quella predefinita per non cambiare
le pagine prima della migrazione coordinata. GI_HTML_FORMAT=1 abilita
la formattazione sperimentale, con indentazione di due spazi, soltanto per
contenitori strutturali senza testo misto; non usare in produzione in questa fase.
Il formato non promette una riga per ogni tag inline: preservare spazi
significativi e contenuti preformattati è prioritario.

Prove: python scripts/test-formato-html.py (incluso nel workflow qualità).
Prima di attivare il formato predefinito: migrare tutte le pagine insieme,
verificare idempotenza dei generatori, testo e struttura, test browser,
accessibilità, confronto visivo e budget risorse. Non modificare la SEO,
le regole di sicurezza o il contenuto editoriale per la sola formattazione.
Lo script storico di integrazione menu non va eseguito per la migrazione:
contiene riferimenti redazionali precedenti alla separazione 1.0.1.
Nessun merge o deployment autorizzato.

## R91.8.6 — Formato strutturale predefinito

Le 26 pagine del candidato del collaudo 65 sono consolidate insieme ai generatori. Il controllo CI esegue la migrazione nel runner e richiede un diff vuoto. GI_HTML_FORMAT=0 è riservato alla diagnosi. Contenuti misti restano compatti. Collaudo integrale del commit ancora necessario.
