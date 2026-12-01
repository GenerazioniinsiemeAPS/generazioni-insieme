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
- [ ] Conferma ufficiale recapiti e sedi di Generazioni Insieme APS.
- [ ] Conferma dominio e configurazione SEO definitiva.
- [ ] Decisione esplicita sul limite della fonte Roma Capitale.
- [ ] Autorizzazione esplicita del titolare prima di merge e deployment.

Nessun servizio a pagamento attivato. Nessun deployment autorizzato.

## Evidenze e interventi del 1 dicembre 2026

- Commit di riferimento già collaudato: `930b3fc913a7d7af9ca20e4bebbf192d57be8d11`. [Qualità n. 9](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46629117344): 15 test unitari, 26 pagine, 953 riferimenti, 104 layout Chromium e 64 stati axe-core; zero violazioni automatiche, zero superamenti del budget e zero errori di esecuzione.
- [Rapporto audit](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46629117344/artifacts/15477632426): i casi incompleti riguardano color-contrast e label-content-name-mismatch, con simboli decorativi e il comando del menu. Revisione visiva d'insieme di [24 anteprime](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46629117344/artifacts/15477477394) (12 pagine, desktop e mobile). Non equivale a verifica grafica dettagliata di ogni pagina o a prova con screen reader. Artefatti con scadenza GitHub.
- Successivo intervento: comando Menu con etichetta visibile, frecce CSS, alternativa di navigazione senza JavaScript, verifica dei controlli di leggibilità e tastiera. Matrice Firefox e WebKit aggiunta al workflow; esito da acquisire sul nuovo commit. WebKit automatizzato non equivale a collaudo su Safari/iPhone reali.
- [Verifica fonti n. 2](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46629117550): Lazio 10 e Aprilia 2 segnalazioni da verificare; Roma Capitale ancora bloccata. Nessuna candidatura o pubblicazione automatica.

Restano aperte la verifica manuale approfondita, i dati ufficiali, la validazione privacy e la decisione sulla fonte romana; non rimuovere i gate di pubblicazione.

- Collaudo n. 10: i tre job browser non hanno avviato i test a causa di un errore di sintassi alla riga 42 dello script verifica-browser.py. Corretto il refuso; aggiunto controllo compileall prima dell'installazione dei browser. I risultati di compatibilità restano da verificare sul commit correttivo.

- Collaudo n. 11: Chromium (104 layout) e audit (64 stati) superati; Firefox e WebKit completano 104 layout ciascuno, con overflow a 320 px su associazione, bandi, collaborazioni e progettazione europea. Intervento successivo sui minimi intrinseci delle griglie, wrapping dei testi e dimensionamento dei pulsanti. Migliorata la diagnostica con elementi eccedenti il viewport. Nessun overflow nascosto a livello del documento; esito da acquisire sul commit correttivo.

