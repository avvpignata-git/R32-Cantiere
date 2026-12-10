# R33 · Prestazioni: più citazioni dallo stesso testo immutabile

**Esito:** su testi sintetici, convalidare l'UTF-8 una volta per documento è utile quando si leggono più passaggi della stessa copia; non si osserva un beneficio stabile per un solo passaggio. Per quattro estratti, il tratto validazione UTF-8 più estrazione è stato circa 4 volte più rapido. Non è una misura del risolutore completo.

| Estratti nello stesso batch | Rapporto mediano appaiato sulle tre dimensioni e le due repliche |
| --- | ---: |
| 1 | 0,93–1,02× |
| 4 | 3,91–4,12× |
| 16 | 14,02–16,57× |
| 32 | 24,17–33,52× |

Esempio a 64 KiB, quattro estratti: mediana 46,2–49,1 µs con validazione a ogni estratto, 11,6–12,2 µs con una sola validazione. Questi sono intervalli tra repliche, non intervalli di confidenza. Lieve rumore sopra il rapporto teorico non va interpretato come ulteriore guadagno.

Linux x86_64 su EPYC 9V74, Rust 1.100.1 `-O`, rete isolata, 20 coppie in ordine alternato per configurazione e replica; due processi di misura indipendenti. Fixture UTF-8 deterministiche da 1/8/64 KiB, batch da 1/4/16/32 citazioni; `black_box` sul lavoro misurato e verifica preventiva dei risultati. Le mediane sono per batch intero, calcolate su iterazioni consecutive dentro ogni campione. Il confronto funzionale verifica 1.764 combinazioni di indici sui 9 input sintetici, inclusi stringhe vuote, UTF-8 invalido, tagli multibyte e soglie; tre gruppi di test passati. Nessun PDF, OCR, SHA, lookup, processo esterno, rete, I/O o modello nelle misure. Non si presume questo vantaggio per archivi, documenti reali o percorsi completi.

La preparazione prende in prestito una copia immutabile, non memorizza permessi o impronte. Scelta proposta per il prototipo: percorso singolo invariato, batch ristretto a riferimenti ammessi sulla medesima copia. Un primo test di integrazione `#[cfg(test)]` è già passato: due riferimenti ammessi danno entrambi gli estratti, con un solo controllo SHA nel laboratorio; un riferimento della bozza inattiva fa rifiutare l'intero batch senza avviare il verificatore. Non è ancora un percorso di produzione né una misura del vantaggio SHA. Nessuna modifica a Frame, T17 o main.

## Riproduzione

Dalla directory dei sorgenti, Rust 1.100.1. Nel laboratorio ogni comando è stato eseguito con `unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C` e percorso assoluto a rustc quando non è in PATH.

```sh
rustc --edition=2021 -O --test prepared_compare.rs -o /tmp/r33-prepared-test
/tmp/r33-prepared-test --test-threads=1
rustc --edition=2021 -O prepared_bench.rs -o /tmp/r33-prepared-bench
/tmp/r33-prepared-bench > run-1.csv
/tmp/r33-prepared-bench > run-2.csv
python3 -B summarize_prepared.py run-1.csv run-2.csv
```
