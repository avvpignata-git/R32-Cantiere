# R33 · Collaudo offline ripetibile

Da una copia pulita del branch, un comando ripete i quattro banchi con dati fittizi: conservazione del testo e limite del pacchetto, regole vigenti, passaggio dello stesso incarico fra due protocolli, compatibilità dell'anteprima Codex. L'uscita distingue i quattro risultati. Se manca uno strumento o un pezzo fallisce, restituisce un errore e non dichiara superato il collaudo.

Quattro suite superate da estrazione Git pulita del commit f6723fc85971b6506da31a1dcdbb1e26725a768b più il nuovo launcher. Due controlli negativi: rimozione di un file di prova in una copia separata, prima del collaudo (codice 1, nome della suite fallita) e percorso Node inesistente (codice 2, nessuna suite dichiarata riuscita). Nessun provider avviato o contattato. Il comando usa la toolchain esistente e fonti già presenti.

**Stato dei collegamenti:** il passaggio via app Codex sul PC è stato verificato in una singola prova separata; [evidenza della prova](../../2026-12-11/codex-plus-desktop/REPORT.md). L'uso diretto dal cloud e Antigravity con un account reale non sono verificati da questo banco. I protocolli qui sono simulati; nessun costo, accesso, versione operativa, dato dello studio o modifica del Frame.

Riproduzione su Linux con namespace di rete, Rust e Node: <code>bash discovery/v2/qualification/codex-wire/rehearse_r33.sh /percorso/rustc /percorso/node</code>.
