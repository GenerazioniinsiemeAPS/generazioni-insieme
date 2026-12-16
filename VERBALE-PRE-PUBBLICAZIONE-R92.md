# Verbale tecnico conclusivo di pre-pubblicazione — R92.4

**Generazioni Insieme — WEB PREMIUM ELITE**  
Data: 15 dicembre 2026  
Esito: positivo con riserve documentate. Rilascio non autorizzato.

## Candidato e perimetro

Pull request 4, in bozza, da manutenzione/r91-codice-sorgente verso main.
Candidato collaudato: 62749aab0e6dacdb8ecd837bfb2478499422c070.
Produzione precedente: cbb1570b28b2d52958a08f46e2d857b6981f06ae.
Prima dell'archiviazione di questo verbale: 19 commit, 56 file modificati,
4 aggiunti, nessun file eliminato. La PR 3 è funzionalmente superata,
da non integrare separatamente. Area redazionale riservata esclusa.

## Attività e prove

Home semplificata, formattazione di 70 file (26 HTML, 2 CSS, 3 JS,
23 Python, 10 JSON, 5 YAML, 1 XML), commenti funzionali mirati in italiano,
manuale tecnico, sitemap riproducibile, Osservatorio bandi corretto.
Collaudo tecnico 76 e verifica fonti 69 positivi sul candidato indicato.
Undici test specifici bandi positivi. Cinque check positivi visibili
nella PR 4; la visualizzazione non dimostra un nuovo run dopo il cambio base.
Audit precedente 74: 26 pagine, 54 verifiche automatiche, zero violazioni
rilevate; verifica visiva di 28 anteprime relative a 14 pagine.
Regione Lazio e Comune di Aprilia automatici; Roma Capitale manuale.
Acquisizione parziale conserva eventuali dati precedenti e blocca
le proposte automatiche. Nessuna protezione di rete disattivata.

## Osservazioni residue

- Sede legale e recapiti confermati; accesso al pubblico e orari non verificati,
  esplicitamente dichiarati in dati/sedi.json. Non modificare senza conferma.
- Trasparenza: permane l'avviso relativo alle approvazioni istituzionali
  e alla verifica dei dati personali nello statuto PDF. Competenza
  dell'associazione; questo verbale non certifica tali adempimenti.
- Archivio fotografico: inserire soltanto immagini autorizzate.
- Audit automatico non equivale a certificazione GDPR, WCAG o sicurezza;
  revisione mirata dei commenti non equivale ad audit semantico integrale.
- Verificare i check sul candidato aggiornato con questo verbale,
  la base effettiva di integrazione e l'autorizzazione prima del merge.
- Dopo eventuale rilascio verificare HTTPS, dominio, pagine e monitoraggio
  bandi in produzione. Conservare il riferimento di ripristino precedente.

## Presidi

Codespaces arrestato all'ultima verifica; archiviazione residua possibile.
Nessuna variazione di budget, autorizzazioni o credenziali.
Nessun merge o deployment autorizzato da questo verbale.

Autorizzazione del soggetto competente: da acquisire.

## Addendum R93 — PREMIUM ELITE EXCELLENCE, 16 dicembre 2026

Candidato verificato: f3dc25d57bba7cb083fccb1e13a904b625e932c8, PR 5.
Collaudo 104 (run 49898122701): cinque job positivi. Fonti bandi 74 (run 49898122740): positivo.
Perimetro Jekyll: 59 file, zero mancanti, non autorizzati o differenti; SHA-256 verificati dal job 153777123856. Nessun deployment. Tema implicito disattivato.
Artefatti acquisiti: audit 17045574374 e anteprime 17045274617. Audit axe-core 4.14.1: 26 pagine, 158 stati, zero violazioni, errori o superamenti budget (massimo 698916 byte su 1572864). Colori forzati: 52/52 stati positivi in emulazione Chromium, non prova con tecnologia assistiva reale.
Anteprime: 52 PNG, 26 pagine a 1440 e 390 px, revisione panoramica. Modulistica e redazione hanno immagini identiche a entrambe le larghezze; sorgenti distinte con canonical rispettivi e titolo/descrizione di area riservata. Verificare intenzionalità editoriale. Non costituisce revisione visiva a piena risoluzione.
Statuto: originale invariato (SHA-256 77270327212dbf3593af54a90a81e4033d180af90666a67b2f2c2894a20ad2ec), 15 pagine senza testo estraibile, lingua/titolo/tag/StructTreeRoot assenti. Validazione istituzionale e documentale sospesa; necessarie verifica dati personali, trascrizione fedele e revisione accessibile. Nessuna certificazione WCAG.
CNAME: www.generazioniinsieme.org; DNS, HTTPS, impostazioni Pages effettive e ripristino operativo non verificati in questa sessione. Riferimento storico di produzione cbb1570b28b2d52958a08f46e2d857b6981f06ae da riconfermare. Restano le riserve istituzionali precedenti, verifica manuale con tecnologie assistive, controllo privacy e autorizzazione esplicita.
Esito: positivo per i controlli automatici del candidato indicato, rilascio sospeso. Questo addendum modifica solo il verbale escluso dal build; ricollaudare il nuovo commit. Nessun merge o pubblicazione.

