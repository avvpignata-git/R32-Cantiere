# T16 – craft-docpath: suggerimenti di nome per i file esportati

11 dicembre 2026. Rust 1.100.1, Linux x86_64, compilazione ed esecuzione
offline in directory temporanea. Sorgente
[storytold/craft-libs](https://github.com/storytold/craft-libs/tree/32764922248316a8888aa68721cda80c368d505b/crates/docpath)
a `32764922248316a8888aa68721cda80c368d505b`: il solo `names.rs` e
la funzione `is_dos_device` di `lib.rs`. Test originali da
`names_tests.rs`. Licenza MIT OR Apache-2.0, due testi e NOTICE verificati
al livello del repository. Nessun sorgente upstream incorporato in R33.
Il modulo estratto richiede soltanto std; serde è invece una dipendenza
dichiarata dal crate completo, confermata dal lockfile.

Undici test superati: sei upstream, cinque R33. Il frammento propone
nomi singoli e conserva l'estensione nei casi provati; non apre
collegamenti, non decide la cartella e non verifica il filesystem.

| Condizione | Esito osservato |
|---|---|
| Titolo con segni inadatti a un nome | Produce un suggerimento con estensione intatta |
| Maiuscole/minuscole | La numerazione dipende dal confronto applicato dal chiamante |
| Due forme Unicode di «caffè» | Restano distinte; il modulo non le normalizza |
| Nome lungo già abbreviato, poi numerato | Mantiene l'estensione, ma supera il budget del nome previsto dal modulo |
| Tutte le proposte occupate | Dopo 10.000 tentativi restituisce comunque l'ultimo nome |
| Valore di ripiego | Restituito com'è; non va preso direttamente da un allegato |

Indicazione d'acquisizione: candidato per **suggerire** il nome di un
allegato o di un atto esportato, non per scegliere un percorso o
garantire un salvataggio senza sovrascrittura. In un eventuale uso,
riesaminare lunghezza e disponibilità del nome finale e far rispettare
il non-sovrascrivere al salvataggio stesso. Il confronto Unicode del
test è una coppia controllata e la prova sui nomi riservati è lessicale:
non certificano i filesystem di macOS o Windows. Nessuna decisione
architetturale, acquisto, scrittura su atti o acquisizione definitiva.

## Riproduzione

Dalla directory `discovery/v2/qualification/rust-donors/craft-docpath-names`:

```sh
bash qualify_docpath_names.sh /percorso/craft-libs /percorso/rustc
```

## Lotto seguente, già iniziato

[craft-ber](https://github.com/storytold/craft-libs/tree/32764922248316a8888aa68721cda80c368d505b/crates/ber)
allo stesso pin: libreria Rust senza dipendenze dichiarate, compilata
offline. Sette test upstream e una prova R33 di estrazione byte per
byte dal contenitore DER prodotto da OpenSSL con chiave e certificato
locali effimeri, nessuna identità o documento reale. È solo estrazione
dell'allegato: non dice che la firma sia valida o che la PEC sia
autentica. Script separato nella directory craft-ber. Nessun CI.
