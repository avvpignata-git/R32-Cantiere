# T16 – Un riferimento letterale al testo estratto

11 dicembre 2026. Due testi fittizi vengono racchiusi da OpenSSL in due
CMS e inseriti in due PST generati in laboratorio. I moduli Rust
craft-pst e craft-ber, al pin `32764922248316a8888aa68721cda80c368d505b`,
estraggono il contenuto. Le funzioni già presenti in `work_citations.rs`
ricevono questi byte, non una riscrittura o una parafrasi. Lo script
aggiunge il nuovo test solo a una copia temporanea dei sorgenti del banco.
I dati di associazione pratica, documento, revisione e intervallo sono
forniti dalla fixture locale. SHA-256 calcolato con lo strumento GNU
esistente in laboratorio, nessuna implementazione crittografica nuova.

| Controllo | Esito |
|---|---|
| Contenuto originale nel progetto e versione attesi | Restituisce «È la fonte» |
| Stesso passaggio e stessa versione dichiarata, ma cambia il testo circostante | Rifiutato; impronta del contenuto diverso |
| Stessi byte in altra pratica o sotto altra revisione | Rifiutato |
| Intervallo che inizia a metà della lettera «È» | Rifiutato |

3 gruppi nuovi + 24 regressioni, Rust 1.100.1 Linux x86_64, rete isolata.
Nessun database o allegato reale, nessun GitHub Actions attribuito al
lotto. I donatori restano componenti non acquisiti e MIT OR Apache-2.0
al pin. Questa prova non convalida la firma, non attesta la provenienza
di un allegato e non certifica l'intero archivio: l'impronta riguarda
solo i byte del contenuto estratto (non il CMS o il PST). Nessun
meccanismo di autorizzazione, storico, Frame o invio.

## Riproduzione

Dalla directory `discovery/v2/qualification/rust-donors/craft-pst`:

```sh
bash qualify_pst_scope.sh /percorso/craft-libs /percorso/rustc
```

## Banco successivo, già avviato

Frammento lessicale di `craft-xml/src/write.rs` (nel repo donatore:
`crates/xml/src/write.rs`) allo stesso pin. Compilato in isolamento senza
i parser o le dipendenze del crate intero. Primo confronto: il testo
originario con caratteri italiani, segni XML e CRLF coincide dopo il
round trip con il parser indipendente della libreria standard Python.
Un carattere non rappresentabile secondo [XML 1.0](https://www.w3.org/TR/REC-xml/#charsets)
viene rifiutato prima di chiamare la funzione di escaping (questa può
scartarli). Per ora non è un lettore XML, un formato di deposito o un
lettore dei metadati certificati PEC. Nessun codice upstream copiato nel ramo.
