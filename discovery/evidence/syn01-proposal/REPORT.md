# C3 · La proposta e la prova contraria nella stessa revisione

Nel banco della stessa pratica SYN-01 il lettore mostra una sola
differenza nelle conclusioni della bozza: da «La nota è del 12.» a
«La nota è del 13.». È una **proposta non applicata**, non prova
della data. Se entra l'allegazione contraria, la proposta resta
leggibile ma sospesa e la vista mostra la riga esatta del registro
originale che la contraddice:

> La nota reca la data del 12, non quella del 13.

Il banco non decide quale fonte abbia ragione. Prima che il
ricevente renda leggibile l'allegato, anche il solo avviso già
registrato sospende l'esame della proposta. Dopo la ripresa da
arresto, l'allegazione e la proposta restano distinte e il
ricevente contiene un solo avviso.

[preview.py](preview.py) riusa la proposta R05, l'avviso C4 e la
lettura verificata C3/C4. Non scrive né applica nulla. R05 nel
banco crea soltanto una riga di proposta separata. Il lettore
confronta ambito, stato originario e differenza ammessa con i casi
sintetici fissati, comprese impronte di metodo, conclusioni e
allegato. Una revisione scaduta, conclusioni mutate o un allegato
alterato con la stessa riga non generano una vista.

**Riproduzione:** `sh reproduce.sh /checkout/R32-Cantiere /path/python3`.
Quattro [gruppi](results.txt) eseguiti con Python 3.12.16/SQLite
3.53.1 in namespace di rete isolata, processi distinti e solo
input sintetico pubblico. Originali e conclusioni immutati,
nessuna PEC vera, invio, task esterno o file del giudice.

Questa è una differenza testuale generata e verificata nel banco.
Non è una revisione Word nativa o una UI reale, non è un confronto
con Hermes/Rune su due postazioni, né un valutatore generale di
prove contrarie. Le letture sono sequenziali e il contrasto è
quello predisposto nel caso. I componenti esistenti bastano per
questo esemplare: non giustifica aggiungere un motore di workflow.
