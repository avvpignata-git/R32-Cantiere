# R33 · Estrazione di testo da PdfCraft per citazioni di pagina

**Esito:** su un PDF nativo fittizio di due pagine, il lettore testuale Rust effettivo di PdfCraft ha restituito le quattro righe esatte riscontrate da Poppler. La stessa frase “quindici giorni” appare ad entrambe le pagine e ha perfino lo stesso intervallo di glifi (18..33) in entrambe. Il numero di pagina è quindi indispensabile per distinguere i due riferimenti: testo e intervallo da soli non bastano.

| Pagina fisica | Intervallo di glifi | Frase | Marcatore separato |
|---|---|---|---|
| 1 | 18..33 | quindici giorni | pagina prima |
| 2 | 18..33 | quindici giorni | pagina seconda |

L’intervallo è quello dei glifi nel testo prodotto dal donatore, non un offset nel file PDF né un offset UTF-8. Il banco rifiuta una pagina fuori intervallo e verifica il limite d’ingresso; nessun troncamento segnalato sulle due pagine. Poppler 25.03.0 coincide per tutte le righe non vuote di questo campione, non è una misura di layout, coordinate, OCR o qualità generale. Nessuna prova prestazionale del lettore testuale su documenti di produzione.

## Acquisizione selettiva

- Algoritmo testato: [PdfCraft a 48e99a2, modulo render/text](https://github.com/storytold/pdfcraft/blob/48e99a2f6ba1c27626429a0589dc7c504a3ab8a4/crates/render/src/text.rs), con [device di estrazione](https://github.com/storytold/pdfcraft/blob/48e99a2f6ba1c27626429a0589dc7c504a3ab8a4/crates/render/src/text/device.rs) e moduli layout, ordine e ricerca. Blob text.rs 6c23d0270e8bf16e09011fa837385f5c7f93ae5d, device.rs 0c14260e232201eb871dfce2c5a07d4702e88560.
- Backend reale del pin: [craft-libs a 9888a58](https://github.com/storytold/craft-libs/tree/9888a585552d872ec94734daf064f96a0a25c41e), non il pin della sola apertura provato nel primo T16. La compilazione di sola interpretazione senza strato oggetti non collegava il decodificatore di testo sostitutivo. Il banco positivo usa il vero [pdfcraft-cos](https://github.com/storytold/pdfcraft/blob/48e99a2f6ba1c27626429a0589dc7c504a3ab8a4/crates/cos/src/lib.rs) e l’effettivo PdfString di craft-pdf: risultano anche dipendenze di filtri e crittografia nel perimetro di compilazione, ma non è stata qualificata la loro funzione. Non sono stati compilati l’applicazione, la GUI o il raster.
- 90 pacchetti di registro nel lock ridotto coincidono per versione e checksum con il lock dell’app. L’elenco delle dichiarazioni di licenza per il target Linux è allegato; non equivale a verifica NOTICE completa. Il [NOTICE del pin](https://github.com/storytold/pdfcraft/blob/48e99a2f6ba1c27626429a0589dc7c504a3ab8a4/NOTICE) e i file del backend distinguono il codice MIT/Apache dai font Foxit e risorse Adobe CMap BSD-3-Clause e dal profilo ICC CC0. Nessun bene di terzi ridistribuito. Non proporre ancora il modulo come dipendenza pronta: prima isolare la chiusura minima, la provenienza e la semantica dei testi invisibili, delle annotazioni e delle pagine ruotate, con altri campioni controllati.

Ripetizione: `bash discovery/v2/qualification/pdf-citation/qualify.sh PDFCRAFT_GIT CRAFT_LIBS_GIT CARGO RUSTC REGISTRY_CACHE PDFTOTEXT`. Cache del lock preparata prima; poi costruzione e confronto da estrazione Git pulita, Cargo `--locked --offline` senza rete. Lock SHA-256 `ebe65f8d279149bb04e93c13b7c55a73947e2ace021abf4024c2e4801e46e646`. Sorgente PDF sintetica SHA-256 `22f7f3307b8441a6f7d334b3143ab697a7fb3a8611f243d2e6e223ebf6fe506f`. Nessun dato di studio, accesso utente, modello o spesa.
