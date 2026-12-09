# R33/T16 | Identità delle evidenze Craft Anything e REA

**Esito:** tenere separati tre riferimenti: identificatore dichiarato dalla sorgente (insieme al nome della sorgente), SHA-256 dei byte in ingresso e SHA-256 dell'involucro normalizzato R33. Nessuno è una firma o autentica il record. Lo stato resta **non fidato**, indipendentemente da ciò che dichiara il record.

## Prove

- Quattro gruppi Rust, più un microbenchmark. L'oracolo Node/ECMAScript conferma su otto campioni i risultati attesi: sette coincidenze fra testo e digest, una divergenza prevista. Chiavi riordinate, comprese due il cui ordine UTF-16 differisce da quello per punto di codice, danno lo stesso digest. Riordinare un array cambia il digest. Provati anche chiavi simili a interi, Unicode ed escape.
- Il formato sorgente mantiene `1.0` distinto da `1`; il riferimento ECMAScript produce `1` per entrambi. Non si può ricalcolare l'ID sorgente con una serializzazione generica chiamandola equivalente. Il serializzatore sorgente sostituisce con `null` i nodi oltre la sua soglia, perciò l'import R33 respinge profondità oltre 64 prima di calcolare l'hash di ammissione.
- Modificare risultato (anche solo da 1 a 1.0) cambia l'ID calcolato dalla sorgente. Cambiare titolo, nome visualizzato o `carries_target_content` no. Nel digest R33 queste modifiche cambiano invece l'involucro; non cambiano la classificazione non fidata. Stesso ID dichiarato in REA e Craft Anything non identifica la stessa sorgente.
- Otto test Python tra regressione e nuovi casi. Rifiutati duplicati, record incompleti, limiti di ingresso, numeri fuori portata (`1e309` e analoghi) e surrogate Unicode spaiate anche nelle chiavi; una coppia valida resta ammessa. L'hash dei byte cambia se cambia l'encoding o l'impaginazione JSON; quello dell'involucro rimane stabile in caso di semplice riordino delle chiavi. Le regole di hashing già in uso non sono state modificate per gli input ancora ammessi.

## Ambito, costo e riproduzione

- Linux x86_64 in isolamento, Rust 1.100.1, Node 24.22.3 e Python 3.12.16; corpus sintetico. Nessun account, server MCP, servizio esterno, inferenza o accesso a dati reali. Il benchmark misura solo serializzazione canonica e SHA-256 Rust: mediana di nove round, 0,36 µs su oggetto piccolo e 36,8 µs per un valore Unicode di circa 16 KiB, senza I/O. Non è una misura dell'intero import. Mac non misurato.
- [Craft Anything, pin 214a549](https://github.com/storytold/craft-anything/tree/214a5491f50eb2a5af3cb026bff88ed71fb0d979/crates/evidence), MIT OR Apache-2.0; solo crate dati, senza runtime. Lock finale con serde 1.0.230 e serde_json 1.0.154. Le dichiarazioni del grafo bloccato sono in `license-metadata.tsv`; non costituiscono autorizzazione alla redistribuzione di altre parti o asset.
- In una cache Cargo dedicata, `bash reproduce.sh /path/to/craft-anything --prepare` acquisisce le dipendenze bloccate. Eseguire poi `bash reproduce.sh /path/to/craft-anything` senza rete. `R33_EVIDENCE_BENCH=1` aggiunge il microbenchmark. La versione dell'import è ancora un prototipo sul branch T16.

**Lotto successivo avviato:** primo passaggio sperimentale dagli adattatori al Frame. Un'evidenza sintetica è stata importata, e il salvataggio ha conservato solo riferimenti e digest, non il payload. Un nuovo record incompleto non ha alterato lo snapshot precedente. È una prova di laboratorio, non una scelta sullo schema del Frame.
