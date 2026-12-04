# Dossier pre-pubblicazione — Generazioni Insieme APS

## Correzione 1.0.1 — separazione redazionale

Su richiesta dell'utente rimossi i collegamenti di autenticazione GitHub dalle 26 pagine pubbliche, la scheda area riservata dalla home e i collegamenti ai vecchi gateway. I due URL precedenti mostrano soltanto una pagina istituzionale neutra. Aggiornata la descrizione privacy, da validare per la revisione 1.0.1; mantenuti accessi e repository privato. Test browser aggiornati e controllo statico contro collegamenti alla redazione privata. Nessuna modifica al backup 1.0. Collaudo PR prima del merge.

## Candidato SEO di produzione — 4 dicembre 2026

Configurazione indicizzabile true esclusivamente nel ramo di collaudo; 26 pagine con canonical e og:url sul dominio ufficiale, sitemap e robots di produzione. Le pagine pubbliche di accesso redazionale sono semplici gateway senza materiali riservati. Il workflow rigenera e confronta SEO e contenuti; il pacchetto ZIP protetto rimane disponibile solo in configurazione anteprima. I test SEO continuano a verificare entrambe le configurazioni su copia temporanea. Nessun deployment autorizzato; PR in bozza. CNAME sul main verificato: www.generazioniinsieme.org. Base di ripristino main: 56cdd268c18271083ce9b59372f90405e4408016. Esito del nuovo collaudo da acquisire prima del rilascio.

## Chiusura delle autorizzazioni residue — 4 dicembre 2026

L'utente ha confermato esplicitamente autorizzazione alla pubblicazione di testi, fotografie, lettere e documenti; validazione definitiva dei dati istituzionali e sedi; verifica manuale dell'accessibilità; verifica dei permessi individuali della redazione privata; accettazione della consultazione manuale dei bandi di Roma Capitale. Conferme registrate come dichiarazioni dell'utente, non come nuove verifiche indipendenti. Si procede alla preparazione SEO e al collaudo del candidato, senza autorizzazione al merge o deployment. Base main per eventuale ripristino: 56cdd268c18271083ce9b59372f90405e4408016 (da ricontrollare immediatamente prima del rilascio). Conservare il CNAME di produzione. Le precedenti annotazioni di attesa delle cinque conferme sono superate da questa registrazione.

## Chiusura delle verifiche privacy — 4 dicembre 2026

L'utente ha comunicato esplicitamente che il titolare ha esaminato e approvato l'informativa privacy versione 1.0, che sono stati verificati i ruoli dei fornitori e le garanzie applicabili ai trasferimenti dei dati, l'assenza dell'obbligo di nominare un DPO e i cookie e le richieste di rete effettive. Tali conferme sono registrate come dichiarazioni dell'utente, non come certificazione indipendente o verifica documentale dei contratti. Il commit 77465ac67e44129cce60cbb9ac2f54b84b52b72e rimuove esclusivamente l'avviso di attesa approvazione dal testo privacy. Collaudi precedenti n. 50 (47358336133) e fonti n. 43 (47358336120) conclusi con successo; resta da verificare il collaudo del nuovo commit. Questa sezione aggiorna e supera le precedenti annotazioni di attesa delle quattro conferme privacy. Restano aperte le altre verifiche di rilascio, inclusi permessi individuali della redazione, autorizzazioni sui contenuti, accessibilità manuale, validazione delle sedi e decisione sulle fonti non disponibili. Nessuna autorizzazione al merge o alla pubblicazione dedotta. Nessuna modifica al main, DNS o indicizzazione.

## Informativa privacy v1.0 — 4 dicembre 2026

L'utente ha confermato esplicitamente le sette impostazioni organizzative proposte: gestione email da presidente e collaboratori autorizzati; conservazione delle richieste per 12 mesi dalla conclusione salvo necessità documentate; newsletter non attiva; nessuna comunicazione commerciale dei dati; DPO non nominato se non obbligatorio; fotografie e video previa verifica dei diritti e della base giuridica; gestione soci separata dal sito pubblico. Restano confermati gli incarichi tecnici e redazionali precedentemente comunicati. Versione 1.0 predisposta nel commit ee587e1f52ff0cf7b400214aa2ffd7932a776982. Le conferme organizzative non equivalgono a un'approvazione formale del testo da parte del titolare. Prima del rilascio verificare obbligo di nomina DPO, ruoli e condizioni dei fornitori, trasferimenti effettivi e garanzie, permessi individuali, comportamento effettivo di cookie e richieste di rete. Il testo resta candidato alla pubblicazione. I workflow qualità n. 48 (47357557690) e fonti n. 41 (47357557764) precedenti sono risultati success; nuovo collaudo necessario per v1.0. Nessuna modifica al main, DNS o indicizzazione.

