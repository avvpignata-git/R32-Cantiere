# R33/T16 | Modifica puntuale di configurazioni JSON/JSONC

**Esito:** il prototipo cambia un valore già esistente e verifica che tutto ciò che lo precede e lo segue resti byte per byte identico. Il modulo non lo userei da solo per autorizzare il salvataggio: anche la modalità strict accetta chiavi duplicate e usa l'ultima. Il controllo aggiunto blocca i duplicati prima e dopo la modifica, anche negli oggetti annidati e quando due chiavi hanno la stessa forma decodificata.

## Cosa passa, cosa resta fuori

- Sette gruppi di test su Linux x86_64: sostituzione scalare, valore multilinea, commenti, CRLF, Unicode, chiavi duplicate anche fuori dal percorso e nel valore sostitutivo, profondità, percorso assente e limiti prima/dopo. Confronto semantico con serde_json sui campioni validi in modalità strict; il confronto non rende serde_json un oracolo per la regola di unicità.
- Il prototipo ammette una radice oggetto presente, modifica soltanto un percorso già esistente e ammette un valore sostitutivo che sia un singolo JSON. Soglie sperimentali: documento 64 KiB, valore sostitutivo 4 KiB, profondità 32. Il limite di uscita viene accertato dopo il rendering in memoria; non è una garanzia sull'allocazione di picco.
- Il modulo accetta un file vuoto come documento senza radice, e rifiuta array al livello radice anche se sono JSON validi. Sono scelte di un editor di configurazione. Il controllo seleziona un profilo più stretto, non è uno schema applicativo: non decide quali campi, tipi o valori siano ammessi nel Frame.
- Nessun I/O nel prototipo, nessuna modifica a un file reale, nessuna integrazione nel percorso di salvataggio. Applicare separatamente autorizzazioni, schema, concorrenza e pubblicazione atomica prima di qualsiasi uso operativo.

## Costo del controllo

Build release, Linux x86_64, mediana di nove round con ordine alternato. Su 53 B, modifica diretta 0,57 µs, con verifiche 1,33 µs. Su circa 32 KiB, 30,7 µs contro 70,5 µs. Misure sintetiche senza I/O, su un singolo host; macOS/ARM64 non verificato per questo lotto.

## Provenienza e riproduzione

- [craft-jsonc al pin 3276492](https://github.com/storytold/craft-libs/tree/32764922248316a8888aa68721cda80c368d505b/crates/jsonc), MIT OR Apache-2.0; codice upstream compilato senza modifiche e non vendorizzato. Chiusura compilata: serde_json 1.0.154, serde_core 1.0.230 e itoa con MIT OR Apache-2.0; zmij MIT, memchr Unlicense OR MIT, secondo i rispettivi manifest. Conservare attribuzioni e licenze a un'eventuale distribuzione. Nessuna acquisizione decisa.
- Con Rust 1.100.1, clone locale del pin e cache Cargo dedicata: `bash reproduce.sh /path/to/craft-libs --prepare` per popolare la cache bloccata, poi `bash reproduce.sh /path/to/craft-libs` senza rete. `R33_JSONC_BENCH=1` include la prova release. Il lock finale usa serde_core 1.0.230 invece della versione 1.0.229 ritirata che figurava nelle prove iniziali.

Lotto successivo avviato: identità delle evidenze Craft Anything. Primo confronto: il testo canonico upstream distingue `1.0` da `1`; il riferimento ECMAScript per questa coppia produce lo stesso testo. Gli ID della sorgente e gli hash R33 devono quindi restare distinti.
