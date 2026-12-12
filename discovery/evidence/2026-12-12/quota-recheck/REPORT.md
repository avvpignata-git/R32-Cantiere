# R33 · Ricontrollo della disponibilità prima di cambiare collegamento

**Esito:** quando il primo collegamento fittizio cade, il secondo non parte sulla base di una verifica vecchia. Nel banco entrambi i percorsi sono disponibili al tempo di prova 20; il riscontro del secondo scade al tempo 23. Se la caduta richiede il cambio proprio al tempo 23, il secondo processo non viene nemmeno aperto. Con un nuovo riscontro valido per quel profilo, il secondo riceve lo stesso incarico, senza frammenti della risposta precedente.

Il supervisore interroga subito prima del tentativo il verificatore Rust T16 già qualificato. Il banco esclude anche prova assente o non verificata, quota esaurita, indicazione a consumo, osservazioni discordanti o future, e prova relativa a un altro profilo o monte quota. Se il verificatore non restituisce un riscontro valido, non parte alcun collegamento. Se il primo risponde, il secondo non viene neppure controllato.

**Evidenze:** 6 gruppi nuovi e 21 regressioni da sorgente Git pulito, proiettore e verificatore Rust reali, processi dei due collegamenti fittizi, clock e osservazioni sintetici. Nessuna osservazione dai servizi, nessun accesso all’account o verifica della quota effettiva, nessuna garanzia di costo del servizio. Nessun dato professionale o altro invio a Codex sul PC.

Ripetere: `bash discovery/v2/qualification/codex-wire/qualify_restart.sh RUSTC NODE`. I casi si appoggiano a `route_evidence.rs` già presente nelle evidenze T16, senza reimplementarne le regole in JavaScript.