## Ripartizione degli incarichi — 4 dicembre 2026

Indicazioni esplicite dell'utente: Pietro Fazio gestisce la parte tecnica, lo sviluppo e la manutenzione; Paolo Terrinoni e Pietro Fazio gestiscono la redazione riservata e i contenuti. Generazioni Insieme APS resta titolare del trattamento. La bozza privacy (sezione 7) è stata aggiornata nel commit 0d8f5cc748732a4cd001ac160ffc4ec88dd93ec6. La visibilità privata del repository redazione-generazioni-insieme è stata verificata direttamente via GitHub. Non sono stati modificati né verificati individualmente i permessi dei due incaricati; formalizzazione degli incarichi, istruzioni privacy, accessi individuali e prove di revoca restano da completare. Nessuna approvazione integrale dell'informativa dedotta da questa conferma. Restano da definire gestione della posta e conservazione, eventuali servizi ulteriori e DPO, ruoli dei fornitori e trasferimenti, nonché le restanti verifiche di rilascio. Nessun merge, indicizzazione o modifica alla produzione.

## Collaudo SEO n. 45 — dominio ufficiale

Commit verificato: 8548eb2bda0e8ea728a16d2bf868a9c43259cf01. [Qualità n. 45](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/47353265708): quattro job riusciti (verifica, audit accessibilità e risorse, Firefox, WebKit); step dei test SEO e sicurezza, Chromium e creazione anteprima riusciti. Il nuovo test esercita canonical, og:url, sitemap senza duplicati, robots e ripristino delle protezioni esclusivamente in copia temporanea. [Fonti n. 38](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/47353265681): job riuscito; l'esito aggregato non certifica la disponibilità di ogni fonte. Verificati gli esiti dei singoli step, non i log integrali. 

### Sequenza di rilascio controllato

1. Approvazione documentata della privacy da parte del titolare, verifiche manuali residue di accessibilità, contenuti, sedi e permessi; decisione sulle fonti non disponibili.
2. Solo dopo tali verifiche e autorizzazione alla preparazione di produzione, impostare indicizzabile true e generare canonical, sitemap e robots con scripts/configura-seo.py. Adeguare il test di anteprima alle condizioni di rilascio mantenendo i controlli in copia temporanea.
3. Nuovo collaudo integrale del candidato; controllare integrabilità della PR, preservare il CNAME sul main, registrare il commit di produzione precedente per eventuale ripristino.
4. Autorizzazione esplicita al merge e deployment; verificare il deployment Pages e HTTPS, redirect, canonical, sitemap, navigazione e risorse sul dominio reale.
5. Configurare Search Console e inviare la sitemap solo dopo la verifica della versione definitiva pubblicata.

Nessun cambio al main, DNS o indicizzazione in questa fase. Nessuna approvazione privacy o autorizzazione di rilascio dedotta dai test.

## Aggiornamento operativo — 4 dicembre 2026

- Dominio ufficiale https://www.generazioniinsieme.org acquistato presso DominiOK; importo 20,73 EUR e scadenza visualizzata 29 novembre 2027. Account associativo e 2FA attiva, verifica proprietà GitHub e controllo DNS riusciti secondo le schermate dell'utente. HTTPS e raggiungibilità confermati dall'utente, non verificati indipendentemente in questa sessione.
- GitHub Pages pubblica dal branch main; la versione PREMIUM ELITE resta nel branch di collaudo. Conservare CNAME e TXT di verifica. Nessun ulteriore intervento DNS previsto.
- Commit 13dbadb2c750896f091220d6fdf2393ad383a1ba: dominio HTTPS impostato in dati/sito.json, indicizzabile false. [Qualità n. 42](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/47351660081) e [Fonti n. 35](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/47351660039) concluse con successo, verificato via GitHub; dettaglio dei job e riserve sulle fonti da esaminare.
- Commit 3700d73b47d360cb55964e919e8394b974b68104: bozza privacy aggiornata per dominio, registrar e DNS; nuovo collaudo necessario. Approvazione del titolare, ruoli fornitori, trasferimenti, conservazione e verifica effettiva dei cookie ancora aperti.
- Le conferme istituzionali e il riscontro RUNTS del 1 dicembre restano quelli documentati nelle sezioni successive. Nessuna nuova approvazione implicita.
- Prima del rilascio: verifiche manuali di accessibilità, contenuti e sedi, accessi redazionali, riserve fonti, privacy; generazione SEO definitiva solo previa autorizzazione, nuovo collaudo, autorizzazione esplicita al merge e deployment. Nessuna pubblicazione della nuova versione autorizzata.

