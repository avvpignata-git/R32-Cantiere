# R33 T16 — Riscontro letterale di una citazione proposta

Il prototipo affianca il testo proposto e il passaggio approvato della fonte, indicando se sono identici. Una parafrasi può essere corretta, ma non per questo è una citazione letterale. Il controllo non interpreta la frase, non suggerisce un esito giuridico e non modifica il testo della bozza.

- Tre esiti distinti: testo identico all'intero intervallo verificato; testo non identico; fonte non verificabile. Nel terzo caso non vengono restituiti identificativo, testo proposto o estratto.
- Pratica, albero, bozza e numero della selezione sono controllati prima di cercare il riferimento. La fonte deve essere ammessa nel ramo e avere la revisione e l'impronta attese; se cambia anche fuori dal passaggio non viene mostrata come quella precedente.
- Non si correggono o normalizzano automaticamente punteggiatura, maiuscole, spazi, accenti composti/decomposti, virgolette, ellissi o fine riga. Il controllo riguarda l'intero intervallo ammesso, non sottostringhe o una citazione interrotta da omissis: occorre approvare un altro intervallo.
- Sette gruppi nuovi e 14 regressioni (ancore e fonti di bozza). Python 3.12.16, Linux x86_64, rete isolata, dati esclusivamente sintetici. L'esempio è testo semplice.

Nessun DOCX reale, Frame, archivio di studio, fonte online o modello è stato usato. Non è stato provato il rendering Word, non si valuta la pertinenza giuridica di una parafrasi e non si autenticano provenienza o autorità dell'estratto. L'esperimento successivo è a parte: il primo test unisce due segmenti di un paragrafo OOXML sintetico e controlla la citazione ricostruita. Non equivale alla lettura di un DOCX completo.

## Riproduzione

Dalla cartella di qualificazione:

    unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C /usr/bin/python3 -B -m unittest -v test_citation_wording test_source_anchor test_branch_sources
    env -i PATH=/usr/bin:/bin LC_ALL=C /usr/bin/python3 -B citation_wording_example.py
