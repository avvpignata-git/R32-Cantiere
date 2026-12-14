# C3/C4 · Riaprire la fonte contraria dalla pendenza di SYN-01

**Risultato:** nel banco locale arriva una sola pendenza per la PEC
inventata mentre si corregge l'atto. Il processo riparte e proietta
la stessa pendenza con lo stesso cursore, la stessa prescrizione
(revisione 2, impronta) e il passaggio esatto:

> La nota reca la data del 12, non quella del 13.

Il passaggio viene letto alla riga 2 dell'allegato originale immutato
`CONTRO-F2`, dopo il confronto integrale SHA-256. È un'allegazione
contraria, non un accertamento e non una proposta di modifica.
L'atto e le conclusioni sono rimasti intatti.

## Cosa passa tra i componenti

I processi R05 e C4 originali, senza modifiche, lasciano lo stato
dell'incarico e l'avviso nelle rispettive basi dati SQLite sintetiche.
[project.py](project.py) le apre in sola lettura, confronta l'identità
e il corpo di avviso fra outbox e ricevente e riusa il controllo
originale dell'allegato. Il proiettore D originale rende lo stesso
oggetto in quattro formati (fisso, AG-UI, MCP Apps, A2UI): nessun
formato custodisce una seconda versione dello stato. Il proiettore
non scrive proposte né produce effetti esterni.

| Verifica | Esito |
|---|---|
| Interruzione dopo ingresso ma prima del ricevente | Nessuna pendenza esposta nella vista; nessun ricevente creato dalla lettura. |
| Arresto dopo commit del ricevente ma prima di conferma; reinserimento e nuovo avvio | Stessa pendenza dopo il riavvio (un record visibile e nessun nuovo effetto) e stesso riferimento nelle quattro forme. |
| Cambia il file ma non cambia il passo cercato, oppure cambia pratica/revisione | Nessuna vista; il testo uguale non sostituisce identità, versione e impronta. |
| Ricevente senza deduplicazione ripete l'avviso | Due righe rendono la proiezione non ammissibile; non compaiono due schede. |

**Riproduzione:** `sh reproduce.sh /checkout/R32-Cantiere /path/python3`.
Python 3.12.16 e SQLite 3.53.1 in namespace di rete isolata, quattro
[test](results.txt) su processi distinti. Usati solo `casi.json`
pubblico sintetico e sorgenti di banco fissati; nessun file del
giudice. Le due letture sono sequenziali su copie di laboratorio:
non si qualifica la lettura simultanea durante scritture concorrenti
o su macchine diverse.

Non è un collaudo di Rune/Hermes reali, di consegna PEC, del connettore
Google o di una ripresa interattiva su altra postazione. Non mostra
il diff o la proposta approvabile. I quattro passi di pari testo
del precedente banco Word/PDF sono un'altra pratica sintetica;
qui la fonte è il registro testuale esatto di SYN-01/r2. Nessun Frame.
