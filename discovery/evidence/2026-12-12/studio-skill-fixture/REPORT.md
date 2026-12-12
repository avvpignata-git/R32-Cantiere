# R33/T16 — Pacchetto sintetico per un'eventuale prova Workspace Studio

Tre casi pronti con un'unica scheda istruzioni (testo copiabile) e input JSON separati dai risultati di controllo. Assenza di riscontro, aggiunta di una ricevuta e due ricevute discordanti. In un eventuale uso copiare soltanto ISTRUZIONI-CANDIDATE.txt e un input a scelta. Non dare al candidato i file CONTROL o il codice della rubrica. Nessun originale PCR incluso.

La guida [Workspace Studio Skills](https://support.google.com/workspace-studio/answer/17307546?hl=en) descrive istruzioni personalizzate; il pacchetto non presume supporto per import di file skill, export, rollout nel tenant, quota o modello selezionabile. Non sono state create skill o automazioni, né effettuati caricamenti o invii a Google Workspace Studio. Il deposito di queste evidenze è distinto.

Sei gruppi di prova nuovi e sette regressioni offline riusano il banco analista/verificatore. Passano i tre risultati di controllo generati dal banco; non passano altro scenario, citazione alterata, fonte omessa o estranea, falso riscontro, schema non conforme. È un collaudo del pacchetto e del comparatore, non del servizio o dell'intelligenza giuridica. Il comparatore valuta una risposta rispetto a un caso scelto, con fonti di test note; non autentica un servizio né una citazione esterna. Non misura qualità di modelli, quote, tempo o costo.

Ripetere da fonti pulite in rete isolata: `NODE --test discovery/v2/qualification/docx-source/studio_fixture.test.mjs`. Valutare un output acquisito separatamente con `NODE discovery/v2/qualification/docx-source/studio_fixture_cli.mjs score S1 risposta.json`. Le risposte di controllo non raccontano realmente cosa produrrebbe Google.
