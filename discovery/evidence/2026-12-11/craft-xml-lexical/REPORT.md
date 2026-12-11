# T16 — fedeltà dei campi testuali XML

**Esito:** candidato circoscritto alla scrittura di citazioni ed etichette con nomi XML fissi. Serve a esportare il testo senza alterare la sequenza UTF-8 da cui dipendono i riscontri letterali. Il frammento di Craft è utilizzabile se preceduto da una verifica che rifiuta i caratteri non rappresentabili: lasciato da solo li scarta in silenzio. Esito di laboratorio, non decisione di acquisizione.

| Prova | Risultato |
|---|---|
| Sei coppie testo/attributo e oracolo ElementTree | 12 campi UTF-8 identici dopo serializzazione e lettura indipendente. |
| Spazi, ritorni a capo, tab, virgolette, accenti, forme Unicode distinte e stringhe simili a entità | Conservati senza sostituzione o normalizzazione. |
| Controlli XML 1.0 non ammessi più U+FFFE e U+FFFF | 31 scalari respinti, sia nel testo sia nell’attributo; nessun XML restituito. |
| Limite di banco | 4.096 byte UTF-8 cumulativi accettati, 4.097 rifiutati. È un limite di input, non un tetto sui byte serializzati. |

Tre test Rust e un confronto con oracolo. Linux x86_64, Rust 1.100.1, rete isolata, senza accesso a servizi, dati professionali o Word. Nessuna misura prestazionale, compilazione del crate intero, convalida di documenti generici o firma elettronica. Il manifesto del crate dichiara quick-xml 0.41, serde e thiserror; nessuna di queste dipendenze è usata dal frammento. Quest’ultimo non gestisce lettura, schema o namespace.

**Origine:** [write.rs al pin Craft](https://github.com/storytold/craft-libs/blob/32764922248316a8888aa68721cda80c368d505b/crates/xml/src/write.rs), MIT OR Apache-2.0 nel manifesto radice; fingerprint di sorgenti, due licenze e NOTICE in SOURCES.txt. Riferimento: [XML 1.0, caratteri](https://www.w3.org/TR/REC-xml/#charsets). Script: `bash discovery/v2/qualification/rust-donors/craft-xml-lexical/qualify_xml_lexical.sh <git-clone-craft-libs> <rustc>`. Lo script estrae il frammento nel temporaneo, non lo incorpora nel repository.

**Lotto successivo già avviato:** riscontro in Rust delle relazioni interne di un file Word: le destinazioni sintetiche di stili, numerazione e note vengono calcolate senza aprire il documento o i suoi componenti. Compilato `crates/opc/src/name.rs` originale; quattro test upstream e uno T16, riportati in OPC-FIRST.txt. In preparazione la distinzione tra semplice calcolo dei nomi e apertura effettiva di un pacchetto.
