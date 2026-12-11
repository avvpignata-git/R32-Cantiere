# T16 – Primo banco Rust: craft-sqlite

11 dicembre 2026. Accantonato il flusso Python, rimane disponibile come
laboratorio; il prossimo lavoro è su componenti Rust reali. Nessun nuovo
intervento sul Frame. Le prove degli abbonamenti rimangono in T17.

## Componente e provenienza

[storytold/craft-libs, crates/sqlite](https://github.com/storytold/craft-libs/tree/32764922248316a8888aa68721cda80c368d505b/crates/sqlite),
commit `32764922248316a8888aa68721cda80c368d505b`. Il manifest di
craft-sqlite non dichiara dipendenze o feature, eredita Rust 1.95,
edizione 2024 e la licenza MIT OR Apache-2.0. Verificata la presenza
dei due testi e del NOTICE nel pin. La libreria è no_std e vieta unsafe
nel suo codice; il collaudo non implica che l'intero workspace ArtCraft
abbia lo stesso perimetro di licenze o dipendenze. `wal.rs` attribuisce
l'origine a LightCraft (sorgenti indicati nel file); conservare le
attribuzioni e qualificare ulteriormente la provenienza prima di un
eventuale trasferimento di codice. Qui nessun codice del donatore è
stato depositato o incorporato.

## Risultato

Compilata la libreria originale direttamente con rustc 1.100.1
(Linux x86_64), senza GUI, rete, risoluzione di dipendenze o build
dell'intero workspace. Superati tutti i 18 test presenti nel perimetro
(due unitari e 16 di integrazione). Il confronto R33 con SQLite 3.46.1
ha riscontrato 40 campi esatti in 10 righe sintetiche, compresi interi
con segno, campi nulli, testo UTF-8 e byte BLOB. La copia troncata non
restituisce alcuna riga. La prova copre una sola pagina foglia
controllata da 512 byte: non SQL, indici, overflow, recupero, pagine di
produzione o compatibilità generale.

Il crate è un candidato ristretto per ispezionare copie offline di
SQLite senza incorporare un'applicazione ArtCraft; non sostituisce
SQLite, non è un motore di persistenza e non rende coerenti due file
copiati durante una scrittura. Non adottarlo come formato del Core.

## Lotto seguente, già iniziato

Un WAL prodotto da SQLite dopo una modifica reale della fixture è stato
passato allo scanner Rust a rete isolata: riconosciuto il prefisso di
568 byte, ignorata una coda incompleta aggiunta alla copia. È un primo
riscontro sul delimitatore, non sulla ricostruzione delle righe o
sull'associazione del WAL con il database. Proseguire con più snapshot
della stessa fixture e confronto con SELECT dopo copia coerente o
checkpoint, separando scanner e policy di lettura.

## Riproduzione

Dalla directory `discovery/v2/qualification/rust-donors/craft-sqlite`,
con il commit del donatore già disponibile in un clone separato:

```sh
bash qualify_craft_sqlite.sh /percorso/craft-libs /percorso/rustc
```

Lo script estrae solo il crate dal commit fissato e compila in una cartella
temporanea a rete isolata; non scrive sul repository donatore. Nessun CI
GitHub dichiarato.
