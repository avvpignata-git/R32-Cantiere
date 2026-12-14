# C2 · Continuità di SYN-01: compattare senza perdere la fonte

**Esito minimo:** il ripristino dai checkpoint riproduce byte per byte
lo stato ricostruito dal registro integrale. Limitarsi agli ultimi 32
eventi invece perde la prescrizione vigente, il testo delle conclusioni
e, dopo che è entrato nel lavoro, il documento contrario.

Il registro sintetico parte dalla correzione R02. All’evento 111
subentra la revisione R05, all’evento 137 si registra il testo contrario
del banco C4, CONTRO-F2. Negli altri 497 passaggi cambia una delle
12 note di bozza della stessa lavorazione. Non sono 500 incarichi
né 500 interazioni con un modello. Le conclusioni non sono ricalcolate:
restano intatte come prescritto; nessuna proposta o approvazione
è registrata.

| Dopo gli eventi | Registro integrale | Checkpoint | Fonte contraria |
|---:|---:|---:|---|
| 100 | 8.415 byte | 707 byte | Non ancora entrata |
| 200 | 17.004 byte | 859 byte | CONTRO-F2, riga 2 |
| 500 | 42.254 byte | 859 byte | CONTRO-F2, riga 2 |

Il controllo parte dallo stesso checkpoint e applica il suffisso di
eventi in un processo nuovo, ottenendo lo stesso stato del replay
integrale. Verifica la prescrizione letterale corrente, la fonte
intera per impronta e la riga citata, le conclusioni e le note di bozza.
Versione errata, checkpoint modificato e sorgente cambiata anche
a riga identica non producono uno stato. L'impronta attesa viene dal
replay di riferimento, non dal processo che chiede la ripresa.
Il registro originale e l'allegato restano separati; il checkpoint
non li sostituisce e la misura non comprende il suffisso né l'archivio.

[Risultati](results.tsv), Python 3.12.16 senza rete.
`sh reproduce.sh /checkout/R32-Cantiere /path/python3`. Soltanto input
pubblici sintetici alle revisioni già assegnate, nessun accesso al
giudice. Il confronto con la coda è un controllo negativo elementare
e non simula l'harness di un fornitore. Byte non sono token, prezzi o
latenze. Non misurati: riassunto generato, qualità giuridica, cambio
di modello, utilità degli assistenti e costo della strategia. La
qualificazione comparativa live rimane al Cantiere con prova e quote
autorizzate, senza far vedere al rispondente chiavi o altri bracci.
