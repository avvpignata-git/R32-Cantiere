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

- [craft-libs al commit 3276492](https://github.com/storytold/craft-libs/tree/32764922248316a8888aa68721cda80c368d505b), crate `mime` e `codepage`, MIT OR Apache-2.0. Il profilo non abilita `detect` ed esclude il dev kit upstream. File di libreria immutati. Per la chiusura del profilo scelto, distinguere manifest, compilazione e dati incorporati, come sotto. Nessuna acquisizione deliberata.
- Il repository contiene il runner, le versioni bloccate e un generatore deterministico delle fixture. Con clone locale del pin, Rust 1.100.1, Python 3 e cache Cargo dedicata, eseguire `bash reproduce.sh /path/to/craft-libs --prepare` per scaricare soltanto le dipendenze bloccate, poi `bash reproduce.sh /path/to/craft-libs` senza rete. `R33_MIME_BENCH=1` aggiunge il microbenchmark.

## Licenze e provenienza delle tabelle nel profilo EML

**Esito per il rilascio: perimetro ristretto qualificato in laboratorio,
pacchetto di ridistribuzione non ancora chiuso.** Tenere separati i
componenti compilati, i dati incorporati e i soli confronti. Nessun
codice upstream, tabella o allegato reale viene aggiunto con questa prova.

- Il [lock di questo runner](../../../v2/qualification/mime-intake/differential/Cargo.lock)
  e il [log effettivo](initial-linux.log) non sono elenchi equivalenti.
  Delle [12 righe registry inventariate](../license-closure.tsv), 10
  compaiono nel log Linux x86_64; `chardetng` e `memchr` qui sono nel
  lock ma non risultano compilati. Il log include anche i due crate
  interni `craft-mime` e `craft-codepage`. È evidenza del profilo
  senza `detect`, non universalizzabile a release o target diversi.
  La clausola BSD-3-Clause per i dati riportati da [encoding_rs 0.8.42](https://docs.rs/crate/encoding_rs/0.8.42/source/COPYRIGHT)
  resta applicabile al componente compilato: disabilitare `detect`
  non lo rimuove. Baseline root [NOTICE](https://github.com/storytold/craft-libs/blob/32764922248316a8888aa68721cda80c368d505b/NOTICE)
  e [ATTRIBUTION](https://github.com/storytold/craft-libs/blob/32764922248316a8888aa68721cda80c368d505b/ATTRIBUTION.md)
  da conservare e integrare per il pacchetto realmente scelto.
- `craft-codepage` è dipendenza diretta, anche senza `detect`.
  [`charset.rs`](https://github.com/storytold/craft-libs/blob/32764922248316a8888aa68721cda80c368d505b/crates/mime/src/charset.rs)
  usa le tabelle DOS per etichette come IBM850, mentre esclude
  esplicitamente 866 da quel ramo: le etichette WHATWG riconosciute
  per IBM866 transitano da `encoding_rs`. Ciò non documenta quali
  tabelle siano fisicamente eliminate dal linker. Verificarlo sul
  binario distribuito, non dal solo flusso di decodifica.
- [`dos.rs`](https://github.com/storytold/craft-libs/blob/32764922248316a8888aa68721cda80c368d505b/crates/codepage/src/dos.rs)
  dichiara generazione da definizioni IBM per 437/850/852 e origine
  Unicode per 866. Tutte le 128 posizioni alte delle quattro tabelle
  compilate coincidono con i rispettivi testimoni di
  [Unicode/MICSFT/PC](https://www.unicode.org/Public/MAPPINGS/VENDORS/MICSFT/PC/).
  Il CP866 è identificato per data (24/04/1996), versione tabella
  2.00, percorso vendor e impronta SHA-256 nel TSV. Il contatto del
  file è Microsoft. I [termini Unicode](https://www.unicode.org/copyright.html)
  richiamati dal catalogo indicano Unicode License v3 per i file
  dati salvo condizioni specifiche; non è emerso un avviso diverso
  nel file CP866 consultato. Conservare attribuzione, provenienza e
  [testo della licenza](https://www.unicode.org/license.txt) se si
  ridistribuisce la tabella coperta, facendo verificare il caso concreto.
  Per 437/850/852 l'identità di valori col testimone Microsoft non
  identifica le definizioni IBM o gli avvisi usati per generarle. La
  [documentazione IBM](https://www.ibm.com/docs/en/icfsfz/11.3.0?topic=support-code-page-converters)
  identifica i code page, ma non chiude la provenienza delle tabelle nel crate.
- Per 737/775/855/857/860/861/863/864/865/869, `dos.rs` dichiara
  confronto, non generazione da questi file: 128/128 coincide per
  ciascuna nel tratto 0x80–0xFF. CP720: 120/128 contro il codec
  Python, otto posizioni trattate dal crate come non assegnate. Il
  [README](https://github.com/storytold/craft-libs/blob/32764922248316a8888aa68721cda80c368d505b/crates/codepage/README.md)
  dice che le tabelle Windows/Mac corrispondono agli indici WHATWG
  salvo i byte non definiti: anche questa è evidenza di corrispondenza,
  non di avvenuta copia, né una nuova verifica di quelle tabelle.
  Dal percorso MIME qui ispezionato si accede alle DOS tramite
  `dos_upper`; non dedurre la composizione del binario da una sola API.

Riproduzione puntuale: scaricare separatamente i file `CP<n>.TXT`
della directory Unicode sopra e salvarli come `CP<n>.txt`; il banco
non li ridistribuisce. Con clone di `craft-libs` al pin, Rust
1.100.1 e Python 3.13.5 eseguire:

```sh
bash reproduce_codepage.sh /path/to/craft-libs /path/to/CP-txts /path/to/rustc
```

[Esiti e impronte](codepage-results.tsv). Compilazione diretta del crate
senza dipendenze, confronto nel namespace senza rete, 14 tabelle
128/128 più CP720 120/128 (1.912/1.920 posizioni alte totali). Non è
una ricompilazione dell'intero profilo MIME o verifica equivalenza di
tutti i decoder. Prima di proporre il riuso, identificare le definizioni
IBM e gli avvisi specifici, oppure confrontare un build che **non
includa** `craft-codepage` e rifiuti esplicitamente le etichette
non supportate; verificare il delta di copertura, non abilitare un
fallback silenzioso.
