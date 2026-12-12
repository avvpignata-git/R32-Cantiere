# R33/T16 — Il contesto lo produce R33, non il banco dei due collegamenti

Il proiettore Rust già usato da R33 compone le sette sezioni del caso fittizio C1. Il prospetto obbligatorio ha entrambi i registri: quello che segnala una consegna e quello che non la conferma. La fonte di un'altra pratica non entra. I due lettori simulati (formati Codex App Server e ACP) ricevono lo stesso contesto, la stessa procedura e il medesimo prossimo passo. Il verificatore accetta la risposta completa e respinge, su entrambi, quella che perde la fonte contraria.

Il limite qui misura il JSON interno, non token o quota di un provider. Con spazio esatto per il nucleo, la nota accessoria cade ma i due registri rimangono. Con un byte in meno il proiettore non produce un pacchetto e il banco non costruisce nessuna delle due richieste. Numeri effettivi nei file BUDGET.txt e RESULTS.jsonl.

Tre prove nuove della catena completa, 63 regressioni (56 Node e 7 Rust): totale 66, da sorgenti Git pulite, rete isolata, senza credenziali o modello. Il caso è fisso: le fonti e la completezza sono note nel banco, verificate con un input indipendente. Non prova ricerca o interpretazione di fonti vere, selezione di un modello adeguato o migrazione reale fra piattaforme.

Riproduzione in un solo comando dalla radice del repository, con percorsi assoluti:
    bash discovery/v2/qualification/docx-source/qualify_projected_counter.sh RUSTC NODE
