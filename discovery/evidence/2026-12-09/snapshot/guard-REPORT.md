# R33 · T16 · Controllo prima della pubblicazione dello snapshot

Il prototipo è stato compilato e verificato su Linux x86_64 e [macOS ARM64](https://github.com/avvpignata-git/R32-Cantiere/actions/runs/48249834792) con Rust 1.100.1, ambiente senza rete durante il test, lock identico sui due sistemi, sorgente craft-atomic congelato a 3276492. Il prototipo usa serde 1.0.230 e serde_json 1.0.154; il lock riproducibile è separato dagli altri esperimenti.

La prova rifiuta JSON troncato sotto due forme, proprietà duplicata, versione non ammessa, proprietà sconosciuta, contenuto vuoto, generazione zero e un input oltre 1 MiB. Dopo ciascun rifiuto, il file precedente resta identico byte per byte; un documento valido lo sostituisce e la creazione è privata su Unix. La prova non introduce uno schema ufficiale, non garantisce generazioni crescenti fra scrittori né protegge contro applicazioni che non seguono il protocollo di scrittura.

Prossimo lavoro: portare il controllo in una CLI sperimentale, con lettura limitata da stdin, esito di uscita riproducibile e test end-to-end con fixture sintetiche. Non integrare la CLI in produzione.