## Addendum R93 — Final Release Gate, 16 dicembre 2026

Candidato 2dcb84534f4d4e1cfe303485dda9f51ebeb4292c: collaudo 105 (49899185017) cinque job positivi; fonti 75 (49899185116) positivo. Build: 59 file, zero mancanti, non autorizzati o differenti. PR 5 in bozza, non unita alla precedente verifica.
Evidenze fornite dal titolare (schermate Settings > Pages, 16 dicembre): sito indicato live su https://www.generazioniinsieme.org/, deploy da main / root, ambiente github-pages, DNS check successful, Enforce HTTPS selezionato. Nessuna modifica alle impostazioni. Tentativo indipendente di risoluzione e HTTPS dal runtime non riuscito (curl 6, host non risolto); non prova di guasto pubblico. Certificato, catena TLS e redirect HTTP da verificare da rete esterna.
Riferimenti Git riconfermati: main cbb1570b28b2d52958a08f46e2d857b6981f06ae; candidato 2dcb84534f4d4e1cfe303485dda9f51ebeb4292c. Backup storico 50968ed5bcca833e72d93160d01a994678d0bff2 verificato nella fase precedente. Prima del rilascio conservare snapshot del main e identificare il deployment effettivo. Rollback: bloccare ulteriori modifiche; in ramo separato preparare ripristino dell'albero del commit main sopra indicato, verificare diff e build con inventario appropriato alla versione ripristinata; ottenere autorizzazione, integrare tramite PR senza force push, verificare deployment, HTTPS e funzionalità. Non eseguito né simulato in questa fase. Nessuna garanzia di ripristino operativo.
Gate residui: TLS indipendente, prova rollback isolata, verifica manuale accessibilità e privacy, conferma intenzionalità pagine redazione/modulistica, validazione statutaria sospesa, autorizzazione istituzionale e al rilascio. Esito: HOLD, nessun merge o pubblicazione. Ricollaudare il nuovo commit documentale; verbale escluso dal build.

## Addendum R93 — Final Assurance Completion, 16 dicembre 2026

Collaudo 106 positivo (49900508501), fonti 76 positive. Candidato 28fd0e5531265a4d5c9e9d9233ea91ca51530c7b e main cbb1570b28b2d52958a08f46e2d857b6981f06ae riconfermati. Evidenze Edge fornite dal titolare: homepage HTTPS raggiungibile, connessione sicura, certificato CN www.generazioniinsieme.org, emittente Let's Encrypt YR2, validità 04/12/2026–04/03/2027, impronta SHA-256 visualizzata; zero cookie in uso sulla homepage di produzione. Non verifica TLS indipendente né audit cookie del candidato.
Revisione statica di redazione.html e modulistica.html: entrambe mostrano avviso di indisponibilità degli strumenti interni, senza collegamento operativo alla redazione privata nel markup esaminato; titoli e descrizioni Area riservata da allineare al contenuto pubblico, previa decisione editoriale. Informativa privacy consultata: descrive separazione redazione e assenza di profilazione; da verificare corrispondenza operativa e autorizzazioni. Non certificazione GDPR.
Rollback: riferimenti Git disponibili; build isolato non eseguito. Test manuali con tecnologie assistive non eseguiti. Validazione statutaria sospesa. Decisione NO-GO temporaneo; nessun merge o pubblicazione. Ricollaudare il nuovo commit documentale.

## Addendum R93 — Final Release Approval, 16 dicembre 2026

Collaudi 108/109 e fonti 78/79 success. Candidato 1c9726cde71d22dbe343a74e66b4ed48c62c8251; main cbb1570b28b2d52958a08f46e2d857b6981f06ae invariato. Run 109: 49903722818, cinque job positivi; 59 file, zero mancanti/non autorizzati/differenti, nessun deployment. Sicurezza statica: 26 pagine, 8 fixture, zero errori. Catalogo: nessun format operativo pubblico. Scaricati entrambi gli ZIP 17049650283 e 17049240568: CRC integro e SHA-256 coincidente con digest GitHub. Anteprime: 52 PNG (26 pagine, due larghezze), non tutte ispezionate visivamente. Audit JSON: 158 stati, 26 pagine, zero violazioni axe e budget superati; 52 stati colori forzati positivi. Statuto originale invariato; 15 pagine senza testo estraibile, lingua/titolo/tag/struttura mancanti; validazione sospesa. Nessuna certificazione WCAG o GDPR. Rollback operativo isolato non eseguito; verifiche manuali assistive e audit riservatezza integrale ancora aperti. TLS accettato da Edge, non verificato indipendentemente. Decisione NO-GO per il rilascio, nessun merge o pubblicazione. Ricollaudare questo aggiornamento documentale.
