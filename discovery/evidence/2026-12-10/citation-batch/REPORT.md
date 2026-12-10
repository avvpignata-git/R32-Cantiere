# R33 · Citazioni multiple dalla stessa copia (Rust sperimentale)

**Esito:** 16 gruppi di test su Linux x86_64 in isolamento di rete con Rust 1.100.1, sei nuovi casi di gruppo rispetto alla prova iniziale. Dati sintetici, GNU sha256sum di laboratorio. Il percorso singolo resta invariato nelle prove di regressione.

Nel gruppo valido il risultato riproduce le letture singole nell'ordine richiesto, con una sola verifica del contenuto. Tutti i riferimenti devono appartenere al ramo attivo o ai suoi antecedenti e sfociare nella stessa copia locale, revisione e impronta. Byte identici in due documenti diversi non li rendono la stessa fonte. Il gruppo è tutto-o-niente: si rifiutano riferimenti mancanti, duplicati, estranei, intervalli invalidi, revisioni incoerenti e richieste fuori limite (1–32 ID distinti). Un errore non rilascia estratti parziali. Se cambia la bozza, cambia il contenuto o il verificatore non è disponibile dopo un successo, la richiesta successiva viene rivalutata: non c'è cache tra le chiamate. Validazioni prima dell'impronta quando il problema è già rilevabile. SHA-256 non autentica né autorizza.

La funzione di gruppo è solo `#[cfg(test)]`. Proposta circoscritta a un singolo snapshot UTF-8 immutabile e metadati locali; nessuna decisione per documenti multipli, nuovi permessi, adozione in produzione, Frame o PDF. Il precedente benchmark misurava solo UTF-8 ed estrazione, non questo flusso completo.

```sh
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C rustc --edition=2021 -O --test work_citations.rs -o /tmp/r33-citations-batch-test
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C /tmp/r33-citations-batch-test --test-threads=1
```

Dalla cartella dei sorgenti, usare il percorso assoluto a rustc se la toolchain non è su PATH.

**Lotto distinto già avviato:** composizione dei sette livelli in Rust. Primo test: tutti i livelli al limite esatto dei byte; un byte in meno rifiuta l'intero pacchetto, un livello di un altro progetto non viene nemmeno passato al codificatore. Codificatore sintetico: non ancora parità JSON/Python, scelta materiali facoltativi o integrazione con i modelli.
