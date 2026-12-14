# C3 · Variante D: quattro proiezioni, una pendenza

**Esito circoscritto.** Il banco offline ha rigenerato quattro proiezioni
dallo stesso file di pendenza `pendenza-1` della pratica inventata
`fittizia/r1`, per la stessa nota Word (0..15 byte UTF-8), dallo stesso
risolutore ArtCraft già collaudato. Cursore, identità dell'originale
identificato da SHA-256, passo «quindici giorni» e prescrizione metodologica
distinta si conservano senza una seconda coda. La proiezione non comprende
l'esecutore né altre pendenze/fonti. Alterare una copia nel consumatore
non incide sulla ricostruzione in un altro processo. La sostituzione
dell'originale e la mutazione di pratica/revisione/citazione nell'ingresso
non producono alcuna vista. Quattro gruppi superati.

| Controllo | Funzione isolata | Byte UTF-8¹ | Condizione per conservarlo |
|---|---|---:|---|
| Proiezione fissa | Una lettura su richiesta e nessun protocollo aggiuntivo | 439 | Controllo minimo finché basta una scheda con lo stesso passo |
| [AG-UI 1.0](https://docs.ag-ui.com/spec/1.0/events/state) | Involucro `STATE_SNAPSHOT` per ricostruire la vista | 476 | Solo se eventi o delta fanno risparmiare lavoro rispetto alla rilettura; delta, ordine e riconnessione non collaudati |
| [MCP Apps](https://apps.extensions.modelcontextprotocol.io/api/documents/overview.html) | Involucro `ui/notifications/tool-result` per un host in grado di incorporare una vista | 541 | Solo se l'host apre la scheda senza passaggi manuali; discovery, risorsa `ui://`, handshake e iframe non provati |
| [A2UI 1.0](https://a2ui.org/concepts/messages/) | Creazione superficie e aggiornamento dati senza ritorno dell'intero modello (`sendDataModel:false`) | 678 | Solo se un layout realmente variabile rende leggibile qualcosa che il fisso non rende; catalogo e renderer non qualificati |

¹ Solo serializzazione JSON compatta del controllo o dei messaggi preparati
nel banco, una volta, senza newline; non traffico effettivo, latenza o
confronto prestazionale. In particolare l'array che raggruppa i due messaggi
A2UI è un contenitore del banco, non una scelta di framing.

## Riproduzione

```sh
bash discovery/evidence/2026-12-13/rune-a-panel/bridge/d-views/reproduce.sh
```

Python 3.12.16; rete isolata, solo libreria standard. Input e risolutore
immutati dalla prova Rune T16 `50dd8253af7fc146cd09da9a3be3aec5f673b1fa`.
Il set di scelta dei quattro passi rimane nel banco precedente; qui tutte
le proiezioni riguardano **una sola nota**. Nessun dato reale, account,
scrittura nel documento o operazione su servizi di terzi.

## Limite e seguito

Sono confrontati payload funzionali, non validate tutte le implementazioni
di protocollo e non provata la composizione D con Rune e Hermes reali.
Non ci sono layout, reader live, diff, navigazione interattiva, sincronizzazione
durabile, misure §7 su due postazioni, prove di accessibilità o un confronto
sullo stesso atto R02/R05. Non basta per scegliere un prodotto o costruire
B. Il prossimo controllo utile è fare consumare il medesimo riferimento a
un host verificato, con la vista fissa come controllo, anziché aggiungere
altri involucri. Il Cantiere cura il confronto indipendente con Hermes.
