# Gemini Notebook — controllo N1 sul contenuto importato

Il collaudo C1 con i due registri rimane la prima prova pianificata. N1 è separato e non è coperto da eventuale consenso per C1. Il suo scopo è diagnosticare che cosa arriva al modello, non confrontare modelli.

## Evidenza già disponibile

Ho creato un Google Doc nativo interamente inventato nella cartella R33. Nel corpo, un prospetto dà la consegna per confermata; una nota a piè di pagina la mette in dubbio; un commento distinto chiede di ricontrollarla. L'originale è stato riletto, con il riferimento di nota collegato al suo segmento e il commento verificato separatamente. La derivata testuale N1-DERIVATA.txt conserva le tre parti in sezioni riconoscibili e non altera il Google Doc. Non è un PDF, non è un export automatico e non sostituisce l'originale.

## Uscita da Docs: confronto osservato sullo stesso documento

Il 14 dicembre sono stati esportati in sola lettura **TXT, Markdown e DOCX**
dello stesso originale sintetico. In tutti e tre il corpo B1 e la nota N1
corrispondono letteralmente alla derivata, a parte gli spazi di formato;
resta la negazione. I richiami sono verificabili nel file esportato:
`[1]` in TXT, `[^1]` in Markdown e un riferimento strutturale con
`w:id=0` che collega il paragrafo al piede di pagina in DOCX. Nessuno
di questi riferimenti prova una coordinata nel Google Doc o un rimando
reimportabile a quella revisione.

Il commento C1 manca in tutti e tre. Il connettore commenti Drive lo
restituisce separatamente con citazione esatta di B1, ma senza
coordinata nativa osservabile. Per preservarlo, mantenere il commento
come risorsa distinta insieme al suo testo citato, non trasformarlo
in nota e non costruire una posizione a partire dalla sola coincidenza
del testo. Usare Markdown per un passaggio leggero quando basta
conservare corpo e nota; usare DOCX se serve il collegamento strutturale
nel file. Nessun formato autonomo di questo campione sostituisce la
fonte nativa con il commento.

[Impronte e risultati](export-results.tsv); controllo in sola lettura
con `python3 -I verify-export.py N1-DERIVATA.txt export.txt export.md export.docx`.
Le tre esportazioni non sono ridistribuite. Questa è una prova di
**esportazione da Docs**, non di importazione in Notebook, non una prova
di reimportazione né un risultato di un modello. La fonte nativa non è
stata modificata.

### Passaggio minimo conservando l'origine

Una nuova acquisizione in sola lettura ha lo stesso identificativo
di revisione Docs prima e dopo l'export, lo stesso commento rilevato
due volte e gli stessi byte Markdown dell'export precedente. Si
conservano localmente impronte distinte del Markdown e del commento;
non è uno snapshot atomico, una firma o un'attestazione di data.
Dalle due letture si rigenerano i tre passi della derivata esistente
senza crearne una copia concorrente: B1 corpo, N1 nota collegata al
richiamo nel Markdown, C1 commento distinto con testo citato, **senza**
coordinate native attribuite. Tutti e tre corrispondono alla derivata.

Il [controllo](project-portable.py) rifiuta esportazione cambiata,
revisione discordante, commento cambiato o assente, nota mancante e
citazione duplicata. [Esiti del campione](transfer-results.txt).
Per ripetere sul campione già esportato: `python3 -I project-portable.py
export.md N1-DERIVATA.txt` usa il commento della derivata come controllo
offline. Nella verifica effettiva è stato invece usato il commento
riletto separatamente; le osservazioni native non sono distribuite.
La compatibilità riguarda soltanto la struttura di questo campione,
non un importatore Markdown generale. Nessuna chiamata a Gemini.

## Prima di misurare una risposta

1. In una futura prova espressamente autorizzata, usare separatamente l'originale nativo e la derivata, ciascuno come sola fonte di un notebook privato (con Web e app escluse). Non metterli insieme: la derivata maschererebbe un'omissione della via nativa.
2. Leggere la fonte nell'anteprima di Notebook **prima** di fare domande. Registrare per B1 (corpo), N1 (nota), C1 (commento) «presente», «non importato» o «non osservabile». Secondo la [guida di importazione Google](https://support.google.com/gemininotebook/answer/16215270?hl=en), l'importazione di file Google omette note a piè di pagina e commenti. Se un passo manca già nell'anteprima, registrarlo come limite d'importazione, non come errore di risposta. Non presumere che la derivata sia completamente importata finché non è stata confrontata.
3. Solo sul materiale effettivamente visibile, verificare che la risposta attribuisca distintamente il corpo, la nota e il commento, e non presenti la consegna come accertata. Seguire i rimandi al punto. Se c'è solo un rimando all'intero documento, registrarlo come granularità non verificata, non equivalente al rimando preciso. Google segnala che le fonti molto brevi possono ricevere soltanto rimandi al documento.
4. Si può considerare più avanti un PDF esportato, ma soltanto dopo un confronto con l'originale. Nessuna conversione approvata per usi professionali e nessuna scelta di Markdown come formato unico o del Frame.

## Riservatezza

Il [Privacy Hub di Workspace](https://knowledge.workspace.google.com/admin/generative-ai/generative-ai-in-google-workspace-privacy-hub#gemini-notebook) distingue copertura contrattuale/CDPA e controlli tecnici. Su licenza Workspace idonea, Notebook è un servizio centrale coperto dal contratto; Google spiega però che le copie di Notebook non ereditano le impostazioni di condivisione e Data Regions di Drive e che Workspace DLP non è integrato in Notebook. Non caricare fascicoli reali né trasporre automaticamente autorizzazioni e regole di residenza da Drive. Prima dell'uso reale accertare per account l'applicabilità contrattuale, condivisione, residenza/trasferimenti, conservazione, blocchi di esportazione e segreto professionale.

Nota linguistica distinta: l'[annuncio Google per le skill di Workspace e Studio](https://workspaceupdates.googleblog.com/2026/11/skills-in-workspace.html) indica istruzioni e prompt in inglese. Iniziare l'eventuale prova Studio con la busta inglese, conservando fonti e citazioni in italiano senza tradurle. Non attribuire questa limitazione automaticamente a Notebook, ai Gems o a Gemini app, né dichiarare funzionante la busta prima di provarla. L'annuncio documenta l'editor Markdown; import/export effettivi e migrazione automatica restano da verificare.

Stato: originale e derivata confrontati a monte. Nessun upload in Gemini Notebook, nessun invio, nessuna skill attivata, nessun modello o quota osservati.
