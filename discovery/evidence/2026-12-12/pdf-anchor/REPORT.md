# R33 · Citazioni PDF vincolate alla fonte esatta

**Esito:** su due PDF fittizi, una citazione già verificata resta legata alla pratica, al documento, alla revisione, all’impronta del file, alla pagina e all’estrattore che ha prodotto la posizione. La stessa frase con la stessa posizione su un’altra pagina non può sostituirla.

- **Pagina.** Identico “quindici giorni”, identico intervallo di glifi su entrambe le pagine. L’ancora di pagina 1 è rifiutata su pagina 2, dove funziona solo quella costruita per pagina 2.
- **File.** Un PDF con un commento diverso rimane leggibile e restituisce lo stesso testo, ma richiede una nuova impronta. La vecchia citazione è respinta anche senza cambio della revisione nominale.
- **Ambiguità.** La seconda fixture contiene due occorrenze nella stessa pagina. La ricerca della sola frase non sceglie in automatico. Una posizione esplicita, dentro il testo e con la stessa frase, resta verificabile.
- **Testo incompleto.** La risoluzione e la scelta automatica rifiutano una pagina segnalata come troncata. La prova imposta la segnalazione su una copia testuale in memoria: non è una dimostrazione di rilevamento universale dei troncamenti. Bloccati anche intervallo invalido, altro estrattore, progetto, documento o revisione errati.

Cinque gruppi di controlli, più il confronto base riuscito su entrambe le pagine, da sorgenti Git puliti, in ambiente senza rete. Nessun input professionale e nessun modello. Il formato di prova usa indici di glifi, non byte, del [lettore PdfCraft al pin 48e99a2](https://github.com/storytold/pdfcraft/blob/48e99a2f6ba1c27626429a0589dc7c504a3ab8a4/crates/render/src/text.rs). Licenze e dipendenze documentate nel lotto pdf-citation; aggiunto un uso diretto di sha2 0.11.1 già presente nel lock. Nessuna pretesa di autenticità della fonte, resa grafica, OCR o qualità di impaginazione.

Ripetizione: stesso comando del lotto pdf-citation, argomento finale `anchor`. Non occorrono nuovi dati o servizi.
