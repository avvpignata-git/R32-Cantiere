# R33 | Sette livelli di contesto senza tagli silenziosi
10 dicembre 2026 · Esperimento T16 · dati sintetici

## Risultato
Il prototipo seleziona il contesto prima di scegliere il modello. Nel pacchetto ogni livello obbligatorio ha un testo minimo e una revisione: regole dello Studio, competenze dello specialista, regole della materia, panoramica della pratica, questione specifica, riferimenti delle fonti, incarico e stato del lavoro. Non si apre il Frame e non si cambia il suo formato: la questione è una fixture. Il prototipo non è il Context Engine definitivo.

Se il massimo non basta nemmeno per questi campi, il prototipo non produce alcun pacchetto. Quando la base entra, aggiunge soltanto abstract facoltativi approvati e appartenenti allo stesso progetto, in ordine esplicito, con spareggio per ID. Se uno non entra valuta i successivi: è un algoritmo deterministico, non un'ottimizzazione semantica. Il registro locale conserva gli ID approvati omessi per spazio, ma non rivela ID o testo degli elementi non autorizzati o di altro progetto; ne registra solo il numero. Il limite è sui byte UTF-8 del JSON, non sulla quota o sui token di un modello.

Sette gruppi superati su Linux senza rete: presenza dei sette livelli e delle revisioni, limite esatto e immediatamente inferiore, UTF-8 multibyte, ordine stabile e omissioni, separazione fra progetti, interruzione per livello obbligatorio fuori perimetro, duplicati e falsa approvazione. Nessuna inferenza o accesso a documenti reali; le etichette di ambito nelle fixture non costituiscono autorizzazione di produzione.

## Raccordo progettuale
La presa in carico riguarda la direzione registrata nella [issue T17](https://github.com/avvpignata-git/R32-Cantiere/issues/4#issuecomment-7569370816) e le caratteristiche in [specifica](https://github.com/avvpignata-git/R32-Cantiere/issues/4#issuecomment-7569400916). I sette livelli di provenienza del contesto recuperati dalla progettazione non vanno confusi con i tre gradi di dettaglio di [OpenViking, pin fa4ce96](https://github.com/volcengine/OpenViking/blob/fa4ce96ec61b3b4529751a24f288f8c269d5913e/docs/en/concepts/03-context-layers.md). Di OpenViking si riprende solo il comportamento documentato di cominciare con poco e aprire l'originale su richiesta; la sua architettura non entra in R33. Non è stato eseguito né copiato codice OpenViking. Gli accessi reali Antigravity e Codex restano seguiti in Work T17, non duplicati.

## Prossimo lavoro già avviato
Primo esperimento di collegamento fra un riferimento e il passaggio esatto della fonte. Un estratto sintetico si apre quando byte e impronta coincidono; se il documento cambia non si mostra come se fosse la stessa fonte. Primo test passato. Da completare: perimetro di progetto, revisione e approvazione, limiti dell'estratto, e confronto mirato con DocAtlas per l'ancoraggio alle pagine.

Riproduzione dalla cartella del codice: `python3 -B -m unittest -v test_context_budget test_source_anchor`. I test sono stati eseguiti in isolamento Linux.
