# Collaudo finale — WEB PREMIUM ELITE

## Accessibilità e prestazioni

L'audit usa axe-core esclusivamente nel runner, senza aggiungere librerie al sito pubblico. Valuta le regole automatiche WCAG A/AA applicabili alle versioni 2.0, 2.1 e 2.2, su desktop e mobile, comprese le pagine dei format, il menu aperto e i risultati della ricerca. Le violazioni determinano un esito negativo; i casi da verificare manualmente restano nel rapporto. Non equivale a certificazione di conformità WCAG.

Budget interno iniziale: 1,5 MiB di risorse locali uniche non compresse per pagina/stato. Non è un punteggio Lighthouse o una misurazione di Core Web Vitals in produzione. I PDF scaricabili volontariamente non sono misurati come carico della pagina, a meno che siano effettivamente richiesti. Il rapporto indica le risorse più pesanti. Verifiche manuali con tastiera, screen reader, zoom, contrasto e revisione visiva ancora necessarie. Misure sul dominio reale solo dopo disponibilità di un ambiente autorizzato.

## Fonti bandi

La verifica live è separata dai test di qualità del sito, senza soppressione degli errori. Resta obbligatoria per modifiche pertinenti alle fonti e può essere richiamata manualmente quando disponibile. Roma Capitale resta non verificata automaticamente a causa del redirect di robots.txt verso SSO. Consultazione manuale prevista; nessuna modifica alle protezioni o al workflow giornaliero. Il collaudo finale non deve qualificare questo limite come risolto.

## Gate pre-pubblicazione

- [ ] Audit automatici conclusi e anomalie risolte.
- [ ] Revisione manuale accessibilità e grafica, PDF e format.
- [ ] Verifica permessi redattori, privacy, ruoli e conservazione.
- [ ] Conferma ufficiale recapiti, sedi e collegamento Sinergie.
- [ ] Conferma dominio e configurazione SEO definitiva.
- [ ] Decisione esplicita sul limite della fonte Roma Capitale.
- [ ] Autorizzazione esplicita del titolare prima di merge e deployment.

Nessun servizio a pagamento attivato. Nessun deployment autorizzato.
