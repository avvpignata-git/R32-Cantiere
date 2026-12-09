# R33/T16 | Riconoscimento preliminare dei tipi di file

**Esito:** `craft-sniff` è un suggeritore di formato, non una convalida. Lo terrei separato dal controllo della struttura: non autorizza da solo l'apertura, non certifica il MIME e non decide se un archivio è DOCX. Nessuna acquisizione decisa.

## Prova differenziale

| Campioni sintetici | Indicazione dai primi byte | Verifica indipendente |
|---|---|---|
| PDF leggibile / soli cinque byte `%PDF-` | PDF in entrambi i casi | Poppler legge solo il primo |
| PNG 1×1 / sola firma di 8 byte | PNG in entrambi i casi | Pillow carica e controlla il pixel solo nel primo |
| SQLite con tabella / sola firma di 16 byte | SQLite in entrambi i casi | SQLite in sola lettura supera `quick_check` e restituisce la riga attesa solo nel primo |
| ZIP generico / ZIP troncato a 38 byte | ZIP in entrambi i casi | Python legge e controlla il CRC solo nel primo |
| Pacchetto Word minimo / stesso pacchetto senza fine directory / ZIP con il solo nome `[Content_Types].xml` oltre 4 KiB | ZIP in tutti e tre | Solo il primo passa il controllo congiunto di archivio, tipo dichiarato, relazione e testo XML atteso |
| Rumore deterministico e file vuoto | Nessun suggerimento | Nessun lettore invocato |

13 campioni, due ripetizioni identiche. Il lettore dei primi byte impone il limite di **4096 byte al file**, prima di chiamare la libreria. La verifica OOXML è deliberatamente limitata al profilo del campione; non è un validatore generale né una prova di interoperabilità con Word. Le quattro librerie di lettura non sono dipendenze del suggeritore Rust e non sono una pipeline per documenti reali.

## Riproduzione e perimetro

- [craft-sniff al pin 3276492](https://github.com/storytold/craft-libs/tree/32764922248316a8888aa68721cda80c368d505b/crates/sniff), origine della prima tabella verificata in T16: [0700051](https://github.com/storytold/craft-libs/commit/070005125f0af1a5ae4a59002270e5849505bfc0). Nessuna dipendenza esterna per la build Rust; MIT OR Apache-2.0. Nessun codice upstream vendorizzato. Esaminare avvisi e attribuzioni prima di redistribuire.
- Linux x86_64, Rust 1.100.1, Python 3.12.16, SQLite 3.53.1, Pillow 13.0.0, Poppler 26.05.0. Rete isolata, nessun dato esterno. Mac non misurato. Il limite di lettura è dimostrato sui campioni; non sono state stimate latenza o throughput.
- `bash reproduce.sh /path/to/craft-libs-clone` genera e qualifica una nuova copia del corpus, e produce il JSON con gli esiti e i byte letti. Va eseguito in isolamento e su sole fixture sintetiche.
- Per R33: mantenere distinti il tipo dichiarato, l'indizio dai byte e l'esito del lettore strutturale. Uno ZIP riconosciuto rimane uno ZIP finché non viene verificato il suo contenuto. Evitare estrazione o apertura automatica basata sul solo indizio.

Lotto successivo: verificare `craft-jsonc` come editor puntuale. Primo test: sostituire un valore mantenendo identici tutti gli altri byte, inclusi commenti, Unicode e terminatori CRLF. Un editor non sostituisce la convalida del Frame.
