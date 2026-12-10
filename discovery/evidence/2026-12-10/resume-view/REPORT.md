# R33 · Risposta vincolata alla vista da cui parte il lavoro

**Esito:** 36 gruppi di test su Linux in namespace di rete isolato: 7 nuovi test della vista composta e 29 regressioni su rami, fonti, ancore e limite del contesto. Solo dati sintetici e Python standard library. Nessuna chiamata a modelli, servizio, dato reale o scrittura di stato.

La vista di ripresa combina contesto con sette livelli e fonti proiettate, progetto e radice, bozza attiva e versione di selezione, procedura e ID delle decisioni approvate. Il digest riguarda quella precisa vista locale. Una ricevuta da un formato simulato può solo riportare il digest e confermare gli ID; non può cambiare bozza, procedura o approvazioni. Una risposta da A viene scartata dopo il passaggio a B, anche se le decisioni coincidono. Tornare ad A non riabilita la ricevuta vecchia. Cambi al compito, alla versione procedurale o l'esclusione di una fonte invalidata che prima figurava nel pacchetto danno un digest diverso.

Il chiamante deve ricostruire il pacchetto corrente dal proprio stato locale fidato prima della verifica. L'impronta non è una firma, non attesta comprensione, non impedisce il riuso della stessa ricevuta su una vista identica e non fornisce transazioni o autenticazione. Il collaudo usa due forme JSON sintetiche nello stesso processo, non scambia richieste con provider e non duplica la dimostrazione generica di T17. Nessun Frame coinvolto.

```sh
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C /usr/bin/python3 -B -m unittest -v test_replay_demo test_branch_sources test_context_budget test_source_anchor test_work_branch
```

**Lotto successivo iniziato:** riprodurre le stesse regole nel nucleo Rust. Prima prova del cambio bozza compilata e superata offline con Rust 1.100.1, libreria standard; un caso verifica restino immutate la procedura e le decisioni, e che una richiesta obsoleta fallisca. Non è ancora un port completo: genealogia, differenziale automatico e semantica dei limiti da completare. Nessuna dipendenza di terzi o scelta di acquisizione.
