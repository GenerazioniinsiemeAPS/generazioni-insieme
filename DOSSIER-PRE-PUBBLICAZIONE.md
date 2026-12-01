# Dossier pre-pubblicazione — Generazioni Insieme APS

**Data di aggiornamento:** 1 dicembre 2026  
**Stato:** anteprima non approvata. Il mandato tecnico non autorizza il rilascio.

## Evidenze consolidate
- Commit collaudato: 9f39279f156c1998ebc4ae94dac7bf4e28ed1409.
- [Qualità n. 16](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46640304483): 4 job riusciti; 15 test unitari, 26 pagine e 955 riferimenti, 312 verifiche responsive sui tre motori, 64 stati axe-core, 31 pagine sottoposte ai controlli statici di sicurezza con 8 fixture. Zero errori automatici e superamenti del budget.
- Applicazione redazionale locale: 17 gruppi di controllo Chromium offline riusciti, rapporto nel repository privato. Accessi individuali, apertura file:// e uso reale da verificare.
- [Fonti n. 9](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/46640304556): Lazio 10 e Aprilia 2 segnalazioni potenziali; Roma non verificabile per redirect di robots.txt verso SSO. Consultazione manuale disponibile. Non dichiarare i bandi aperti senza controllo.
- Mappa internazionale dedicata soltanto a Generazioni Insieme APS; Roma indicata nei dati, recapiti da validare.

## Intervento successivo
Analizzato l'artefatto audit del collaudo n. 16: 7 stati con verifiche manuali (Contatti, Home, Mappa). Corretto il colore del pulsante Contatti e reso decorativo il simbolo del marcatore; nuovo audit richiesto. Contrasto del testo sulla fotografia della Home e altri aspetti manuali restano da verificare. Pacchetto di anteprima generato dal workflow senza pubblicazione: contiene risorse statiche, dati pubblici e istruzioni di avvio HTTP su loopback, non la redazione privata, workflow o cronologia Git. La generazione e l'integrità sono da confermare nel nuovo ciclo.

## Verifiche e decisioni da parte dei responsabili autorizzati

| Area | Da confermare prima del rilascio |
| --- | --- |
| Identità associativa | Denominazione, codice fiscale, iscrizione RUNTS e titolo APS |
| Recapiti | Sede, telefono, email e PEC effettivamente autorizzati |
| Organizzazione | Cariche e nominativi del direttivo, sedi italiane e internazionali |
| Contenuti | Diritti su foto, logo, copertine; segnaposto; intervista e attribuzione; statuto e relativi dati/metadati |
| Privacy | Titolare, fornitori, ruoli, trasferimenti, retention, accessi, cookie e servizi effettivi |
| Redazione | Account individuali, prova degli accessi e revoche, procedure di consegna; niente materiali reali prima della validazione |
| Accessibilità | Test manuale tastiera, screen reader, zoom 200%, contrasto, dispositivi reali, PDF |
| Bandi | Decisione sulla limitazione della fonte Roma, verifica delle scadenze e ammissibilità |
| Dominio | Dominio canonico ufficiale, DNS/HTTPS, SEO e verifiche su hosting reale |
| Rilascio | Esplicita autorizzazione distinta per merge e deployment; verifica successiva del dominio reale |

Non inserire dati personali superflui, documenti riservati o credenziali nel repository pubblico. Il noindex non è una barriera di accesso. Non attivare variabili di pubblicazione o PR automatiche senza verifica e autorizzazione. La redazione locale non è un CMS online multiutente. Nessun servizio a pagamento attivato. Non è una certificazione GDPR, WCAG o di sicurezza.

## Consultazione dell'anteprima
Dalla pagina del nuovo workflow scaricare l'artefatto `anteprima-integrale-non-pubblicata`, estrarre anche lo ZIP interno, leggere LEGGIMI.txt. Il server HTTP locale richiede Python 3 già disponibile. L'anteprima non modifica il sito in produzione. Per revisione grafica sono disponibili le immagini desktop e mobile del workflow. Non distribuire il pacchetto come versione approvata.

## Aggiornamento modulistica

La modulistica operativa è riservata, con cinque modelli nell'applicazione privata e logo circolare originale. Rimozione dei cinque HTML e cinque RTF dalla versione pubblica; lo statuto resta in Trasparenza. Il nuovo pacchetto pubblico non contiene i modelli. La cronologia del repository pubblico e le anteprime precedenti restano accessibili: non considerare segreti i modelli già distribuiti. La validazione funzionale privata e il nuovo ciclo pubblico devono essere acquisiti. Nessun merge autorizzato.
