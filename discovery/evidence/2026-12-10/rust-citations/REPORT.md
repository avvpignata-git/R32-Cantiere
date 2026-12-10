# R33 · Citazioni legate a bozza, documento e versione in Rust

**Esito:** otto gruppi superati (sei del risolutore composto e due di regressione), con Rust 1.100.1 su Linux x86_64 in namespace di rete isolato, su documenti sintetici.

La bozza attiva e i suoi antecedenti nel catalogo locale determinano quali riferimenti sono leggibili. La fonte della radice è condivisa; una fonte esclusiva del ramo B non si apre da A e si apre da B soltanto dopo una scelta locale. Il catalogo è indicizzato per progetto. Controlliamo anche identità, versione, tipo, limiti UTF-8 e digest dei byte effettivi. La modifica di una riga fuori dall'estratto con la stessa revisione dichiarata viene rifiutata. Un riferimento sconosciuto o estraneo non avvia il verificatore; se il verificatore non è disponibile il risolutore non restituisce testo. Nessun input esterno può scegliere percorso, versione o impronta di catalogo. Non si modificano decisioni o stato.

Nessun crate esterno per il codice Rust. Il risolutore dipende da un'interfaccia locale fidata per SHA-256; nel test, GNU coreutils `sha256sum` 9.7 (eseguibile fisso, stdin limitato, niente shell); il valore atteso è stato calcolato separatamente con Python hashlib. Non abbiamo deciso né qualificato una libreria di produzione. Un hash non dimostra l'autenticità del documento, non dà permessi e non implica che l'estratto sostenga una tesi. Il catalogo della prova è locale e già ammesso. Nessuna prova PDF, OCR, Frame, accesso a servizi, main o T17.

## Riproduzione

Dalla directory `discovery/v2/qualification/harness-matching`:

```sh
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C rustc --edition=2021 --test work_citations.rs -o /tmp/r33-citations-test
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C /tmp/r33-citations-test --test-threads=1
```

Usare il percorso assoluto di rustc se la toolchain non è su PATH.

**Lotto successivo avviato:** misurare se conviene preparare una sola volta una copia immutabile per più citazioni. Il primo test restituisce due estratti dallo stesso testo già validato e continua a rifiutare i confini spezzati. Il prototipo non conserva permessi o digest in cache e non offre ancora misure di prestazione.
