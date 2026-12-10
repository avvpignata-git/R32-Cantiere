# R33 T16 — Citazioni e revisioni in un paragrafo Word sintetico

Nel prototipo, una citazione divisa tra più segmenti dello stesso paragrafo viene ricomposta senza aggiungere spazi. Se il paragrafo ha un inserimento e una cancellazione semplici, si deve scegliere esplicitamente il testo prima delle modifiche o quello che ne risulterebbe. Nel campione la prima versione dice «compare», mentre la seconda dice «manca»: solo la seconda coincide con la fonte. Nessuna modifica viene accettata o applicata al documento.

**Perimetro:** un singolo frammento di paragrafo già individuato, UTF-8, fino a 8 KiB. Supportati i segmenti di testo semplice e inserimenti/cancellazioni semplici al livello del paragrafo. Nei punti significativi conserva gli spazi marcati esplicitamente; se uno spazio al bordo del segmento è ambiguo si ferma. Sono fuori perimetro campi, note, caselle di testo, spostamenti, revisioni annidate o del segno di paragrafo, formattazione e strutture miste non riconosciute. Una struttura non supportata viene rifiutata anche se appartiene alla variante che non appare nel risultato.

**Riferimenti primari:** i ruoli dei segmenti di testo inseriti e cancellati sono confrontabili con la documentazione Microsoft Open XML su [InsertedRun](https://learn.microsoft.com/en-us/dotnet/api/documentformat.openxml.wordprocessing.insertedrun) e [DeletedText](https://learn.microsoft.com/en-us/dotnet/api/documentformat.openxml.wordprocessing.deletedtext). La [documentazione Microsoft sull'accettazione delle revisioni](https://learn.microsoft.com/en-us/office/open-xml/word/how-to-accept-all-revisions-in-a-word-processing-document) distingue la cancellazione del segno di paragrafo, che qui non viene simulata. Nessun codice donatore o strumento Microsoft è stato eseguito. Questo controllo non ripete la prova WordCraft sulla conservazione delle revisioni nelle caselle di testo: riguarda soltanto la fedeltà della citazione nelle due viste testuali.

**Prova:** sei gruppi nuovi e 21 regressioni su citazioni, ancore e ramo. Python 3.12.16, Linux x86_64 in namespace di rete separato. Tutti i documenti e le fonti sono sintetici. Non provati Word reale, salvataggio, rendering o lettura di un DOCX completo. Il controllo non interpreta il valore probatorio.

Primo passo del lotto seguente: letto in memoria il solo membro word/document.xml di un archivio sintetico; l'intestazione non viene aperta. Questo test separato non prova ancora struttura del pacchetto, relazioni o selezione di un paragrafo.

## Riproduzione

Dalla cartella di qualificazione:

    unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C /usr/bin/python3 -B -m unittest -v test_docx_quote_probe test_citation_wording test_source_anchor test_branch_sources
    env -i PATH=/usr/bin:/bin LC_ALL=C /usr/bin/python3 -B docx_quote_example.py
