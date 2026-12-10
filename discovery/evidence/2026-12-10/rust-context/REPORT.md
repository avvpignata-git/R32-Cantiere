# R33 · Selezione del contesto a sette livelli in Rust

**Esito:** 59 casi confrontati con l'oracolo Python e un test Rust sull'indisponibilità del codificatore. Tutti passati, Rust 1.100.1 senza crate esterni, Linux x86_64 in namespace di rete isolato, dati sintetici.

Il selettore conserva i sette livelli obbligatori, controlla ambito e versione, ordina il materiale facoltativo approvato in modo deterministico e misura i byte restituiti dal codificatore. Se la parte obbligatoria eccede il limite, non esce alcun pacchetto. Il materiale non approvato o di altro progetto non raggiunge il codificatore; per questi elementi restano solo conteggi aggregati. L'audit distingue i riferimenti ammessi ma esclusi dal limite. Si rifiutano ambiti obbligatori errati, ID duplicati ammessi, priorità non valide e astratti vuoti. Fallimento dell'encoder significa nessun pacchetto parziale.

Il banco differenziale usa otto pacchetti JSON reali generati dallo standard encoder Python per i sottoinsiemi possibili della fixture, con virgolette, backslash, Unicode, newline e NUL. I test provano permutazioni, confini di byte e risultati attesi dall'oracolo `context_budget.py`. È parità di selezione e byte per i casi coperti **dato** il codificatore di prova, non un encoder JSON general purpose o una promessa di formato definitivo. Il Rust riceve un bool tipizzato (nessun parser di rete). Il budget non è un conteggio token. Non ci sono dati reali, modello, rete, T17 o modifica Frame.

```sh
tmp=$(mktemp -d)
python3 -B differential_context.py "$tmp/generated.rs"
rustc --edition=2021 -O --test "$tmp/generated.rs" -o "$tmp/projection-test"
"$tmp/projection-test" --test-threads=1
```

Dalla cartella dei sorgenti; per replicare l'isolamento anteporre `unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C` con percorso assoluto a rustc se necessario.

**Passo distinto avviato:** composizione tra selezione della bozza, fonti locali e pacchetto. Primo test in Rust: l'abstract della bozza B non arriva al codificatore da A e arriva dopo la scelta esplicita di B. Il test usa un digest e un codificatore simulati: il caso composto completo e l'interfaccia d'uso non sono ancora qualificati.
