# R33 · Citazione vincolata al punto del Word

Sul DOCX sintetico già qualificato, ogni lettura lega la citazione a progetto, documento, revisione, impronta SHA-256 del pacchetto, origine strutturale e intervallo di byte. R33 riconosce le stesse parole nel paragrafo revisionato e nella nota, ma non le scambia. La vista «prima» resta distinta. La citazione precedente non è più valida se si aggiunge perfino un semplice commento ZIP senza cambiare il testo; una nuova impronta sul pacchetto modificato verifica di nuovo l'estratto. L'intervallo deve rispettare i confini UTF-8 e la frase deve coincidere letteralmente.

Cinque nuovi test, due regressioni e confronto OOXML indipendente 3/3 confermato. Linux x86_64, Rust/Cargo 1.100.1, rete isolata, stesso commit Craft, stesso lock, nessuna nuova dipendenza. Lo script è stato aggiornato e verificato sintatticamente; compilazione ed esecuzione sono state svolte con il comando equivalente sul workspace di prova già preparato.

Il selettore strutturale copre solo un paragrafo e la sua singola nota: non supporta l'intera struttura di Word, la persistenza degli ancoraggi, né la migrazione automatica dopo un aggiornamento. Il controllo dell'impronta è di identità dei byte, non di autenticità. Nessuna modifica dell'originale, integrazione definitiva, riscrittura o accesso a documenti reali.
