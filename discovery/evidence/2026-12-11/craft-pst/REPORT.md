# T16 – craft-pst: inventario in sola lettura di un archivio fittizio

11 dicembre 2026. Rust 1.100.1, Linux x86_64, compilazione ed esecuzione
con rete isolata. [craft-pst](https://github.com/storytold/craft-libs/tree/32764922248316a8888aa68721cda80c368d505b/crates/pst)
al commit `32764922248316a8888aa68721cda80c368d505b`. Il manifest
non dichiara dipendenze di runtime ed eredita MIT OR Apache-2.0.
Il README attribuisce l'origine a [MailCraft](https://github.com/UCSLabs/mailcraft/tree/a44a45013d1c6396229c40ab60172d1882b368d5/crates/pst):
al commit indicato verificati manifest, presenza di LICENSE-MIT,
LICENSE-APACHE e NOTICE che attribuisce il prodotto ai contributori
MailCraft. Il modulo MailCraft originale dichiara mailcraft-charset;
nella versione craft-pst si tratta di un confine diverso. Non trasferiti
sorgenti, marchi o asset; un eventuale riuso richiede di conservare
le attribuzioni pertinenti e verificare la chiusura del perimetro scelto.

Il rlib senza feature è stato compilato separatamente da quello con
`test-support`, che genera soltanto archivi fittizi per i test.
Un test upstream e tre R33 superati:

- Cartella, oggetto Unicode e nome allegato coincidono con gli attesi.
  L'allegato binario, inclusi CRLF, NUL e byte FF, è identico.
- Un limite inferiore di un byte mantiene i metadati leggibili,
  ma rifiuta l'apertura del corpo dell'allegato.
- Una copia contenente soltanto i primi 32 byte non viene aperta
  come archivio.

Questo è un banco con writer e reader dello stesso donatore, non un
confronto indipendente con Outlook o un secondo lettore.
Non copre conversione dei codepage, PST reali, migrazione, firme,
recupero o certificazione del formato. Nessuna suite proptest o
craft-testkit eseguita, nessun GitHub Actions attribuito al lotto.

## Riproduzione

Dalla directory `discovery/v2/qualification/rust-donors/craft-pst`:

```sh
bash qualify_pst_first.sh /percorso/craft-libs /percorso/rustc
```

## Banco seguente già avviato

`qualify_pst_cms_first.sh` combina i due componenti Rust senza interfaccia
grafica: un allegato CMS generato da OpenSSL con credenziali effimere
resta identico dopo il passaggio attraverso il contenitore PST fittizio;
l'estrattore BER ne ricava esattamente il testo d'origine. Primo test
integrato e tre regressioni superati in isolamento. Nessuna attestazione
di firma o PEC. Da provare il confine quando l'allegato è assente,
oltre limite o non contiene un documento incorporato.
