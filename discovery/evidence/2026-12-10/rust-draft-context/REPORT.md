# R33 · Prova composta Rust: bozza, fonti e contesto

**Esito:** 21 test in isolamento di rete su Linux x86_64 con Rust 1.100.1, di cui quattro del comportamento composto; il differenziale precedente del contesto ha inoltre ripassato i suoi 60 casi. Solo dati sintetici.

R33 prepara il contesto della bozza in lavoro. I sei livelli forniti sono validati prima di chiamare il verificatore; il settimo, le fonti, viene costruito internamente e porta la revisione della selezione. Le fonti comuni compaiono una volta; quelle della bozza inattiva non entrano nel pacchetto. Fonti scadute, alterate, estranee o non approvate non lasciano un ID nemmeno nell'audit. L'audit distingue i riferimenti attivi e validi esclusi per spazio da un conteggio delle fonti non disponibili. Passando da A a B restano invariate procedura e decisioni approvate. Un progetto o albero incongruente non avvia il verificatore né la codifica.

Codificatore di prova ristretto; la verifica del contenuto nel collaudo usa GNU sha256sum locale come nei test precedenti. Il pacchetto include abstract già approvati, non il testo del documento. Nessun login, modello, connettore reale, archivio, PDF o Frame; nessuna decisione per l'architettura definitiva. Il controllo dei riferimenti non autentica la fonte né valuta la pertinenza giuridica.

**Passo distinto avviato:** un comando riproducibile di collaudo offline del nucleo; la prima versione compila ed esegue il flusso composto da una directory temporanea, con rete isolata e senza installare nulla. A seguire consolida gli oracoli separati e la guida per riprodurre/leggere i risultati.

## Riproduzione

Dalla directory dei sorgenti:
```sh
RUSTC=/percorso/assoluto/rustc sh qualify_rust_core.sh
```

Per il differenziale del contesto usare il comando nel rapporto `rust-context`. I log inclusi sono dell'esecuzione di laboratorio.
