# T16 — Prima prova Codex Plus tramite l'app desktop

Una sola richiesta fittizia, separatamente autorizzata, è partita dalla capsula generata col nucleo Rust del ramo e validata con `plus_canary_first.mjs`. Il ponte ufficiale dell'app Codex ha portato il testo nella chat di prova esistente, senza progetto, e ha restituito un nuovo turno completato. R33 ha letto la singola risposta finale e l'ha confrontata con il risultato atteso, ricavato da procedura, prossimo passo e fonte fittizi. Nessun copia-incolla.

La corrispondenza è esatta. Il controllo locale ha accettato il testo nella revisione corrente e respinto lo stesso testo sotto una revisione fittizia diversa. Quest'ultimo è un controllo offline sul risultato letto; non c'è stata una seconda inferenza. Nell'ultimo turno si osservano solo l'inoltro del ponte e il testo finale, non esecuzioni del modello su file o strumenti. Nessun documento, acquisto, nuovo thread o nuova chiave.

Le due finestre ufficiali sono rimaste le stesse; nessuna variazione visibile del contatore e nessun acquisto. Il confronto non misura il consumo effettivo della singola prova. Non si conserva nei depositi alcun valore di quota, identificatore o percorso privato.

**Perimetro verificato:** R33 → ponte app Codex → risposta Codex Plus → controllo R33. Non è stato collaudato un collegamento diretto dall'App Server cloud a Codex Plus. Il banco cloud precedente usava un simulatore per la risposta ed è una verifica distinta. L'autorizzazione alla singola prova è esaurita.

**Prossimo passo:** verificato sulla [documentazione ufficiale](https://learn.chatgpt.com/docs/app-server) che l'accesso ChatGPT diretto dall'App Server ha un flusso browser con callback locale. Va prima verificato che il browser privato e il processo cloud condividano quella callback, senza riutilizzare credenziali desktop né cambiare impostazioni account. Nessun nuovo accesso avviato.
