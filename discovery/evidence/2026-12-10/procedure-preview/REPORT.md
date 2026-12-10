# R33 T16 — Anteprima in sola lettura di una procedura proposta

**Esito:** su una procedura di prova si vede che cosa entra o esce prima di intervenire sul testo in vigore. Un altro ambito, un'altra procedura, una versione superata o un testo di base diverso a parità di versione impediscono di formare l'anteprima. Nessuna approvazione, scrittura o adozione automatica.

## Comportamento verificato

- L'identità (ambito, procedura, revisione) proviene dalla copia locale fidata e viene confrontata con quella dichiarata dalla proposta. L'impronta SHA-256 si calcola sulla copia, non su un secondo testo portato dalla proposta. È un controllo di coerenza, non un'autenticazione.
- Anteprima in testo semplice con diff incentrato sulle righe modificate, impronta della base e della proposta. L'originale non cambia. CRLF, LF, assenza del newline finale e CR isolato non sono normalizzati o nascosti. I controlli di formato e le sequenze di escape sono resi visibili; il testo italiano stampabile rimane leggibile. Il risultato è da visualizzare come testo semplice, non come HTML, Markdown o patch eseguibile.
- Al massimo 8 KiB UTF-8 e 256 righe per ciascuna versione. Nessuna equivalenza artificiale tra Unicode composto e decomposto. Sono distinti la cancellazione di tutto il testo e il caso senza differenze.
- Otto gruppi di test, compreso un confronto con uguaglianza di byte su 100 coppie fissate; 12 regressioni della scheda e del perimetro fonti. Python 3.12.16, Linux x86_64, namespace di rete separato, fixture sintetiche e sola libreria standard.

## Comparatore selettivo e limiti

La proposta originaria distingue memoria procedurale, skill riusabili e miglioramento delle procedure: Hermes ed ECC sono piste, non componenti acquisiti. Per questo lotto è stato letto soltanto Hermes. Le [regole upstream sulle skill, al commit indicato](https://github.com/NousResearch/hermes-agent/blob/c78e1bdad78275ac02bd627efbcb351032603753/skills/AGENTS.md) descrivono sia la modifica puntuale sia la conservazione di copie per il Curator. Le [istruzioni di authoring](https://hermes-agent.nousresearch.com/docs/user-guide/skills/bundled/software-development/software-development-hermes-agent-skill-authoring) distinguono i ritocchi dalla riscrittura. In R33 la scelta sperimentale è separare il confronto dalla scrittura: nessun comando Hermes, Curator, plugin, servizio o codice donatore è stato eseguito o acquisito. Il [file LICENSE al pin](https://github.com/NousResearch/hermes-agent/blob/c78e1bdad78275ac02bd627efbcb351032603753/LICENSE) contiene MIT e una nota separata sulle credenziali di terzi; non è una qualifica delle dipendenze o degli adattatori. Non si presume come si comportino tutti i profili di approvazione Hermes.

Non sono provati autenticità della proposta, decisione del revisore, concorrenza di uno store, policy legali, provider reali, uso degli abbonamenti o Frame. Il successivo esperimento distingue il controllo prima di chiamare un adattatore dal controllo della risposta dopo la chiamata; il primo caso negativo è separato dai 20 test di questo lotto.

## Riproduzione

Dalla cartella di qualificazione:

    unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C /usr/bin/python3 -B -m unittest -v test_procedure_preview test_review_packet test_branch_sources
    env -i PATH=/usr/bin:/bin LC_ALL=C /usr/bin/python3 -B procedure_preview_example.py

Su Drive i tre file del prototipo e l'esempio sono consegnati insieme; le regressioni restano nel repository.
