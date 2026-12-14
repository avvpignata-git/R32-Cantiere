# C5 · Consegna a PCR-LAB: inventario indipendente

**Candidata sintetica, non vigente.** Il controllo letterale può essere
corretto anche quando la selezione dell’analista nasconde il registro
contrario. La variante aggiunge una sola regola: consultare l’inventario
indipendente dello stesso incarico e revisione; distinguere omissione ed
esattezza letterale; astenersi sulla completezza se l’inventario manca.
Identità, prescrizione, procedura e dipendenza della r2 restano identiche.
Nessuna skill di produzione, sorgente o atto dello Studio è cambiato.

## Cosa è stato provato

Il [criterio predepositato](CRITERI.md) è invariato. Stesso input sintetico
e stesso valutatore di riferimento dove applicabile; sei esecuzioni per
braccio (l’ultimo criterio si divide in origine errata e revisione errata).
Node v24.24.0, namespace senza rete. Avvio dalla cartella del deposito:

```sh
sh reproduce.sh
```

[Esiti](RESULTS.tsv): il controllo senza skill è solo un confronto
testuale. Il controllo r2 rileva i due errori di attribuzione e il
contrasto presente, ma non il registro omesso o l’inventario assente.
Con la regola r3 i due difetti sono segnalati separatamente, il contrasto
resta aperto, il caso concorde non viene bloccato e i due riferimenti
errati restano non verificabili, non falsi. Nessun input modificato.

Questa differenza è **implementata nel banco**, non appresa dal modello.
Il banco non esegue le frasi della skill, non misura prestazioni
cognitive e non dimostra che un agente segua la candidata. L’inventario
indipendente è fornito al banco; la sua costruzione e completezza nel
prodotto non sono provate. Nessun modello, costo, caso riservato o
effetto esterno.

## Passaggio di mano

- Al rispondente montare **soltanto** la risorsa del braccio assegnato
  (nessuna, [r2 sintetica](https://github.com/avvpignata-git/R32-Cantiere/blob/d2bdaea8af6fcd1746c0c0bd47c36ec0dc90c666/discovery/evidence/2026-12-14/brain-adapters/source/resource.json)
  oppure [r3 candidata](candidate/resource.json) con il suo riferimento),
  il materiale del singolo caso e gli strumenti identici. Non montare
  questa cartella, il banco, il report, gli altri bracci o le chiavi.
- Chi dirige PCR-LAB seleziona separatamente casi non visti, rubriche
  e modalità. Presentare l’inventario attraverso la stessa fonte
  indipendente a ogni braccio, senza suggerire che cosa cercare.
  Il Cantiere verifica separatamente correzione, regressioni e
  trasferibilità prima di proporre l’adozione. Nessuna autopromozione.
