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

## Implicazione e passo successivo

La ripresa nativa non è stata eseguita: servono un canale autorizzato,
un evento locale di prova e un'osservazione della chiave effettiva al
ricevente o una riconciliazione verificabile. L'errore nel controllo
senza chiave localizza l'ambiguità al confine della consegna. Da solo
non giustifica un ulteriore servizio di orchestrazione: riprovare il
motore non corregge un effetto già eseguito. Se il canale qualificato
non può osservare o indirizzare la consegna con lo stesso identificativo,
misurare quella lacuna prima di proporre il confronto con un servizio
ulteriore. Nessuna decisione architetturale o accettazione indipendente.
