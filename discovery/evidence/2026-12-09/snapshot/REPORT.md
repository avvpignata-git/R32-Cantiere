# R33 · T16 · Snapshot Frame: visibilità e arresto del processo

[Candidato craft-atomic, pin 3276492](https://github.com/storytold/craft-libs/tree/32764922248316a8888aa68721cda80c368d505b/crates/atomic). Prova release offline con Rust 1.100.1, Linux x86_64 e [macOS ARM64 nativo](https://github.com/avvpignata-git/R32-Cantiere/actions/runs/48249396918), su generazioni JSON sintetiche da circa 128 KiB. Chiusura e licenze del pin preservate. Nessun dato di studio e nessun sorgente upstream incorporato.

| Prova | Troncamento/scrittura diretta | Sostituzione atomica |
|---|---|---|
| Lettura mentre il writer è fermo a metà | File parziale | Generazione precedente intera |
| Lettore che aveva già aperto il file prima della sostituzione | Legge la nuova generazione | Resta sulla generazione precedente |
| Arresto forzato del processo dopo lo staging, prima del rename | Il file finale resta parziale | La generazione precedente resta intera; si rimuove un temporaneo orfano |

Esiti identici sui due sistemi. Il test esegue un vero arresto forzato del processo di prova mentre offre solo metà input, sincronizzata sullo staging, non simula un guasto del filesystem o una perdita di alimentazione. Non dimostra rollback, multi-writer, portabilità su file system di rete o pubblicazione atomica di più file. Non è una decisione sulla persistenza definitiva.

**Prossimo lavoro avviato:** prototipo con un controllo prima della sostituzione atomica. Deve rifiutare JSON troncato, chiavi duplicate, versione non ammessa e input oltre soglia senza perdere l'ultimo snapshot valido. Lo schema è sintetico e non impone lo schema Frame.
