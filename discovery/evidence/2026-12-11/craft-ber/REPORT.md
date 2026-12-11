# T16 – craft-ber: estrazione del contenuto incapsulato, non verifica firma

11 dicembre 2026. Rust 1.100.1, Linux x86_64, isolamento di rete.
[storytold/craft-libs, crates/ber](https://github.com/storytold/craft-libs/tree/32764922248316a8888aa68721cda80c368d505b/crates/ber)
al commit `32764922248316a8888aa68721cda80c368d505b`. Il manifest
non dichiara dipendenze; edizione 2024, Rust 1.95 e licenza MIT OR
Apache-2.0 ereditati. Due testi di licenza e NOTICE al livello del
repository. Sorgente compilato nel laboratorio, non vendorizzato.

Sette test upstream superati. Il banco ha usato [OpenSSL cms](https://docs.openssl.org/3.5/man1/openssl-cms/)
3.5.10 come generatore e confronto indipendente sui byte; le fixture
contengono solo testo, una chiave e un certificato auto-firmato generati
nel temporaneo e rimossi dopo il test. Il comando di riferimento
verifica le firme delle fixture, ma disabilita la validazione del
certificato auto-firmato (nessuna attestazione d'identità).

| Contenitore fittizio | Esito del componente Rust |
|---|---|
| CMS con contenuto incorporato, DER | Byte identici a quelli originali e restituiti da OpenSSL |
| CMS con contenuto incorporato, BER streaming | Stesso riscontro |
| Firma separata, file esterno disponibile solo a OpenSSL | Nessun contenuto incorporato, nessun byte estratto |
| Contenitore troncato | Rifiutato, nessun byte estratto |

Candidato all'estrazione in sola lettura di un contenuto da lavorare.
Non certifica che il contenitore, la firma, il mittente o il messaggio
PEC siano autentici, e non sostituisce la validazione crittografica.
Nessun dato reale, benchmark di produzione, GitHub Actions o adozione.

## Riproduzione

Dalla directory `discovery/v2/qualification/rust-donors/craft-ber`:

```sh
bash qualify_ber_first.sh /percorso/craft-libs /percorso/rustc
```

## Lotto seguente, già iniziato

[craft-pst](https://github.com/storytold/craft-libs/tree/32764922248316a8888aa68721cda80c368d505b/crates/pst)
allo stesso pin: prodotto un rlib senza attivare i supporti di test;
separatamente compilato con `test-support` per l'unico test upstream
che genera un archivio fittizio, lo riapre e verifica cartella e oggetto
del messaggio. Test superato, nessuna dipendenza di runtime dichiarata;
manifest elenca dipendenze di sviluppo non esercitate. L'origine è
MailCraft (`a44a45013d1c6396229c40ab60172d1882b368d5` come da README);
riesaminare la chiusura delle licenze prima di riuso. Non è ancora una
prova indipendente del formato né una migrazione di posta.
