# R33 · Dalla fonte Word al contesto dell’incarico

**Esito:** su un Word fittizio, il vero lettore Rust qualificato e il proiettore R33 portano nel messaggio il passo letterale con la sua provenienza. Il testo “quindici giorni” appare nel corpo dopo la revisione e nella nota: la stessa frase non costituisce la stessa fonte.

| Fonte scelta esplicitamente | Posizione | Intervallo UTF-8 | Testo |
|---|---|---:|---|
| Corpo dopo la revisione | body/0/after | 17..32 | quindici giorni |
| Nota collegata | body/0/linked-footnote/0 | 0..15 | quindici giorni |

Il pacchetto contiene solo l’estratto richiesto e i dati per riscontrarlo, non l’intero documento o il testo sostituito. Il livello fonti indica documento, impronta, origine e intervallo; il progetto e la revisione sono quelli dei livelli pertinenti. Nel formato sperimentale i dati dell’estratto sono JSON nel campo testuale del livello fonti: nessuna modifica al formato operativo.

**Blocchi verificati:** nessun pacchetto se si chiede la nota con l’ancora del corpo, se si punta al testo prima della revisione con la stessa ancora o se cambiano progetto, documento, revisione, citazione, byte del file o limite disponibile. È bastato un commento nell’archivio ZIP, senza cambiamenti al testo, per invalidare l’ancora precedente. Un pacchetto valido passa esattamente alla soglia; a un byte in meno non esce nemmeno un pacchetto parziale.

**Evidenze:** 3 nuovi test Rust e 14 regressioni in build isolata ripetuta da sorgenti Git puliti. Oracolo OOXML indipendente: 3/3 sezioni coincidenti. Node verifica entrambi gli estratti contro l’oracolo, conserva byte per byte il contesto nel messaggio dell’adapter simulato e scarta la risposta fittizia a revisione cambiata. Il file di prova è rimasto intatto.

**Ripetere:** `bash discovery/v2/qualification/docx-source/qualify_context_source.sh DONOR_GIT CARGO RUSTC CACHE NODE`. Il donatore è il pin `storytold/craft-libs@4d175476c6d1f5edc677553509cf88e5178de228` già documentato in docx-reader-stories. Usare cache e lock del banco DOCX; nessuna sorgente di terzi ridistribuita. Il test copre un paragrafo con una revisione e una nota collegata, non tutta la lettura DOCX né la parità con Word. Non è stato interrogato alcun modello, né sono stati usati file professionali o modificati documenti.