- [Qualità n. 12](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46633698158), commit 12aa4e59469182fa59ce57647a20e2bb2da22d62: 15 test unitari, 26 pagine e 953 riferimenti senza errori, 312 verifiche layout sui tre motori, 64 stati axe-core con zero violazioni automatiche e superamenti del budget. Verifica fonti n. 5: Roma Capitale ancora bloccata. Successivo intervento: mappa locale con base Natural Earth semplificata (dominio pubblico, https://www.naturalearthdata.com/about/terms-of-use/), coordinate indicative della città di Roma, filtro sedi e pannello redazionale con accessi diretti alla piattaforma privata. Nuovi test da eseguire. Non sono state aggiunte sedi non confermate. L'area redazionale non è un CMS indipendente: GitHub gestisce autenticazione e caricamento.

- [Qualità n. 13](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46634950475): 15 test unitari, 26 pagine, 954 riferimenti, 312 verifiche responsive e 64 stati di audit superati. Chiarimento del titolare: il planisfero riguarda esclusivamente Generazioni Insieme APS; eliminato il riferimento improprio nella pagina internazionale. Nessuna sede ulteriore inventata. Nuova verifica da acquisire.

- [Qualità n. 14](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46636826311), commit 933fa34006aec81a3bdfeac24463bb3d08c66c61: tutti i quattro job superati, 15 test unitari, 26 pagine e 954 riferimenti senza errori, 312 verifiche layout, 64 stati axe-core senza violazioni automatiche o superamenti budget. Verifica fonti n. 7 negativa. Applicazione redazionale locale: 17 gruppi di controllo superati in Chromium offline sul blob esatto; apertura file:// non eseguita per policy dell'ambiente. Rapporto conservato nella redazione privata. Aggiunto link all'applicazione e aggiornato testo privacy in bozza; verifica del nuovo commit ancora necessaria.

## Decisioni e verifiche residue

- Mappa: esclusivamente sedi di Generazioni Insieme APS; solo Roma risulta nei dati correnti e i recapiti sono da confermare. Nessuna sede inventata.
- Redazione: applicazione locale più repository privato, non CMS online indipendente. Prima dell'uso reale: autorizzazioni individuali, prova accessi e caricamenti, conservazione, fornitori, trasferimenti e procedure privacy.
- Sito: conferma dei dati ufficiali dell'associazione, dominio e SEO definitiva; revisione manuale accessibilità/PDF e prove su dispositivi; accettazione o soluzione dell'indisponibilità automatica della fonte Roma Capitale; approvazione esplicita distinta dal mandato tecnico.
- La configurazione SEO rimane di anteprima; noindex non è una misura di riservatezza. Nessun merge, deployment, attivazione di PR automatiche o acquisto autorizzato.

- [Qualità n. 15](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46637755235): successo sul commit d7afe0f5ac2b0403488f47a5319661b1d9270c79. Fonte Roma: [verifica n. 8](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46637755043) negativa. Il 1 dicembre 2026 sono stati individuati i percorsi ufficiali di consultazione manuale del Dipartimento Politiche Sociali e Salute, elenco bandi filtrato e Albo pretorio. Inseriti link statici nelle pagine bandi e risorse; nessuna modifica alle protezioni del crawler, nessuna segnalazione dichiarata aperta. Aggiunto controllo statico di sicurezza su HTML e format con fixture isolate; non equivale a verifica di sicurezza completa, GDPR o test di penetrazione. Nuovo collaudo necessario. Il limite Roma rimane aperto.

- [Qualità n. 16](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46640304483): 31 pagine e 8 fixture di sicurezza senza errori, 15 test unitari, 955 riferimenti, 312 layout e 64 stati axe-core superati. Fonte Roma ancora negativa. Analisi dei casi manuali: corretto contrasto pulsante Contatti e simbolo del marcatore; restante contrasto Home da valutare. Aggiunto pacchetto integrale locale con verifica degli hash e dossier pre-pubblicazione. Nuovi test da acquisire. Nessun deployment.

- Revisione modulistica su mandato del titolare: i cinque modelli operativi sono stati trasferiti nell'applicazione redazionale privata (commit 39e06c7). La pagina pubblica è un accesso informativo con logo circolare fornito dal titolare; i file HTML e RTF operativi sono rimossi dal ramo, esclusi dal catalogo, dalla ricerca e dal pacchetto di anteprima. I test ora verificano l'assenza di download pubblici e la presenza del collegamento privato. Il collaudo funzionale della nuova applicazione privata resta distinto e da eseguire. Le copie storiche già distribuite e la cronologia pubblica non sono revocate. Nessuna riscrittura Git o pubblicazione.

- [Qualità n. 18](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46647521562): 312 layout, 54 stati axe, 26 pagine e 949 riferimenti, 3 schede pubbliche; nessun format operativo pubblico; 58 risorse nel pacchetto di anteprima; zero errori automatici. Fonte Roma ancora non verificata nel ciclo separato. A richiesta del titolare, collegamento alla mappa mondiale reso più evidente in Home con anteprima locale e nei Contatti; collegamento esterno OpenStreetMap a scala mondiale. Solo sedi associative confermate nei dati, Roma con recapiti da validare. Nessuna incorporazione di servizi terzi e nessun nuovo deployment. Test del nuovo aggiornamento da acquisire.

- Su richiesta: indicatori rossi per le sedi aperte e confermate; grigio per Roma ancora da validare. L'inserimento autorizzato di nuove sedi richiede latitudine e longitudine della città e aggiorna entrambi i JSON nella bozza. Aggiunta legenda, stato testuale, test di dati e fixture browser isolata per una sede aperta. Nessuna sede reale aggiunta. Il planisfero esterno OpenStreetMap non contiene automaticamente gli indicatori associativi. Integrata la bozza privacy sulla cartografia locale, assenza di geolocalizzazione dei visitatori, collegamenti esterni e minimizzazione dei dati delle sedi; validazione del titolare necessaria prima del rilascio. Collaudo n. 19: tre segnalazioni label-content-name-mismatch sul medesimo link in Home, risolte nel codice usando il testo visibile come nome accessibile; nuovo collaudo necessario.

- [Qualità n. 20](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46652490222): tutti i quattro job superati, 15 test unitari, 26 pagine, 954 riferimenti, 312 layout, 54 stati axe, 26 pagine e 8 fixture sicurezza senza errori; anteprima 58 risorse. Test della sede aperta fittizia con indicatore rosso superato sui tre browser. Fonte Roma ancora bloccata (n. 13). Aggiornate istruzioni pubbliche logo incorporato e collegamento al nuovo modulo privato sedi (d27c0d5), dossier consolidato; nuovo collaudo necessario. Nessuna pubblicazione.

- [Qualità n. 21](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46653892333): 15 unit test, 312 layout, 54 stati axe, 26 pagine e 954 riferimenti; zero errori automatici. Fonte Roma ancora negativa. A richiesta: carosello Terzo Settore in Home, cinque notizie datate con fonte e link alla pagina originale, rotazione ogni 8 secondi, frecce e pausa, sospensione durante interazione, movimento ridotto e pagina nascosta. Aggiornamento editoriale non automatico, nessun servizio esterno incorporato. Test predisposti; nuovo ciclo da acquisire. Nessun deployment.

- [Qualità n. 22](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46657751420), commit 6eab20d1b25a8349e17d349888ae7a7de3e0c6a4: quattro job riusciti; 15 unit test, 312 verifiche layout, 54 stati axe senza violazioni automatiche o superamenti budget, 26 pagine e 956 riferimenti, anteprima di 58 risorse. Avanzamento manuale, rotazione con clock di prova, pausa/ripresa e preferenza movimento ridotto superati sui tre motori. Nei log del server HTTP locale compaiono avvisi BrokenPipeError da richieste interrotte, senza fallimenti dei job. Fonte Roma ancora negativa nel controllo n. 15. Verifica delle notizie il 1 dicembre 2026: sostituita la scheda non recuperabile con notizia originale verificata sulla conclusione di Modena capitale del volontariato; nuovo collaudo necessario. Nessuna pubblicazione.

- Qualità n. 23: esito successo sul commit 0085993e0dabc24e7e8697c28fc943e83f0ae87a. Predisposti archivio JSON delle schede revisionate, generatore statico, raccolta RSS di soli link/date con fonti disabilitate, workflow settimanale condizionato e test isolati. Nessun cron operativo sul ramo principale, nessuna raccolta automatica autorizzata, nessun deployment. Nuovo collaudo necessario.