## Conferme istituzionali dell'utente — 1 dicembre 2026

L'utente ha confermato esplicitamente sede legale e recapiti già presenti nel portale: Viale Carlo Felice 101, 00185 Roma; telefono 06 77590895; email generazioniinsieme@virgilio.it; PEC generazioniinsieme@arubapec.it. Ha inoltre confermato il presidente e rappresentante legale Paolo Terrinoni e l'intero Consiglio direttivo riportato nel sito: Giancarlo Tesone (vicepresidente), Maurizio Pecatelli (segretario), Maurizio Todaro, Fiorella Terrinoni, Pietro Fazio e Massimo Di Franco (consiglieri). Conferme dell'utente, non verifica indipendente di delibere o dei corrispondenti campi RUNTS. Nessuna autorizzazione fotografica, privacy, amministrativa o al rilascio implicita.

La sede legale e i recapiti sono confermati; non è stata confermata l'apertura operativa al pubblico, né la posizione cartografica puntuale. L'indicatore della mappa resta prudenzialmente grigio, in attesa di verifica dell'operatività. Nessuna nuova sede aggiunta. Aggiornati i contenuti del sito e la fonte dati delle sedi, senza modificare indirizzi o nominativi.

Il precedente [collaudo tecnico](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46736517128) relativo al commit `7b279e66ba40916d3a0406b711fcab8ca0e1e694` è concluso con quattro job superati; audit 54 stati, zero violazioni automatiche, superamenti budget ed errori. [Verifica fonti](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46736517139) superata con riserva su Roma. Le nuove modifiche richiedono un nuovo collaudo. Nessun merge, deployment o spesa autorizzata.

## Riscontro della scheda individuale RUNTS — 1 dicembre 2026

Evidenza: schermata del portale ministeriale trasmessa dall'utente nella sessione di progetto, con data 1 dicembre 2026 visibile sul dispositivo. Denominazione: GENERAZIONI INSIEME UNITI TRA PASSATO E FUTURO ASSOCIAZIONE DI PROMOZIONE SOCIALE; codice fiscale 96626670580; repertorio 154761; iscrizione e iscrizione nella sezione in data **7 luglio 2025**; atto costitutivo 8 maggio 2025. La determinazione regionale G08480 del **3 luglio 2025** è distinta dalla data effettiva di iscrizione. Il precedente limite relativo alla mancata acquisizione della scheda individuale è superato per i campi visibili nella schermata. Non si tratta di una visura integrale scaricata o di una verifica diretta in tempo reale via API. Recapiti, sede e direttivo non sono visibili nella porzione trasmessa e restano da confermare. Nessuna approvazione privacy, dei permessi o del rilascio presunta. La schermata originale non viene pubblicata nel repository; si registrano soltanto i dati istituzionali pertinenti.

La pagina Trasparenza e i test browser sono aggiornati per distinguere le date e riportare la verifica datata, mantenendo la fonte ufficiale e il blocco del rilascio. Nuovo collaudo necessario.

## Riferimento tecnico precedente — 1 dicembre 2026

**Versione tecnica di riferimento:** `3a2da3a341c3be9b051abfdf27358a368096c15d`. Anteprima non approvata; merge e deployment non autorizzati.

