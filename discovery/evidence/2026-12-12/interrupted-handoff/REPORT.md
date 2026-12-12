# R33 · Ripresa dopo interruzione del primo collegamento

**Esito:** quando il primo collegamento simulato cade a metà risposta, il secondo riceve lo stesso incarico, con la stessa procedura, lo stesso contesto e lo stesso passo successivo. Non riceve né riutilizza il frammento di risposta del primo. Il controllo si basa su ciò che i due processi leggono realmente, non soltanto sull’uguaglianza di due richieste preparate in memoria.

- **Interruzione:** errori di uscita, tempo scaduto, risposta parziale anche con uscita normale. Se il primo processo termina con errore, nemmeno una risposta finale già presente nel buffer vale come risultato.
- **Quando non ripartire:** secondo percorso non disponibile nel banco, contesto o versione cambiati durante l’interruzione, oppure possibile effetto esterno. Il caso con possibili effetti è una verifica di arresto: non è stato eseguito alcun effetto. Se il primo ha risposto correttamente, il secondo non parte.
- **Quando non accettare:** anche a risposta completa del secondo, il banco ricontrolla la versione vigente prima di accettarla. Un incarico con procedura non attesa è rifiutato da entrambi i processi.
- La decisione di ritentare automaticamente riguarda solo l’incarico fittizio di sola lettura. Non è verifica di quota, gestione di permessi, cronologia di decisioni o esecuzione esattamente una volta.

**Evidenze:** 9 test nuovi più 6 regressioni dei protocolli. Due processi fittizi distinti leggono dal proprio input il messaggio nel formato ACP o Codex del banco; entrambi ne verificano impronta, pratica, versione, procedura, sette livelli di contesto e prossimo passo. È qualificata l’interruzione del singolo processo, non il riavvio del supervisore, dell’intero servizio o del computer. Nessun provider contattato, nessun invio al Codex sul PC, nessun dato professionale e nessuna spesa.

Ripetere da sorgenti Git puliti: `bash discovery/v2/qualification/codex-wire/qualify_restart.sh RUSTC NODE`. Compila il proiettore Rust e ripete le prove con rete disabilitata.
