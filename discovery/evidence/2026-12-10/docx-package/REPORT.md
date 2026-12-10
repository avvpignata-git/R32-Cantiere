# R33 T16 — Da un DOCX sintetico al controllo della citazione

La prova parte da un pacchetto in memoria, seleziona un paragrafo del corpo e controlla la citazione rispetto alla fonte ammessa nella bozza. Nel primo paragrafo il testo coincide. Nel secondo non coincide prima delle revisioni e coincide nella vista che le include. Il pacchetto di partenza resta byte per byte invariato.

Il profilo sperimentale accetta solo nomi fissi e univoci per tipi di contenuto, relazione principale e corpo del documento; una parte facoltativa per l'intestazione è ammessa ma non viene aperta. Non si apre il percorso contenuto nella relazione: si controlla che coincida con quello fisso ammesso. Si rifiutano relazioni esterne, parti inattese o duplicate, pacchetti troncati e limiti di dimensione superati. Non si estrae alcun file dal contenitore. Il limite complessivo del pacchetto è 64 KiB, quello del corpo compresso in ZIP è ugualmente contenuto nel pacchetto, quello dei byte XML estratti per il corpo è 16 KiB, con massimo 32 paragrafi diretti. La singola selezione usa il sottoinsieme precedente.

La [struttura WordprocessingML descritta da Microsoft](https://learn.microsoft.com/en-us/office/open-xml/word/structure-of-a-wordprocessingml-document) distingue corpo, intestazioni e altri contenuti. La presenza di questi elementi nel formato non implica che il profilo R33 li interpreti. Non è un lettore Word generale: per esempio, tabelle, campi, note, stili complessi e strutture non riconosciute esulano dalla prova. Il laboratorio non ha aperto Word, un documento reale, un archivio di studio, un account o un provider.

Sei gruppi di test nuovi e 13 regressioni, Python 3.12.16 e Linux x86_64 in namespace di rete separato. Primo passo successivo, separato dal totale del lotto: una scheda locale sintetica mostra nello stesso documento la citazione non identica e i pareri con le loro motivazioni, senza approvare la bozza.

## Riproduzione

    unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C /usr/bin/python3 -B -m unittest -v test_docx_package_probe test_docx_quote_probe test_citation_wording
    env -i PATH=/usr/bin:/bin LC_ALL=C /usr/bin/python3 -B docx_package_example.py