- [Collaudo tecnico](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46732340143): quattro job riusciti; 23 test unitari, 26 pagine HTML, 899 riferimenti senza errori, 54 stati axe-core, zero violazioni automatiche, superamenti budget ed errori. Controlli geometrici di Trasparenza superati a 320, 390, 768 e 1440 px sui tre motori.
- [Verifica fonti](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46732339912): successo con avviso di verifica parziale; 8 test superati, Lazio 10 e Aprilia 2 segnalazioni, Roma non verificabile automaticamente. Consultazione manuale ancora da accettare esplicitamente.
- [Anteprima integrale](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46732340143/artifacts/15532509140): 58 risorse, integrità verificata dal workflow. [28 schermate](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46732340143/artifacts/15532679157) · [audit](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46732340143/artifacts/15534561548). Scadenza 8 dicembre 2026.
- Revisione visiva riportata nella sessione di progetto: due schermate della nuova Trasparenza a 1440 e 390 px, scheda RUNTS a tutta larghezza, documenti sottostanti e titolo mobile leggibile; nessuna ulteriore rifinitura necessaria individuata. Non equivale a revisione integrale di tutte le pagine né a prova su dispositivi reali.
- Verifica via API GitHub della redazione separata: repository privato, Pages disabilitato, fork disabilitato. Un account già noto al progetto dispone di permesso amministrativo; adeguatezza al principio del minimo privilegio, inventario completo delle autorizzazioni e prove di accesso/revoca ancora da verificare. Nessuna modifica ai permessi. Identificativo dell'account non ripetuto nella documentazione del sito.
- Iscrizione storica RUNTS documentata; posizione attuale, dati associativi, privacy, diritti sui contenuti, accessibilità manuale e dominio ancora da validare. Nessuna approvazione presunta.

Questo aggiornamento è esclusivamente documentale e non modifica il sito collaudato. Le sezioni successive conservano le evidenze storiche e non sostituiscono questo riferimento. Nessun merge, deployment o spesa autorizzata.

## Storico collaudo scheda Trasparenza — 1 dicembre 2026

**Versione tecnica storica verificata:** `54b928758cb49f840490cc6f38514c6f55e8db49`. [Collaudo tecnico](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46729887783): quattro job riusciti; 23 test unitari, 26 pagine, 899 riferimenti senza errori, 312 verifiche responsive sui tre motori, 54 stati axe senza violazioni automatiche o superamenti budget. [Verifica fonti](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46729887829): successo con avviso di verifica parziale; consultazione manuale Roma ancora necessaria.

[Anteprima integrale](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46729887783/artifacts/15531777876): 58 risorse, integrità verificata dal workflow. [Audit](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46729887783/artifacts/15531823958). [Schermate](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46729887783/artifacts/15532057831): archivio acquisito e inventario verificato, 26 PNG, nessuna schermata di Trasparenza. Scadenza artefatti 8 dicembre 2026.

Scheda RUNTS integrata nella pagina Trasparenza con riscontro storico e avviso sulla posizione attuale non verificata. Per completare la revisione visiva si aggiungono screenshot di Trasparenza a 1440 e 390 px e test di presenza degli estremi e dell'avviso. Nuovo ciclo da acquisire; nessuna modifica alle pagine o alle protezioni. Restano aperte visura attuale, approvazioni istituzionali e privacy, permessi, prove manuali e dominio. Nessun merge, deployment o spesa autorizzata.

**Aggiornamento:** 1 dicembre 2026  
**Stato:** anteprima non approvata; nessun merge o nuovo deployment autorizzato.

## Quadro consolidato al 1 dicembre 2026 — versione di riferimento

**Commit tecnico collaudato:** `675f1d98e183005387e547809ef6fe5eb2d9ef6f`. Stato: anteprima non approvata; nessun merge o deployment autorizzato.

- [Collaudo tecnico](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46727217260): quattro job riusciti; 23 test unitari, 26 pagine HTML, 899 riferimenti senza errori, 312 verifiche responsive (104 ciascuna su Chromium, Firefox e WebKit), 54 stati axe-core con zero violazioni automatiche, superamenti budget ed errori di esecuzione.
- [Verifica fonti](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46727217219): successo con avviso di verifica parziale; 8 test superati. Lazio 10 e Aprilia 2 segnalazioni da verificare; Roma non verificata automaticamente, consultazione manuale necessaria. Nessun aggiramento delle restrizioni; aggiornamento giornaliero mantiene l'esito non zero per fonte indisponibile.
- Rifiniture: riquadro Contatti compatto, titolo della mappa mondiale adattivo, messaggio dell'archivio fotografico privo di immagini autorizzate. Revisione visiva riportata nella sessione di progetto: sei schermate delle tre pagine (1440 e 390 px), senza anomalie bloccanti rilevate; le altre venti schermate del pacchetto aggiornato non sono state riesaminate individualmente.
- [Anteprima integrale](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46727217260/artifacts/15531620471): 58 risorse, integrità verificata dal workflow. Digest ZIP esterno dichiarato da GitHub: SHA-256 `8e191cd21b4cd4a5b96e84ab4807c3e5e574ce300e6a936f5202ce2a473f8a9c`. [Schermate](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46727217260/artifacts/15531610505) · [Audit](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46727217260/artifacts/15532381272). Scadenza 8 dicembre 2026. Non è un rilascio pubblico.
- Configurazione di anteprima: dominio vuoto, indicizzazione disabilitata. Redazione separata privata, Pages e fork disabilitati (verifica precedente nella sessione); permessi individuali da validare. Noindex non equivale a riservatezza.
- Nessuna conferma istituzionale ricevuta; nessuna rettifica indicata. Non dedurre approvazioni dal superamento dei test.

