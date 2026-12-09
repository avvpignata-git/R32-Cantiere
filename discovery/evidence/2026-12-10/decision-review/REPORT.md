# R33 | Il modello riprende la pratica, non riscrive le decisioni
10 dicembre 2026 · Prototipo sperimentale · dati interamente sintetici

## Esito
Ho collegato la prova di cambio adapter al controllo d'identità delle decisioni. Il primo adapter simulato consegna il contesto R33; il secondo ne conferma soltanto gli identificativi. Se la conferma è corretta, il prototipo la riconosce ma non scrive nulla. Se è ambigua, incompleta, riferita a un altro progetto o a una vecchia versione della procedura, la ripresa viene rifiutata. Una risposta che tenta di cambiare il testo di una decisione o di dichiararsi autorizzata non viene accettata come conferma.

Sette gruppi Linux offline passati tramite sottoprocessi da riga di comando, inclusi ID ripetuti, sostituiti e mancanti, modifica della procedura, finta autorizzazione, output malformato o eccessivo e ricevuta locale incoerente. In ogni prova gli artefatti locali prima e dopo sono identici byte per byte. Il percorso legge solo le due fixture e non ha alcuna operazione di scrittura sul progetto.

## Limiti
È un test per il nostro harness, non un'autorizzazione di produzione. La ricevuta del progetto proviene dal lato R33 fidato nel test; un'impronta lega i byte ma non autentica la provenienza. Il modello non ottiene il potere di approvare o modificare decisioni. Nessun provider effettivo è stato invocato, nessun accesso a dati reali, nessuna modifica al Frame. T17/PR #6 segue i client ufficiali e l'uso degli abbonamenti, non duplicato qui.

Dalla cartella `discovery/v2/qualification/harness-matching`, eseguire `python3 -B -m unittest -v test_decision_review`. Il test richiama la CLI sperimentale di `harness-handoff` nel checkout, o i file accanto a sé nel pacchetto allegato.

## Prossimo lavoro già avviato
Primo esperimento per limitare il contesto dato al modello senza lasciargli scegliere che cosa dimenticare. Il prototipo conserva la parte obbligatoria e omette solo il materiale facoltativo quando il limite non basta; se non entra nemmeno la parte obbligatoria si ferma. Primo test Linux passato. Quello attuale è un limite di byte, non una stima dei token o del costo di un provider. Prossimo passaggio: selezione approvata per progetto, omissioni verificabili e nessun cambio delle decisioni quando si riduce il budget.
