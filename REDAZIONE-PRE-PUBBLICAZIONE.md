# Redazione — fase iniziale

La pagina redazione.html è un preparatore locale, non un CMS autenticato. Non carica file né conserva bozze. Il repository è pubblico: non inserirvi bozze riservate, dati personali non autorizzati o credenziali. Il catalogo pubblico si aggiorna tramite revisione tecnica e PR. Il futuro CMS deve usare autenticazione reale, archivio privato e permessi a minimo privilegio; nessuna chiave nel browser. Confermare disponibilità di un servizio gratuito e ruoli prima dell'attivazione.

## Percorso operativo proposto

- Bozze, file originali e autorizzazioni: archivio privato separato, non questo repository pubblico.
- Accesso redattori con account individuali e autenticazione reale; responsabile editoriale distinto dall'amministratore quando possibile.
- Solo contenuti approvati sono esportati nell'archivio pubblico con PR in bozza. Per le fotografie la scheda pubblica deve dichiarare autorizzazione alla pubblicazione e includere didascalia/alt; non caricare la liberatoria o altri dati personali nel repository pubblico.
- Prima del trasferimento verificare licenze, liberatorie, metadati EXIF, dimensioni e tipo effettivo del file; per i documenti controllare informazioni riservate, allegati e metadati. Non pubblicare file attivi non verificati.
- La redazione locale non è un'area autenticata. L'infrastruttura privata e i permessi di accesso non sono stati attivati. Nessun servizio a pagamento autorizzato.

## Redazione autenticata — configurazione da completare

L'organizzazione deve disporre di un repository GitHub **privato** distinto, proposto: GenerazioniinsiemeAPS/redazione-generazioni-insieme. Il connettore attuale non dispone dell'azione di creazione repository. Non usare il repository pubblico per le bozze. Verificare che l'organizzazione possa usare il repository privato senza costi aggiuntivi e applicare permessi individuali, autenticazione a due fattori e accessi minimi. Non inserire password, token o liberatorie in un repository pubblico. Il responsabile gestisce gli accessi e la revisione dei materiali. Il trasferimento dei file approvati resta manuale e soggetto a revisione; non esiste ancora un CMS autenticato integrato.

### Passaggio controllato al portale

1. Esportare dal preparatore locale una scheda JSON e conservarla nell'area privata; revisionare il contenuto e ottenere l'autorizzazione alla pubblicazione.
2. Preparare separatamente il file pubblico: rimuovere EXIF e altri metadati non necessari, verificare licenze e dati personali, controllare il file con strumenti antimalware. Per i PDF verificare anche contenuti attivi e allegati. I controlli del codice su firma ed estensione non equivalgono a una scansione di sicurezza.
3. Collocare esclusivamente il file già approvato nella copia di lavoro del ramo di collaudo: assets/archivio/ per fotografie, documenti/archivio/ per PDF o TXT, notizie/ per TXT UTF-8. Mai inserire gli originali privati.
4. Eseguire scripts/importa-scheda-approvata.py con --scheda, --id, --percorso e --approvato-per-pubblicazione. Senza --applica mostra soltanto la futura scheda. Usare --applica dopo il controllo, eseguire scripts/verifica-catalogo.py, quindi proporre la modifica tramite PR in bozza. Nessun merge automatico.
5. Il comando esclude il nome originale del file dalla scheda pubblica, ma non anonimizza il testo della scheda. Il redattore deve verificare manualmente tutto il testo.

## Bandi Roma Capitale — modalità complementare

Il portale istituzionale resta collegato. In assenza di accesso automatizzato autorizzato, il redattore può consultare direttamente l'avviso e registrarne titolo e URL con scripts/gestisci-bandi-manuali.py --fonte roma --titolo ... --url ... --conferma-consultazione, quindi eseguire scripts/genera-pagine.py. L'archivio manuale è indipendente dai risultati automatici e non viene sovrascritto dal monitoraggio. Le voci sono sempre «da verificare». La presenza di una voce non attesta apertura o ammissibilità. Il collaudo live resta obbligatorio e non viene disattivato.

## Configurazione effettiva del 1 dicembre 2026

Il repository privato `GenerazioniinsiemeAPS/redazione-generazioni-insieme` è stato creato e il collegamento ChatGPT–GitHub in lettura e scrittura è verificato. GitHub Issues è abilitato, Pages è disattivato e i fork sono disabilitati. Sono disponibili cartelle editoriali, cinque format, moduli di richiesta e istruzioni. Il portale di collaudo collega la redazione con normali link, senza incorporare risorse esterne e senza richiedere credenziali sul sito. La separazione non equivale a verifica dei permessi individuali o a conformità GDPR. Non è ancora un CMS indipendente; il trasferimento dei materiali approvati resta manuale.

## Applicazione redazionale locale

Disponibile nel repository privato: https://github.com/GenerazioniinsiemeAPS/redazione-generazioni-insieme/blob/main/strumenti/redazione-locale.html. La versione del blob 84f49c99ac4d75181ca4ce8bd40ede10218d1466 è stata collaudata con 17 gruppi di controllo in Chromium offline, caricando il sorgente identico nella pagina isolata (file:// bloccato dall'ambiente). Il rapporto è conservato in strumenti/COLLAUDO.md del repository privato. Il file va scaricato e aperto sul dispositivo; non salva automaticamente, non cifra e non trasferisce dati. Validare l'apertura reale, gli accessi, le procedure privacy e l'uso da parte dei redattori prima di trattare materiali reali. Il portale contiene solo un link al file protetto da GitHub. Nessun CMS condiviso online è attivo.
