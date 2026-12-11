# T16 – craft-sqlite: lettura di due modifiche successive

11 dicembre 2026. Seguito della [prima qualificazione del crate](../craft-sqlite/REPORT.md),
senza modifiche al codice di craft-sqlite. Due aggiornamenti confermati in una
fixture SQLite da 512 byte per pagina. Dal file principale copiato a scritture
ferme nell'unica connessione di laboratorio e dai suoi WAL della medesima
sequenza, sono state create sei copie distinte. Il probe Rust misura solo
la lunghezza del prefisso utile. SQLite 3.46.1 legge ogni copia come
oracolo indipendente tramite SELECT.

| Copia | Prefisso Rust | Valore restituito da SQLite |
|---|---:|---|
| Solo file principale iniziale | 0 byte | iniziale |
| Primo aggiornamento | 568 byte | prima |
| Due aggiornamenti | 1.104 byte | seconda |
| Ultimo frame incompleto | 568 byte | prima |
| Coda incompleta dopo due aggiornamenti | 1.104 byte | seconda |
| File principale dopo checkpoint, senza WAL | 0 byte | seconda |

Un prefisso integro non prova che quei file derivino dalla stessa copia.
Lo scanner Rust non ricostruisce le righe; il dato qui è letto da SQLite.
Per trasferimenti veri non usare la verifica come garanzia di un backup
consistente. Riferimento: [documentazione SQLite sul WAL](https://www.sqlite.org/wal.html).
Nessun database reale, test Mac/Windows o acquisizione definitiva.

Riproduzione in Linux x86_64 con rustc 1.100.1, rete isolata, stesso script
`discovery/v2/qualification/rust-donors/craft-sqlite/qualify_craft_sqlite.sh`.
Rieseguiti i 18 test upstream, il confronto di 40 campi e il rifiuto della
copia principale troncata. I sei esiti sono nuovi per questo confronto,
non sei test upstream. Nessun CI attribuito al lotto.

## Lotto seguente

Compilato in isolamento solo `crates/docpath/src/names.rs` e la funzione
`is_dos_device` da `lib.rs`, da cui dipende. Il crate intero dichiara
serde nel manifest e nel lockfile, a differenza di quanto suggerisce il
README; il frammento dei nomi usa invece soltanto la standard library.
Il titolo di prova diventa un nome di esportazione; il valore di ripiego
è restituito senza riscrittura e deve essere controllato dal chiamante.
Avviato il confronto su nomi, collisioni ed estensioni, senza aprire
collegamenti, file indicati dai documenti o connessioni di rete.

Ripetizione del primo test nel percorso
`discovery/v2/qualification/rust-donors/craft-docpath-names`:
`bash qualify_docpath_names.sh /percorso/craft-libs /percorso/rustc`.
Lo script estrae dal pin `32764922248316a8888aa68721cda80c368d505b` in
una directory temporanea, con gli stessi testi MIT OR Apache-2.0 del
repository; nessun sorgente del donatore è depositato.
