# R33/T16 | Manifest sperimentale degli allegati EML

**Esito:** qualificato in laboratorio, soltanto in lettura. Non proporrei il parser nudo per ammettere allegati: in assenza del delimitatore finale, `craft-mime` restituisce comunque parti leggibili e non imposta `truncated`, che segnala i limiti di risorse. Il prototipo distingue le due condizioni e non emette un manifest parziale.

## Verifiche

- Tre messaggi sintetici confrontati con Python `email`: cinque allegati totali, inclusi allegati annidati, nomi duplicati, un nome Unicode con `../` e un allegato senza nome. Coincidono ordine, nome dichiarato, tipo dichiarato, lunghezza e ogni byte decodificato. Il confronto dei byte è solo nel test; il manifest non contiene payload, percorsi effettivi o hash.
- Sette casi respinti: delimitatore finale assente, delimitatore annidato assente, separatore header/corpo mancante, doppio Content-Type, Base64 malformato, quoted-printable e message/rfc822. I primi due sono rilevati anche indipendentemente da Python. Quoted-printable e messaggi allegati sono fuori dal profilo, non formati invalidi in sé.
- Sette limiti esercitati senza manifest parziale: byte in ingresso, numero parti, profondità, byte decodificati, numero campi, lunghezza di un campo e dimensione complessiva degli header. Configurazione sperimentale: fino a 1 MiB di ingresso e 64 parti per messaggio. Conservare il messaggio originale fuori dall'adattatore; un rifiuto significa non ammettere, non cancellare.
- Il nome e il tipo sono dichiarazioni del mittente. Nessun uso come percorso, apertura allegato, accesso a caselle, verifica PEC, firma o autenticità. Non è un validatore RFC generale. Un corpo non multipart può essere tagliato senza che il mittente abbia fornito un modo per rilevarlo.
- Quattro gruppi di test superati, più microbenchmark separato, Linux x86_64 in namespace senza rete. macOS/ARM64 non eseguito per questo lotto.

## Costo del controllo

Build release, nove round alternando l'ordine, mediana per operazione. Campione da 808 B: parser 3,9 µs, manifest controllato 12,4 µs. Campione Base64 da circa 958 KiB, con 700 KiB decodificati: 0,95 ms contro 4,59 ms. Il manifesto include un controllo e una ricodifica Base64 ulteriori. Misure sintetiche su un solo host, senza I/O disco nel tratto cronometrato; non stimano le prestazioni in produzione.

## Provenienza e riproduzione

- [craft-libs al commit 3276492](https://github.com/storytold/craft-libs/tree/32764922248316a8888aa68721cda80c368d505b), crate `mime` e `codepage`, MIT OR Apache-2.0. Il profilo non abilita `detect` ed esclude il dev kit upstream. File di libreria immutati. Per le dipendenze compilate, le dichiarazioni dei manifest sono MIT/Apache salvo la clausola aggiuntiva BSD-3-Clause in `encoding_rs`. Prima di redistribuire, conservare licenze e avvisi e verificare la chiusura del profilo scelto; nessuna acquisizione o licenza deliberata.
- Il repository contiene il runner, le versioni bloccate e un generatore deterministico delle fixture. Con clone locale del pin, Rust 1.100.1, Python 3 e cache Cargo dedicata, eseguire `bash reproduce.sh /path/to/craft-libs --prepare` per scaricare soltanto le dipendenze bloccate, poi `bash reproduce.sh /path/to/craft-libs` senza rete. `R33_MIME_BENCH=1` aggiunge il microbenchmark.
- Prossimo lotto avviato: il test isolato di `craft-sniff` conferma che i soli cinque byte `%PDF-` bastano per il suggerimento PDF. Segue il confronto del suggerimento con un lettore strutturale indipendente, con ZIP/DOCX generici e troncati.
