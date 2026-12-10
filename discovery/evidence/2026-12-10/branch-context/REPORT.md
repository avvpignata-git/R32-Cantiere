# R33 · Fonti della bozza attiva nel contesto

**Esito:** 13 gruppi di test in isolamento di rete su Linux, di cui 6 nuovi e 7 di regressione del limite dati; soltanto fixture sintetiche e libreria standard Python. Nessun provider, applicazione di terzi, pratica reale o accesso a servizi.

Il contesto di lavoro conserva i sette livelli, ma il livello fonti viene derivato localmente. Il ramo attivo eredita i riferimenti associati ai suoi antenati, inclusa la radice comune, senza duplicati. Sono ammissibili solo i riferimenti locali esplicitamente associati, ammessi nel progetto e ancora risolvibili sulla versione registrata, con un abstract approvato. Un riferimento proprio di una bozza inattiva non compare né nel pacchetto né nell'audit. Audit locale: conteggio aggregato delle fonti non disponibili e lista distinta delle sole fonti ammissibili omesse per limite. Prima dell'invio simulato non si esporta lo snapshot: il pacchetto contiene solo gli abstract approvati che entrano. La consultazione locale separata richiede un ID esatto e restituisce il solo estratto, non tutto il documento.

I cataloghi e i sei livelli forniti al prototipo sono dati locali già validati; non è autorizzazione di produzione, filtro semantico dei loro testi o validazione giuridica. La lettura manuale del riferimento è distinta dall'ammissione del suo abstract nel pacchetto: i limiti del pacchetto non sono permessi di lettura. Il contatore di selezione non è una transazione. Nessuna prova PDF, OCR, archiviazione definitiva, Frame o T17 live.

```sh
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C /usr/bin/python3 -B -m unittest -v test_branch_sources test_context_budget
```

**Lotto successivo iniziato:** replay unitario offline; due formati simulati restituiscono lo stesso digest per il pacchetto della bozza selezionata e conservano procedura e decisione. Primo test in-process passato; orchestrazione, codec in processi distinti e rifiuto di risposte incongrue ancora da verificare.
