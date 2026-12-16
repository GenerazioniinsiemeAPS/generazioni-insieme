# R93.4.6 — Verifica complementare accessibilita del portale (16 dicembre 2026)

Baseline: collaudo 99, commit 3ef4d1527feb513499398c3c67f4f09099ffdf7b, senza pubblicazione. Verificate le impronte Git blob di tutte le 26 pagine HTML rispetto al manifest del candidato collaudato. Controllo DOM statico delle 26 pagine: lingua italiana, un main e un h1, nessun salto in aumento della gerarchia di titoli principale, ID univoci e riferimenti aria-controls/aria-labelledby/aria-describedby e label for risolti. Tali controlli non sostituiscono le prove dinamiche o con tecnologie assistive reali.

Rinforzata la comprensibilita dei collegamenti isolati: 14 etichette visibili in Fonti bandi, Link utili, Sala stampa e Sedi; destinazioni (href) invariate. Adeguato anche il generatore delle pagine Bandi/Sedi, incluse future segnalazioni dinamiche, con nomi espliciti che conservano la dicitura visibile. Schede dinamiche ricerca, archivio, catalogo e mappa: nome accessibile Consulta seguito dal titolo della scheda e indicazione PDF quando applicabile; per i collegamenti alla mappa indicata la sede. Inserimento come testo letterale e nome accessibile, preservate le restrizioni sui percorsi locali e le etichette visibili. Riferimento: https://www.w3.org/WAI/WCAG22/Understanding/link-purpose-link-only.html (miglioramento oltre il requisito contestuale AA; non dichiarazione di conformita AAA).

Aggiunte 61 verifiche Playwright di presenza o nome accessibile per motore: 14 collegamenti statici x 4 larghezze e 5 prove dinamiche = 183 complessive previste. Preservati i controlli preesistenti. Sintassi Python/JavaScript positiva; verifiche sintetiche di nomi dinamici e restrizioni percorsi positive. Struttura DOM delle sezioni generate Bandi e Sedi identica al generatore aggiornato; indice di 23 voci aggiornato solo nelle quattro pagine interessate, con confronto parser lxml coincidente con le 23 righe HTML5 di baseline. L'esecuzione integrale del serializzatore ufficiale e dei browser reali non e disponibile nell'esecutore locale: affidata al collaudo 100. Nessuna certificazione WCAG presunta.

Statuto: validazione sospesa come richiesto, nessun intervento documentale. M01–M05 restano da completare con evidenze manuali reali; il collaudo 100 serve alla verifica delle nuove modifiche. Nessun merge, pubblicazione o modifica al ramo main.


## R93.4.7 — Consolidamento del collaudo 100 (16 dicembre 2026)

Run [49886650475](https://github.com/GenerazioniinsiemeAPS/generazioni-insieme/actions/runs/49886650475), commit `33ed57977f02767d100e3a81bec45d70f559f9e6`, 20:37:26–20:40:05 CET (2m 39s). **Success**, tutti i quattro job superati. Confermati dai log 61 prove dei nomi accessibili per ciascuno dei tre motori, 183/183 complessive; 120/120 segnaposto, 312 layout e 156 stati tastiera/spaziatura, zero errori. Audit axe-core: 158 stati con zero violazioni, zero incomplete, zero budget superati, zero errori; emulazione Chromium colori forzati 52/52. Non costituisce certificazione WCAG né una prova con screen reader reale.

Tutti e quattro gli ZIP scaricati: SHA256 coincidenti con digest API, CRC validi, provenienza dal commit 100 confermata.

| Artefatto | ID | Esito |
| --- | --- | --- |
| audit-accessibilita-risorse | 17041845109 | Tre JSON; esiti audit e colori forzati verificati |
| anteprime-premium-elite | 17041047411 | 52/52 PNG decodificabili; esaminate visivamente le quattro pagine mobile modificate |
| indice-ricerca-candidato-html5 | 17041480378 | 23 voci, 55.335 byte |
| indice-ricerca-excellence | 17040917614 | JSON identico byte per byte; SHA256 `f647215c7127eb26aa5e96fbfbc6b195b146b8b7db76fe4411c02c193725df91` |

### Anteprima locale completa (sola lettura)

Confrontato il manifest con il tree Git del commit 100: 54 risorse, 48 impronte invariate e sei aggiornate. Ripuntato il server locale al commit collaudato. Eseguiti nuovamente i tre test sintetici del server: positivi. Ricostruita inoltre una copia locale delle **54 risorse reali**, tutte verificate dal comando `--verifica`. Avviato il server vincolato a loopback per prova HTTP: 54/54 GET con contenuto e hash coincidenti, 54/54 HEAD senza corpo, intestazione noindex verificata sulle GET; root corretto, cinque percorsi non autorizzati rifiutati, Host esterno 403 e POST 501. Arrestato il server dopo le prove. Nessuna esposizione in rete. Il test locale completo HTTP non equivale a navigazione con browser o tecnologie assistive reali.

M01–M05 restano da completare con evidenze manuali. Per le verifiche di persona scaricare lo ZIP di questo aggiornamento del ramo Excellence, estrarre in una cartella privata, aprire PowerShell nella cartella estratta ed eseguire `py -3 scripts\avvia-collaudo-locale.py . --verifica`, poi `py -3 scripts\avvia-collaudo-locale.py .`; aprire http://127.0.0.1:8765/ e verificare commit 33ed579 e 54 risorse. Statuto: validazione sospesa come richiesto, nessun intervento documentale. Non avviare collaudo 101 per l'annotazione e il ripuntamento dell'anteprima. Nessun merge, pubblicazione o modifica al ramo main.