## Riscontro istituzionale RUNTS — 1 dicembre 2026

L'elenco ufficiale dei provvedimenti della Regione Lazio riporta la determinazione **G08480 del 3 luglio 2025**, relativa all'iscrizione nella sezione Associazioni di Promozione Sociale del seguente ente:

- Denominazione riportata nell'atto: GENERAZIONI INSIEME UNITI TRA PASSATO E FUTURO ASSOCIAZIONE DI PROMOZIONE SOCIALE.
- Codice fiscale: 96626670580.
- Repertorio RUNTS: 154761.

Fonti: [elenco regionale del 12 dicembre 2025, pagina 27](https://www.regione.lazio.it/sites/default/files/2025-12/Estrazione-provvedimenti-2025-12122025.pdf#page=27) e [elenco regionale del 28 gennaio 2026, pagina 1503](https://www.regione.lazio.it/sites/default/files/2026-01/Estrazione-provvedimenti-2025-28012026.pdf#page=1503).

Riscontro documentale storico acquisito dal testo indicizzato degli elenchi istituzionali; apertura integrale e acquisizione della schermata PDF non riuscite. Non costituisce visura aggiornata al 1 dicembre 2026. La permanenza nel registro, eventuali variazioni e i dati attuali devono essere verificati nel [portale ufficiale RUNTS](https://servizi.lavoro.gov.it/runts/it-it/Ricerca-enti). Recapiti, sede e direttivo non sono certificati da questi elenchi. Nessuna approvazione del titolare presunta.

L'identità grafica Generazioni Insieme APS rimane invariata. Integrazione esclusivamente documentale, nessuna modifica alle pagine HTML o alla versione tecnica collaudata, nessun merge o deployment.

### Registro delle verifiche residue

| Area | Evidenza richiesta | Stato |
| --- | --- | --- |
| Identità e RUNTS | Scheda ministeriale trasmessa il 1 dicembre 2026; determinazione G08480 del 3 luglio 2025, iscrizione 7 luglio 2025 | Riscontro acquisito per i campi visibili; dati ulteriori da confermare |
| Sede e recapiti | Conferma esplicita dell'utente del 1 dicembre 2026 | Confermati; apertura operativa da verificare |
| Direttivo | Conferma esplicita dell'utente del 1 dicembre 2026 | Confermato dall'utente |
| Contenuti e sedi | Diritti, liberatorie, statuto/PDF, coordinate e sedi confermate | Aperto |
| Privacy | Approvazione titolare, fornitori, ruoli, trasferimenti e conservazione | Aperto |
| Redazione | Elenco autorizzati, permessi, prove accesso/revoca e app locale | Aperto |
| Accessibilità | Tastiera, screen reader, zoom 200%, dispositivi reali, PDF; revisione visiva residua | Aperto |
| Bandi Roma | Accettazione esplicita della consultazione manuale | Aperto |
| Rassegna | Attualità delle fonti e autorizzazioni RSS prima di eventuale attivazione | Aperto |
| Dominio | Conferma dominio HTTPS e SEO definitiva | Aperto |
| Rilascio | Autorizzazione esplicita distinta per merge e deployment | Non autorizzato |

I test automatici non costituiscono certificazione di conformità GDPR, WCAG o sicurezza. Nessun servizio a pagamento attivato. Questo aggiornamento riguarda esclusivamente documentazione; non modifica la versione tecnica sopra identificata.

## Evidenze storiche verificate (versioni precedenti)
- [Qualità n. 20](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46652490222), commit a172ec3dd1305436930f936c2b1a844e03b5d68b: quattro job riusciti; 15 test unitari, 26 pagine, 954 riferimenti, 312 verifiche responsive Chromium/Firefox/WebKit, 54 stati axe-core senza violazioni automatiche o superamenti del budget, 26 pagine e 8 fixture di sicurezza senza errori.
- Tre schede nel catalogo pubblico e 24 pagine nell'indice. Nessun modello operativo nel nuovo pacchetto pubblico.
- [Anteprima integrale n. 20](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46652490222/artifacts/15490980671): 58 risorse, integrità verificata dal workflow. Artefatto con scadenza 8 dicembre 2026. Non è il sito in produzione.
- Mappa: test automatici passati per indicatore rosso della sede aperta fittizia, indicatore grigio, filtro e selezione delle schede. Nessuna sede fittizia conservata nei dati reali. Roma resta da validare.
- [Fonti n. 13](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46652489018): esito negativo per redirect robots.txt verso sso.comune.roma.it. Consultazione manuale disponibile; non aggirare le restrizioni né dichiarare automaticamente un bando aperto.
- Le evidenze citate riguardano il commit indicato, non sostituiscono il nuovo ciclo di collaudo dopo le modifiche successive.

## Redazione e modulistica
La redazione è un repository GitHub privato con accesso individuale autorizzato; non è un CMS web indipendente. L'app locale è un singolo HTML, senza invii automatici né cifratura delle copie locali. Cinque RTF con logo incorporato, commit privato dcdead2; i precedenti rapporti di prova non certificano la nuova applicazione. Da verificare apertura locale, esportazione e stampa sui dispositivi effettivi. Nuovo modulo privato per richiesta di sedi e scheda di validazione, commit d27c0d5; non è stata inviata alcuna richiesta reale e la resa del modulo nell'interfaccia autenticata resta da verificare.
I cinque HTML e cinque RTF operativi sono stati rimossi dalla versione pubblica; lo statuto resta in Trasparenza. Le copie precedenti e la cronologia pubblica non sono revocate. Non considerarli segreti.

## Verifiche e decisioni da parte dei responsabili autorizzati

| Area | Da confermare prima del rilascio |
| --- | --- |
| Identità associativa | Denominazione, codice fiscale, iscrizione RUNTS e titolo APS |
| Recapiti | Sede, telefono, email e PEC effettivamente autorizzati |
| Organizzazione | Cariche e nominativi del direttivo, sedi italiane e internazionali |
| Mappa | Validare Roma, coordinate indicative, autorizzazioni e provenienza della base cartografica; nessuna sede non confermata in rosso |
| Contenuti | Diritti su foto, logo, copertine; segnaposto; intervista e attribuzione; statuto e relativi dati/metadati |
| Privacy | Titolare, fornitori, ruoli, trasferimenti, retention, accessi, cookie e servizi effettivi; approvazione dell'informativa aggiornata |
| Redazione | Account individuali, prova degli accessi e revoche, procedure di consegna; niente materiali reali prima della validazione |
| Accessibilità | Test manuale tastiera, screen reader, zoom 200%, contrasto (inclusa fotografia Home), dispositivi reali, PDF |
| Bandi | Decisione sulla limitazione della fonte Roma, verifica delle scadenze e ammissibilità |
| Dominio | Dominio canonico ufficiale, DNS/HTTPS, SEO e verifiche su hosting reale |
| Rilascio | Esplicita autorizzazione distinta per merge e deployment; verifica successiva del dominio reale |

Non inserire dati personali superflui, documenti riservati o credenziali nel repository pubblico. Il noindex non è una barriera di accesso. Non attivare variabili di pubblicazione o PR automatiche senza verifica e autorizzazione. Nessun servizio a pagamento attivato. I test non costituiscono certificazione GDPR, WCAG, sicurezza o Core Web Vitals reali.

## Consultazione dell'anteprima

Dalla pagina dell'ultimo workflow riuscito scaricare l'artefatto `anteprima-integrale-non-pubblicata`, estrarre anche lo ZIP interno, leggere LEGGIMI.txt. Il server HTTP locale richiede Python 3 già disponibile. Il portale non modifica il sito in produzione. Per revisione grafica sono disponibili le immagini desktop e mobile del workflow. Non distribuire il pacchetto come versione approvata.

## Ultimo intervento
Allineate le istruzioni pubbliche al file HTML autonomo con logo incorporato, aggiunto accesso al modulo privato per le nuove sedi e relativo controllo browser. Nuovo collaudo da acquisire. Lo storico dettagliato è conservato in COLLAUDO-FINALE.md e nella cronologia Git.

## Rassegna esterna
Aggiunta la selezione Terzo Settore in primo piano: notizie esterne datate, sintesi originali e collegamenti alle fonti. Carosello locale controllabile, nessun nuovo tracciamento. Prima selezione 1 dicembre 2026, manutenzione redazionale necessaria; non è un feed in tempo reale. Procedura in GUIDA-RASSEGNA-TERZO-SETTORE.md. Nuovi test da acquisire. Il collaudo n. 21 precedente è riuscito.

## Esito rassegna
- [Qualità n. 22](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46657751420), commit 6eab20d1b25a8349e17d349888ae7a7de3e0c6a4: quattro job riusciti; 15 unit test, 312 verifiche layout, 54 stati axe senza violazioni automatiche o superamenti budget, 26 pagine e 956 riferimenti, anteprima di 58 risorse. Avanzamento manuale, rotazione con clock di prova, pausa/ripresa e preferenza movimento ridotto superati sui tre motori. Nei log del server HTTP locale compaiono avvisi BrokenPipeError da richieste interrotte, senza fallimenti dei job. Fonte Roma ancora negativa nel controllo n. 15. Verifica delle notizie il 1 dicembre 2026: sostituita la scheda non recuperabile con notizia originale verificata sulla conclusione di Modena capitale del volontariato; nuovo collaudo necessario. Nessuna pubblicazione.
La rassegna resta a manutenzione editoriale, non feed live. Prima del rilascio verificare di nuovo pertinenza, date e raggiungibilità delle fonti.

## Ultima verifica del sistema editoriale
- [Qualità n. 24](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46663832179), commit 24b2beb2c479bd08c338f9b90b4242891f911407: quattro job riusciti; 22 test unitari (7 della rassegna), 312 verifiche layout, 54 stati axe senza violazioni automatiche o superamenti budget, 26 pagine e 956 riferimenti, anteprima di 58 risorse. Avvisi BrokenPipeError del server locale senza fallimento dei job. Raccolta RSS non attiva, verifica reale dei feed ancora necessaria; fonte bandi Roma negativa nel controllo n. 17. Modulo proposte rassegna salvato nel repository privato (295175e); aggiunto collegamento dal pannello Redazione, test del collegamento e controllo di esclusione dei dati editoriali dal pacchetto. Nessuna proposta privata trasferita; accesso autenticato e invio reale da verificare. Nuovo ciclo di collaudo necessario. Nessuna pubblicazione.
Prima del rilascio confermare attualità delle notizie, accessi privati e condizioni di utilizzo dei feed; attivazione periodica separata e non autorizzata per ora.

## Revisione 26 — Home, rassegna, accesso privato
Trasferimento delle correzioni dell’anteprima locale approvata dall’utente: fotografia intera, rassegna subito dopo la presentazione, correzione timer e stato visibile, ingresso unico al login GitHub. Le vecchie pagine sono soltanto accessi informativi; nessun modulo operativo o credenziale nel sito. Conferma GitHub dell’obbligo 2FA e dei metodi sicuri il 1 dicembre 2026, documentata dalla schermata dell’utente. Il test InPrivate ha restituito 404 per l’archivio privato; accesso amministrativo verificato, elenco completo dei permessi ancora da validare. L’account operativo Sinergiesrl è stato autorizzato per il solo ramo associativo; nessuna modifica alle altre organizzazioni. I precedenti commit pubblici e copie scaricate non sono protetti retroattivamente. Il collaudo 25 è riuscito dopo riesecuzione dei job inizialmente bloccati dall’installazione dipendenze; nuovo ciclo necessario per revisione 26. Fonte Roma e autorizzazioni RSS restano aperte. Nessun merge, deployment o spesa.

## Collaudo 26 — due tentativi e adeguamento dell’ambiente
Run 46701731686: Chromium e Firefox 104 layout ciascuno, 22 test unitari, 54 stati axe senza violazioni automatiche o superamenti budget, 26 pagine e 899 riferimenti senza errori, anteprima 58 risorse. WebKit interrotto due volte prima dei test a causa della durata del download delle dipendenze Ubuntu (limite 10 minuti; secondo tentativo 137 MB previsti, download molto lento da us-west-2.ec2.archive.ubuntu.com). Per il solo job matrice Firefox/WebKit si usa l’immagine ufficiale Playwright Python v1.57.0-noble con browser e dipendenze preinstallati, pacchetto Python della medesima versione, timeout 25 minuti, runner standard pubblico. Nessun test soppresso, nessun accesso a servizi a pagamento aggiunto; l’immagine è fissata per versione ma non per digest. Il nuovo ambiente deve essere validato dal prossimo run. Rimangono controllo manuale di accessibilità, fonte Roma non verificabile automaticamente, autorizzazioni RSS e validazioni istituzionali. Nessun merge o deployment.

## Collaudo 27 — correzione avvio Firefox
Run 46713920697: WebKit e Chromium 104 layout ciascuno, 22 unit test, 54 stati axe senza violazioni automatiche o superamenti budget, 26 pagine e 899 riferimenti senza errori, anteprima 58 risorse. Firefox non ha eseguito alcun test: il log indica che il processo root usa HOME=/github/home di proprietà di pwuser e raccomanda HOME=/root. Impostato HOME=/root esclusivamente nello step di esecuzione dei test della matrice Playwright; nessuna modifica a sandbox, permessi, pagine o test. La correzione richiede un nuovo collaudo. Fonte bandi Roma ancora negativa (run 46713920659); Lazio 10 e Aprilia 2 segnalazioni da verificare. Rimangono verifiche manuali di accessibilità, autorizzazioni RSS e validazioni istituzionali. Nessun merge, deployment o spesa.

## Collaudo 28 — esito completo e verifica menu mobile
[Run 46715614298](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46715614298), commit c6d99d3e5507420a28b7a926a4386e07d9b46074: quattro job riusciti; 312 verifiche responsive (104 per Chromium, Firefox e WebKit), 22 test unitari, 54 stati axe, zero violazioni automatiche e superamenti budget; 26 pagine, 899 riferimenti senza errori, 58 risorse. [Anteprima integrale](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46715614298/artifacts/15524227675), SHA-256 dello ZIP esterno verificato 32ffa486c80c03a0369b059ae50a0ae73245826a8b2ad90b4fe1e2eb47c9d248, scadenza artefatto 8 dicembre 2026. Rapporto axe originale esaminato: una regola incompleta color-contrast per .hero-copy > .eyebrow, h1 e .lead, in index.html 390 menu-aperto; sfondo non determinabile per sovrapposizione. Simulazione locale Chromium con HTML/CSS/JS e immagini in memoria (navigazione HTTP bloccata nell'ambiente): confermata sovrapposizione; prova CSS con menu nel flusso e header non fisso fino a 1100 px, senza sovrapposizione; apertura da tastiera, Tab, freccia verso sottomenu ed Escape verificati; controlli combinati testo grande/alto contrasto senza overflow a 320,390,720,1440 px. La modifica si applica al menu comune delle 26 pagine; desktop invariato. Aggiunto controllo geometrico browser a 320,390,768 px e allineata guida rassegna. Nuovo collaudo necessario; screen reader, zoom reale, PDF e dispositivi reali ancora da verificare. Fonte Roma non verificabile (timeout nel run 46715614162); nessun aggiramento, nessuna raccolta RSS abilitata. Validazioni istituzionali e autorizzazione esplicita al rilascio ancora necessarie. Nessun merge, deployment o spesa.

## Collaudo 29 — esito completo e distinzione delle procedure
[Qualità sito n. 29](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46718339812), commit 473a4ec69f1914487b844022072c71ace9b54d5c: quattro job riusciti; 312 verifiche responsive (104 per motore), 22 test unitari, 26 pagine e 899 riferimenti senza errori, 58 risorse integre. Audit: 54 stati, zero violazioni automatiche, superamenti budget o errori; nei log non risultano regole incomplete da verificare manualmente. Il controllo geometrico del menu mobile è superato sui tre motori. [Anteprima integrale](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46718339812/artifacts/15524667362), [rapporto audit](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46718339812/artifacts/15526451905), scadenza 8 dicembre 2026. La [verifica fonti bandi n. 22](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46718339853) rimane negativa per redirect robots.txt di Roma verso host sso non autorizzato; Lazio 10 e Aprilia 2 segnalazioni da verificare. Aggiunto run-name distinto ai due workflow per evitare che entrambi mostrino il titolo della PR. Nessuna modifica ai controlli, condizioni di attivazione, permessi, criteri di esito o file del sito. Non è una certificazione di conformità: restano verifiche manuali su dispositivi reali, screen reader, PDF, approvazioni istituzionali, privacy, accessi e dominio. Fonte Roma da consultare manualmente e RSS non abilitato. Nessun merge, deployment o spesa. Nuova esecuzione dei workflow da acquisire.
