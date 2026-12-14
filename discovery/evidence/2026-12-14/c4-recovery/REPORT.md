# C4 · Ripresa dopo interruzione, prima prova locale

**Esito:** una registrazione locale non basta a rendere unica una
segnalazione dopo l'arresto. Nel banco, fermando il processo dopo che
il ricevente ha scritto ma prima che il mittente abbia confermato,
il nuovo processo riprova la consegna. A parità di evento, il ricevente
con chiave stabile mantiene un solo avviso; quello senza chiave ne
presenta due. È un confronto causale fra due controlli locali, non
un'affermazione su PEC, Workspace Studio, Restate o Temporal.

| Condizione esercitata | Stato osservato |
|---|---|
| Interruzione prima del commit di ingresso | Nessun avviso; la riproposizione dalla sorgente lo recupera. Senza riproposizione il banco non dimostra recupero. |
| Interruzione dopo il commit prima di proiettare | Una pendenza durevole e nessun ricevente ancora aperto. Il duplicato d'ingresso non crea una riga; la ripresa rende visibile il passo esatto una volta. |
| Ricevente con chiave stabile, arresto prima di confermare | Un altro tentativo di consegna, un solo avviso visibile. |
| Stesso punto di arresto, ricevente senza chiave | Un altro tentativo, due avvisi visibili identici. |
| Pratica estranea, revisione scaduta, stesso ID con busta diversa | Nessun avviso per le prime due; conflitto respinto senza sovrascrivere l'evento originale. |

## Stesso lavoro, perimetro stretto

Lo stato iniziale si ricostruisce con il codice R05 già depositato,
sull'ingresso pubblico autorizzato `casi.json`: `SYN-01/r2`, dopo il
subentro e **prima** di iscrivere una proposta R05. Vi si aggiunge una
segnalazione inventata con l'allegazione contraria «La nota reca la data
del 12, non quella del 13.». In questo banco si verificano la riga 2 e
il digest del simulacro allegato; il dato è un'allegazione, non un fatto
accertato. Il lavoro e le conclusioni restano identici e non si
aggiungono proposte. Non si assimila la pratica del banco Rune,
non si accede agli esiti riservati, nessuna PEC o casella, endpoint,
browser o modello contattati. Banco con due database locali distinti
e senza interfaccia avviata; chiave del ricevente e regole di perimetro
valgono solo nel banco.

## Riproduzione

```sh
bash discovery/evidence/2026-12-14/c4-recovery/reproduce.sh /path/to/R32-Cantiere
```

Per l'ingresso è necessario che il clone contenga il commit
`2c908e34bc18e0cedf138557bb4b02bf570e981b`, blob
`835457d8055cc62498c568a1db9954052c2d5367` di
`discovery/evidence/r33-assistenza/input/casi.json`. Il runner legge
solo quel percorso e verifica il blob del codice R05. Cinque gruppi
Python 3.12.16/SQLite 3.53.1, rete isolata, processi distinti e veri
SIGKILL in punti controllati. Non è un test di caduta elettrica, code
distribuite, latenza o concorrenza su più postazioni.

## Confronto con Workspace Studio: documentazione, non esecuzione

| Confine | Documentato | Non verificato |
|---|---|---|
| Ingresso manuale | [Start manually](https://support.google.com/workspace-studio/table/17176961?hl=en) accetta fino a dieci valori espliciti e la guida lo riserva a Gemini Beta. Può essere un ingresso sintetico, non un ascoltatore PEC. | Presenza del comando e condizioni d'uso nell'account dello Studio; nessuna adesione a beta o upgrade. |
| Ingresso da starter personalizzato | [Build a starter](https://developers.google.com/workspace/add-ons/studio/build-a-starter) documenta un `requestId` opzionale (fino a 36 caratteri ASCII) per l'idempotenza delle ripetizioni della chiamata di ingresso. Uno stesso tentativo logico deve mantenere la stessa chiave. | Durata della deduplicazione, disponibilità dell'add-on nel tenant e comportamento effettivo in una ripartenza. Non è la chiave dell'avviso a valle. |
| Esecuzione step | [Handle errors](https://developers.google.com/workspace/add-ons/studio/handle-errors) descrive fino a cinque nuovi tentativi in caso di errore classificato come ripetibile per uno step custom. I [metadati documentati](https://developers.google.com/workspace/add-ons/reference/event-object#executionmetadata) indicano versione, fuso e numero dello step, non una chiave documentata per l'effetto sul destinatario. | Persistenza nativa al confine commit/ack dello step, ID osservabile dal ricevente, riconciliazione se l'effetto è incerto. L'Activity è una vista di diagnosi, non una garanzia di avviso unico. |
| Output | In [Test run](https://support.google.com/workspace-studio/answer/16663517?hl=en) le azioni sono effettive e un trigger e-mail può preselezionare un messaggio esistente. | Non usare trigger di casella né azioni di invio, bozze, eventi o aggiornamento file per questa prova. Nessun ambiente isolato e autorizzato confermato. |

**Criterio per una successiva prova nativa, non autorizzazione.** Prima,
osservare su sessione autorizzata il piano effettivo, la disponibilità
del comando, il confine dati e passi e l'assenza di addebiti; ottenere
un consenso circoscritto alla singola prova. Usare soltanto l'ingresso
manuale sintetico e un'uscita senza mutazioni esterne. Verificare che
l'ID evento sia visibile per osservare la ripresa. Quel primo esercizio
misurerebbe la fedeltà della traccia, non l'autonomia a scrivania chiusa.
Il confronto pieno di interruzione e mancato ack richiede una superficie
qualificata in cui osservare distintamente ingresso, tentativo ripetuto e
avviso effettivo; se non osservabili, registrare «non misurabile».

Nessuna esplorazione della casella, chiamata Google, configurazione,
attivazione di flow o add-on. La ripresa locale resta il solo risultato
misurato e mostra perché un semplice nuovo tentativo non è sufficiente.
Non si propone un ulteriore orchestratore per compensare l'assenza della
chiave al ricevente. Riesaminare Restate/Temporal solo se una
insufficienza riprodotta riguarda la funzione che sostituirebbero.
