# R33 · Lo stesso incarico in due protocolli differenti

La proiezione effettiva del nucleo Rust ha prodotto un unico contesto con sette livelli e le sole fonti ammesse. Nel banco, l'incarico con procedura e prossimo passo identici è stato inserito nei messaggi Codex e [ACP v1](https://agentclientprotocol.com/protocol/v1/prompt-turn), senza modificare il testo. I due simulatori hanno fornito risposte con cicli diversi: il costruttore/lettore Codex già usato in T16 e un banco ACP limitato ai frammenti di un unico messaggio di testo e a una conclusione esplicita.

Avviato il secondo percorso, l'esito del primo non può diventare il suo risultato. Il banco verifica anche il collegamento locale al peer, sessione e richiesta, e confronta l'impronta dell'intero incarico: se il testo cambia senza nuovo numero di revisione, scarta lo stesso la risposta. Frammenti non conclusi, cancellazione e richieste di strumenti non producono un risultato nel banco. ACP v1 non attribuisce un ID di turno a ciascun frammento di questo tipo: il test assume un solo prompt attivo per il peer e la sessione fittizi, e non dimostra correlazione concorrente, autenticità o protezione contro la ripetizione del medesimo input nello stesso stato.

Sei gruppi di prova offline, senza processi di modello o provider, credenziali, richieste effettive, dati reali, o modifiche a pratiche. Il risultato non qualifica Antigravity reale o un accesso diretto dal cloud. Il collegamento già testato sul PC non è stato ripetuto. Il perimetro del banco esclude strumenti, store e connettori.

Riproduzione nel layout del repository: <code>bash discovery/v2/qualification/codex-wire/qualify_dual_wire.sh /percorso/rustc /percorso/node</code>.
