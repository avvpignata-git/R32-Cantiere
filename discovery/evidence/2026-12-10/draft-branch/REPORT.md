# R33 · Bozze alternative e decisioni approvate

Otto gruppi di test su Linux in namespace di rete isolato, Python standard library e solo dati sintetici. Il prototipo conserva una radice di lavoro comune, seleziona la genealogia della bozza attiva ed esclude il ramo alternativo. Cambiare ramo restituisce un nuovo stato che mantiene la procedura e le decisioni approvate, lasciando intatte le bozze. Il selettore non può approvare o promuovere una bozza.

Il cambio richiede la versione locale corrente della selezione, anche se si torna al ramo iniziale. Ripetere la scelta corrente non incrementa la versione. Un ramo con padre mancante, appartenente ad altro progetto, ciclico, troppo lungo, o relativo a un altro incarico nello stesso progetto non è selezionabile. Il controllo versione è in memoria: non è una transazione concorrente, né autorizza l'operazione. Non ci sono scritture, fornitori, modelli o dati reali. Il prototipo non definisce l'archivio definitivo.

Riferimento selettivo: la [documentazione di Pi al commit 449c5eb](https://github.com/earendil-works/pi/blob/449c5eb95292a6da6efaf6faf101a21b05802e5f/packages/coding-agent/docs/sessions.md) descrive come il ramo attivo fornisca la storia alla richiesta successiva e come esplorare alternative; al pin la [licenza](https://github.com/earendil-works/pi/blob/449c5eb95292a6da6efaf6faf101a21b05802e5f/LICENSE) è MIT. Confronto solo documentale, nessun codice Pi acquisito o eseguito. R33 separa esplicitamente selezione e approvazione.

Ripetizione nella directory di qualificazione:
```sh
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C /usr/bin/python3 -B -m unittest -v test_work_branch
```

Passo successivo già iniziato: collegare la selezione della bozza alla risoluzione delle fonti. Nel primo test un riferimento sintetico ammesso nel progetto ma associato alla sola bozza B non apre mentre A è attiva; si apre dopo il passaggio a B, sempre col controllo di versione della fonte. Frame e prove live T17 fuori perimetro.
