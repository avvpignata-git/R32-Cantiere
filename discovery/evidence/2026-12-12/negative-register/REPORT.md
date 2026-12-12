# R33/T16 — Quando un registro non conferma una ricevuta

Nel prospetto fittizio v1 c’è una ricevuta che indica l’11 marzo. In v2 arriva un registro del destinatario: per quel giorno non risulta alcuna consegna. A differenza del caso già collaudato con due ricevute e due date, qui il disaccordo è sulla stessa data e una fonte è un riscontro negativo. Entrambe le citazioni rimangono nel prospetto e il punto resta aperto. Il registro negativo da solo non attesta né la consegna né il suo contrario. Un’annotazione negativa di un altro giorno rimane visibile ma non contesta la data riportata dalla ricevuta di questo esempio.

Il verificatore riceve la versione corrente e confronta ogni citazione con il testo atteso. Aggiungere una fonte dopo il primo prospetto rende non verificabile la risposta vecchia; aggiornare soltanto l’etichetta di revisione non autorizza a omettere il registro. Sostituirlo con una frase identica da un altro progetto, riscrivere il registro a parità di revisione, promuoverlo a ricevuta o togliere il conflitto non passa. La prova non cambia i tre casi Studio già preparati.

## Riproduzione

Dalla directory `discovery/v2/qualification/docx-source`, con percorso assoluto di Node al posto di `NODE`:
```sh
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C.UTF-8 NODE --test --test-reporter=tap \
  negative_register.test.mjs evidence_handoff_lab.test.mjs \
  source_validator_lab.test.mjs studio_fixture.test.mjs
```

Otto casi nuovi e venti regressioni superati in Node 24.24.0, da sorgenti Git pulite, senza rete. Il primo tentativo aggiungeva erroneamente la suite DOCX senza i suoi tre file di ingresso: errore di chiamata del banco, non risultato DOCX; quella suite non è conteggiata o dichiarata ripetuta qui.

Il significato della fonte, la data e la versione autorevole sono dati del banco. Non si verifica il ragionamento probatorio, la completezza dell’archivio oltre il prospetto, la qualificazione giuridica o la correttezza di un modello reale. Nessun atto, account, fonte reale, invio o costo. L’eventuale supporto del nuovo caso nel formato esportato verso Studio è separato e non ancora collaudato.
