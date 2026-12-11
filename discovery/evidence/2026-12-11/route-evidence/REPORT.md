# R33 · Qualificazione sperimentale del percorso a quota inclusa

R33 separa la disponibilità verificata di un percorso dalla possibilità tecnica di collegarsi. Nel banco, esamina solo il provider richiesto: preferisce il cloud quando i riscontri sono sufficienti; altrimenti può indicare il desktop dello stesso provider, soltanto se anche il desktop risulta idoneo. In assenza di un'opzione idonea non produce una scelta. Espone il motivo di ciascun esito.

Il riscontro è specifico per provider, percorso, profilo fittizio e gruppo di quota. Non viene riusato dopo scadenza, né in presenza di esiti discordanti sulla misurazione più recente. Una vecchia osservazione positiva non prevale su una nuova che dice che non c'è quota. Il periodo massimo e la scadenza dell'osservazione sono distinti; valori futuri o incoerenti non rendono idoneo il percorso.

Otto test Rust 1.100.1 con input fittizi, senza rete. Nessun programma legge una quota o attiva un collegamento. La validità, l'identità delle fonti e la completezza della misurazione sono responsabilità di un futuro chiamante attendibile; la condizione sintetica `IncludedAvailable` non deriva da un contatore reale in questo banco. Non verifica Codex Plus diretto dal cloud né Antigravity Free. Nessuna autorizzazione, spesa o scelta definitiva. La prova desktop già conclusa non è stata ripetuta.

Riproduzione in un ambiente Linux di prova (compilatore 1.100.1 già disponibile, percorso assoluto):
```sh
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C /percorso/rustc --edition=2024 -D warnings --test route_evidence.rs -o route_evidence.test
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C ./route_evidence.test --test-threads=1
```
