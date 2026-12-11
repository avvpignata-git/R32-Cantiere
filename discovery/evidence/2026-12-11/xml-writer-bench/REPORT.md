# T16 — Benchmark a pari risultato per la scrittura XML

**Esito:** su questo banco, Craft guadagna soprattutto sul testo ASCII lungo. Sul testo italiano o con segni XML, i tempi sono simili. Non emerge una ragione prestazionale per introdurre l'intero crate o per anteporre questo componente alle citazioni da Word.

| Input | Craft, mediana | R33 semplice, mediana | Rapporto appaiato R33/Craft, mediana [min–max] |
|---|---:|---:|---:|
| ASCII 92 B | 0,228 µs | 0,301 µs | 1,25 [0,84–1,60] |
| ASCII 4.094 B | 8,92 µs | 14,55 µs | 1,52 [1,35–1,82] |
| Italiano 112 B | 0,390 µs | 0,403 µs | 1,02 [0,41–1,21] |
| Italiano 4.088 B | 15,82 µs | 15,02 µs | 0,94 [0,76–1,04] |
| Segni XML 108 B | 0,462 µs | 0,480 µs | 1,02 [0,53–1,95] |
| Segni XML 4.068 B | 16,46 µs | 16,73 µs | 1,05 [0,92–1,12] |

Il rapporto è la mediana dei singoli rapporti, non il rapporto delle due mediane. Sopra 1 è più rapido Craft. I valori estremi mostrano quanto possono essere rumorosi i casi piccoli. Linux x86_64, Rust 1.100.1 in modalità ottimizzata, rete isolata. Una sola sessione, 12 coppie e 8.000 chiamate per variante a coppia per ogni input; ordine alternato. Riscaldamento non conteggiato. Stesso limite cumulativo di input (4.096 byte per singolo campo qui misurato) e stessa verifica caratteri prima dei due writer; controllati equivalenza byte esatta e rifiuto a NUL/oltre limite. Misura comprende verifica, escaping del solo contenuto dell'elemento e allocazione, non attributi, parsing, I/O, Word, rete o modelli. Il termine di confronto è un writer minimale R33, non un'altra libreria di produzione. Non è un obiettivo di latenza di prodotto o prova su macOS.

Origine: [craft-libs, write.rs](https://github.com/storytold/craft-libs/blob/32764922248316a8888aa68721cda80c368d505b/crates/xml/src/write.rs), MIT OR Apache-2.0, selezione del frammento in spazio temporaneo. Riproduzione: `bash discovery/v2/qualification/rust-donors/craft-xml-lexical/bench_xml_writer.sh <clone-craft-libs> <rustc>`. Dati appaiati in PAIRS.csv, test in TESTS.txt, mediana e intervalli in PAIRS-SUMMARY.txt.

**Successivo già iniziato:** fixture Word con la stessa frase nel testo dopo la revisione e in una nota distinta. Generata e verificata contro l'OOXML con rete isolata: nel corpo prima «trenta giorni», dopo «quindici giorni», in nota «quindici giorni». Fissata la baseline headless [craft-docx 4d175476c6d1f5edc677553509cf88e5178de228](https://github.com/storytold/craft-libs/tree/4d175476c6d1f5edc677553509cf88e5178de228/crates/docx); nessuna integrazione Rust ancora eseguita su questa nuova fixture.
