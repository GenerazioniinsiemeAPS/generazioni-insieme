# Programma WEB PREMIUM ELITE EXCELLENCE — R93

Data avvio: 15 dicembre 2026.
Stato: sviluppo separato; nessun rilascio autorizzato.
Base Premium Elite: f70de3e7e24448002008f2759e78babea5f9ea0c (PR 4, collaudi 77 e 70 positivi).
Il livello Excellence è un obiettivo interno, non una certificazione.

## Requisiti di accettazione

| Fase | Obiettivo | Evidenza richiesta |
| --- | --- | --- |
| R93.1 | Audit tecnico | Inventario, revisione semantica dei sorgenti, dipendenze, rischi e priorità; nessun difetto critico aperto |
| R93.2 | Design system | Componenti e token coerenti, verifica visiva di tutte le 26 pagine desktop e mobile |
| R93.3 | Accessibilità | WCAG 2.2 AA applicabili: audit automatico, tastiera, focus, zoom, contrasto, lettore di schermo; registro delle non conformità |
| R93.4 | Prestazioni e SEO | Misure ripetibili in laboratorio; obiettivi LCP <= 2,5 s, INP <= 200 ms, CLS <= 0,1 al 75° percentile se dati sul campo sufficienti; distinguere misure reali e proxy; sitemap e indicizzazione verificate |
| R93.5 | Sicurezza e resilienza | Revisione minimi privilegi, dipendenze e segreti, backup e ripristino in ambiente isolato, nessun rischio critico aperto |
| R93.6 | Area redazionale | Ramo e repository riservati separati; test ruoli, sessioni, flussi bozza e approvazione, tracciabilità e revoca; nessuna attivazione senza autorizzazione istituzionale |
| R93.7 | Governance | Responsabilità, privacy, conservazione, manutenzione, continuità, costi e approvazioni documentati |
| R93.8 | Accettazione | Matrice requisiti/evidenze, collaudi finali, riserve esplicite, piano di ripristino e decisione di rilascio |

## Metodo e vincoli

Riutilizzare le prove valide R91–R92; ripetere solo i controlli impattati
o necessari per requisiti nuovi. Non confondere formattazione e correttezza
semantica. Registrare per ogni requisito stato, prova, data, commit e limiti.
Priorità: criticità di sicurezza e funzionamento, accessibilità, usabilità,
prestazioni; evitare rifiniture decorative prive di beneficio verificabile.
Nessun nuovo costo, servizio, permesso, pubblicazione o attivazione dell'area
riservata senza autorizzazione specifica. Non inserire dati personali non
autorizzati o segreti nel repository pubblico.
La PR 4 resta disponibile come candidato Premium Elite distinto.
La validazione istituzionale compete all'associazione.

## Baseline e prossima azione

R93.0: avvio e requisiti definiti; nessun requisito Excellence ancora dichiarato
superato. R93.1: inventario tecnico e analisi mirata delle lacune, con priorità
e criteri di verifica. Versione 2.0 proposta, non ancora assegnata.
