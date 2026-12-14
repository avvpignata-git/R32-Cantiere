# C3 · Raccordo Rune A → ArtCraft, banco isolato

## Risultato

Il pannello sperimentale, eseguito nel simulatore dello stesso contratto Rune 1.19
del pannello iniziale, mostra il passo restituito da `../resolve.py` (immutato),
non il verbatim scritto nella pendenza. Nel banco, un clic fa tre letture
di percorso fisso in ordine: perimetro, pendenza, riscontro. Il risolutore
Python offline controlla l'hash degli originali rigenerati e delle proiezioni
ArtCraft conservate, quindi il banco esporta il riscontro. Il pannello non
lancia processi: qui legge il riscontro già materializzato.

| ID opaco | Posizione | Intervallo (fine esclusa) |
|---|---|---|
| word-corpo | corpo dopo revisione | 17..32 byte UTF-8 |
| word-nota | nota collegata al corpo | 0..15 byte UTF-8 |
| pdf-1 | pagina 1 | 18..33 glifi |
| pdf-2 | pagina 2 | 18..33 glifi |

Nei quattro casi il passo è solo «quindici giorni». La prescrizione
«Non modificare la sezione approvata.» è mostrata separatamente, per
l'Introduzione, nella revisione metodologica m1; non è citazione né
prova di una negazione nell'originale. Le prove sono quattro alternative
di destinazione della medesima pendenza, non quattro pendenze contemporanee.

## Riproduzione

Dalla radice del repository:

```sh
bash discovery/evidence/2026-12-13/rune-a-panel/bridge/reproduce.sh
```

Python 3.12.16 e Node 24.24.0, due processi di prova a rete isolata, nessun
pacchetto aggiunto e nessuna scrittura del pannello. Fonti e proiezioni
dall'albero T16 `d2bdaea8af6fcd1746c0c0bd47c36ec0dc90c666`, come
documentato da `../reproduce_resolver.sh`. Le proiezioni sono risultati
già qualificati, non una nuova esecuzione dei parser Rust.

Cinque gruppi Node passati: quattro percorsi e verbatim esatto; rifiuto
di pratica/revisione fuori perimetro prima della lettura del riscontro;
otto alterazioni (incluso uno scambio di fonte con lo stesso testo);
visualizzazione della stessa pendenza e cursore dopo ricostruzione del pannello con
etichetta esecutore diversa; invalidazione della lettura in corso al cambio
di sessione. Rieseguiti anche i 4 gruppi del risolutore e i 5 del pannello
iniziale. Le durate del banco non stimano latenza d'uso.

## Confini e passo successivo

Il produttore locale e la configurazione perimetro sono fidati nel banco;
non è un protocollo di autenticazione di riscontri o una prova di integrità
contro la modifica coordinata dell'intero workspace. Gli ancoraggi attesi
del pannello sono specifici del corpus di prova. Il confronto non
qualifica Rune reale, apertura/navigazione nel visualizzatore, diff
ArtCraft, sincronizzazione fra postazioni, deduplicazione di effetti,
prestazioni, accessibilità o macOS. Nessun dato, account o modello
professionale. `fittizia/r1` non è `SYN-01/r2` (R05): non si presume
né si simula l'equivalenza fra i due corpus.

Acquisibile come banco di controllo: distinzione fra pendenza, ricevuta
tipizzata e prescrizione. Da adattare: consegna dinamica del riscontro,
connessione al visualizzatore e test host. Da escludere: riuso dei testi
precompilati della prima pendenza come prova documentale o assunzione
di un archivio/sistema di autorizzazione aggiuntivo. Per D, tentare lo
stesso incarico verbatim e lo stesso cursore su una seconda superficie,
mantenendo una sola pendenza; misurare rigenerabilità, passaggi manuali,
fallimenti e dipendenze separatamente. Solo il Cantiere valuta la prova.
