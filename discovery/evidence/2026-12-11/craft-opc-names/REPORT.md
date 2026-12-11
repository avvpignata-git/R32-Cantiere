# T16 — Relazione Word dichiarata e parte realmente presente

**Esito:** utile come controllo preliminare per non scambiare un rimando alle note per la disponibilità delle note. Accettata solo una dichiarazione interna non ambigua con un’unica voce corrispondente nell’inventario. Il controllo non apre il corpo o le note e non decide se il loro contenuto è leggibile.

| Pacchetto sintetico | Esito |
|---|---|
| Rimando interno e una voce corrispondente | Presente: word/footnotes.xml |
| Rimando interno ma nessuna voce | Parte mancante |
| Voce nell’indice ma nessun rimando alle note | Rimando assente |
| Rimando esterno | Escluso, senza richiesta di rete |
| Due rimandi alle note | Dichiarazione ambigua |
| Due voci con la stessa chiave normalizzata | Parte ambigua |

Fixture ZIP costruite con Python 3.13.5 e lette indipendentemente con zipfile ed ElementTree (soltanto indice ZIP e XML delle relazioni). Il probe Rust riceve fatti di prova e usa le funzioni originali Craft per calcolare e normalizzare il nome; le regole di presenza e ambiguità sono codice R33 del banco. Non si tratta di un parser DOCX, di verifica dei tipi o dei contenuti delle parti, né di un audit dell’intero crate. Non produce alcuna affermazione sul rendering Word. Il profilo di banco usa solo nomi e relazioni di fixture; il protocollo d’ingresso non è destinato a documenti esterni.

Cinque test Rust (quattro upstream; uno T16 su stili, numerazione e note) più sei confronti su ZIP riproducibili, rete isolata, Linux x86_64 e Rust 1.100.1. Nessuna misurazione prestazionale da questo piccolo corpus.

[Origine Craft OPC](https://github.com/storytold/craft-libs/blob/32764922248316a8888aa68721cda80c368d505b/crates/opc/src/name.rs), licenza del workspace MIT OR Apache-2.0; impronta del file e riferimenti ai testi di licenza nel [lotto precedente](../craft-xml-lexical/SOURCES.txt). Il frammento isolato non richiede librerie esterne; il crate completo dichiara craft-xml, craft-zip, log e thiserror. Nessun sorgente upstream è aggiunto al repository. Riproduzione: `bash discovery/v2/qualification/rust-donors/craft-opc-names/qualify_opc_names.sh <git-clone-craft-libs> <rustc>`.
