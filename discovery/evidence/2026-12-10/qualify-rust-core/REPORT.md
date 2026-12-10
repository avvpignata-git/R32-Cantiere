# R33 · Collaudo offline del nucleo Rust con un comando

Il ramo sperimentale contiene ora un comando unico che riproduce quattro suite in isolamento di rete Linux, su dati sintetici e senza installare nulla. Verificato partendo da un'estrazione pulita dei sorgenti T16; le impronte di tali file erano identiche prima e dopo l'esecuzione.

| Suite | Gruppi eseguiti |
| --- | ---: |
| Selezione della bozza | 105 |
| Intervalli delle citazioni | 14 gruppi su 1.160 verifiche dell'intervallo |
| Selezione del contesto | 60 |
| Composizione bozza-fonti-contesto | 21 |

Tutti superati: 200 esecuzioni di gruppi, di cui tre test interni ricompaiono in due suite. Non è il numero di singole asserzioni e non indica copertura produttiva. Due prove ulteriori impediscono un falso esito positivo con un percorso relativo o un eseguibile locale che non funziona come compilatore.

Richiede Linux con namespace utente/rete, Rust 1.100.1 già disponibile, Python 3 e GNU sha256sum per il laboratorio. Se l'isolamento manca, il comando si ferma prima di compilare; non tenta un'esecuzione in rete. Non installa toolchain, non attiva API o modelli e non tocca repository, dati veri, main o Frame. Non equivale alla prova degli abbonamenti T17.

Dalla directory `discovery/v2/qualification/harness-matching`:

```sh
RUSTC=/percorso/assoluto/rustc sh qualify_rust_core.sh
```

**Lotto successivo avviato:** scheda leggibile per la revisione umana di una proposta sintetica. Il primo test verifica che proposta e decisioni approvate non vengano confuse; mostra l'estratto disponibile e non divulga il riferimento dell'altra bozza. La scheda non scrive, non approva e non duplica il cambio modello.
