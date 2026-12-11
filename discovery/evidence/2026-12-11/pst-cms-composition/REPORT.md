# T16 – Un percorso Rust da un archivio fittizio al contenuto incorporato

11 dicembre 2026. Due componenti compilati a rete isolata, senza Outlook,
interfaccia grafica o servizio di importazione: craft-pst e craft-ber di
[storytold/craft-libs](https://github.com/storytold/craft-libs/tree/32764922248316a8888aa68721cda80c368d505b),
pin `32764922248316a8888aa68721cda80c368d505b`. Licenza MIT OR Apache-2.0;
nessun codice del donatore depositato. Si seleziona un messaggio e un allegato
per indice nella fixture. Il nome conservato nell'archivio non viene usato
come percorso. Il codice non scrive file e non segue riferimenti esterni.

| Fixture | Esito |
|---|---|
| Contenuto incorporato, limite esatto | Restituisce i byte originali |
| Nessun allegato o indice inesistente | Nessun contenuto |
| Limite inferiore di un byte | Nessun contenuto, l'allegato non viene aperto |
| Firma separata o file ordinario | Nessun contenuto incorporato restituito |

Il limite massimo del banco è 65.536 byte per corpo di allegato passato al
decoder; non misura il totale dei byte necessari per leggere un archivio.
Lo stesso donatore genera e legge il PST. OpenSSL genera indipendentemente
i contenitori CMS di test con credenziali effimere. Nessuna validazione di
firma o PEC, nessuna migrazione e nessuna prova con posta reale.

## Riproduzione

Dalla directory `discovery/v2/qualification/rust-donors/craft-pst`:

```sh
bash qualify_pst_cms_first.sh /percorso/craft-libs /percorso/rustc
```

Sette gruppi nel primo eseguibile (quattro di composizione, tre regressioni
PST). Nel secondo, cinque gruppi: un primo raccordo al Core, il precedente
test del primitivo UTF-8 e tre regressioni PST ripetute. Nessun CI attribuito.

## Raccordo al Core già avviato

La prova `pst_source_excerpt.rs` passa il contenuto effettivamente estratto
al primitivo Rust già qualificato `source_slice.rs`. Con intervallo scelto
localmente restituisce solo «contenuto fittizio»; non produce la formulazione
diversa «contenuto approvato». Il primitivo non certifica l'identità della
fonte, la revisione o il digest: occorre collaudare quel raccordo separatamente,
senza promuovere a fonte attendibile l'allegato solo perché è leggibile.
