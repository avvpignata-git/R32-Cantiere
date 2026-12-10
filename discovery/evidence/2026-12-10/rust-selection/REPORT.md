# R33 · Prototipo Rust per selezionare la bozza

**Esito:** 104 casi differenziali generati dall'oracolo Python e un test specifico Rust sul limite del contatore. Tutti superati in isolamento di rete su Linux x86_64, Rust 1.100.1, nessun crate esterno. La prova attraversa solo gli antecedenti della bozza in un catalogo locale di progetto: prima verifica che il percorso sia coerente, poi aggiorna la selezione. Originale, procedura e decisioni non cambiano.

Il corpus confronta selezioni valide e non valide, antenati in ordine, genitori mancanti o di altro progetto, collisioni di ambito, radici estranee, cicli, richiesta già superata o idempotente, limiti di 128 livelli e ID UTF-8 da 128 e 129 caratteri. Python e Rust coincidono sui casi condivisi. Rust usa un contatore finito: a `u64::MAX` ripetere la scelta corrente è innocuo, ma incrementare viene rifiutato anziché tornare a zero; è una prova separata, non pretesa equivalenza al contatore Python illimitato. Catalogo e input fidati del collaudo, nessuna autorizzazione, persistenza o transazione concorrente.

Il nucleo separa identificativi locali, radice e revisione dai dati della bozza. Potrà ricevere questi riferimenti da un futuro adattatore Frame, senza assumere formato, storage o poteri di scrittura del Frame. Il Frame non è stato implementato né toccato. Nessuna prova del provider o modifica T17.

## Riproduzione

Dalla directory `discovery/v2/qualification/harness-matching`, con Rust 1.100.1 e Python 3, in un ambiente isolato. Si crea un file temporaneo, non serve versionare il test generato:

```sh
tmp=$(mktemp -d)
python3 -B differential_selection.py "$tmp/generated_selection.rs"
rustc --edition=2021 --test "$tmp/generated_selection.rs" -o "$tmp/selection-test"
"$tmp/selection-test" --test-threads=1
```

Per replicare l'isolamento Linux del laboratorio, anteporre a ciascun comando `unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C`, usando i percorsi assoluti a Python e rustc se necessario.

**Passo successivo già iniziato:** la prima primitiva Rust per estrarre l'intervallo UTF-8 è compilata e passa la fixture comune, anche sul caso di byte nel mezzo di un carattere. Non verifica ancora l'identità, i permessi o il digest della fonte: non va usata da sola per aprire un riferimento.
