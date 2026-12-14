# SILVER · Prima skill sintetica in due formati

Verifica offline sul solo banco della Direzione, revisione
[902c39f7](https://github.com/avvpignata-git/R32-Cantiere/tree/902c39f749d3beaa08c88733a0fcb191019bf8f2/R33/silver).
Fonte unica: il testo di `Metodo/Richiesta.txt` già verificato per SYN-01,
identificato da SHA-256 `4b1772dd5e3278536edb4a332cb5d12a4acc8c85ead9daf8a18f0c9abe75ea18`.

- `outputs/silver-replica-sintetica/SKILL.md`: formato Agent Skills, con intestazione separata dal testo.
- `outputs/google/Richiesta.txt`: istruzione testuale per una successiva prova Google, identica all'originale. Non è un plugin, una skill caricata o un flusso Studio.
- In entrambi i formati, i 280 byte di istruzioni rimangono identici. Comprendono la proposta distinta, il divieto di alterare conclusioni e originali e la sospensione del confronto in assenza di una fonte.

Sette gruppi di controllo eseguiti in Python, senza rete: rigenerazione e
lettura; omissione di una prescrizione in ciascun formato; mutazione comune,
anche se i due risultati concordano; pratica non assegnata; revisione
non assegnata; metodo assente o mutato; file estraneo. Pratica e revisione
sono condizioni della prova, non attestazioni emesse da Google. Il banco
verifica il testo trasmesso, non che un modello lo segua o che legga tutti
gli allegati. Non sono stati prodotti replica, soluzione o stato di ripresa.

## Riproduzione

Dalla cartella di questa evidenza, indicare con `SILVER_INPUT` il percorso assoluto
del banco dei soli ingressi contenente `Metodo/Richiesta.txt`. Da un
checkout della revisione fissata, il testo del metodo è il valore del
secondo argomento della chiamata `scrivi` con destinazione Metodo/Richiesta.txt
in `R33/silver/syn01.py`; non serve avviare il banco di valutazione.

```sh
rev=902c39f749d3beaa08c88733a0fcb191019bf8f2
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v
python3 -B adapter.py check "$SILVER_INPUT" outputs --case SYN-01 --revision "$rev"
out="$(mktemp -d)/proiezioni"
python3 -B adapter.py render "$SILVER_INPUT" "$out" --case SYN-01 --revision "$rev"
diff -r outputs "$out"
```

Per la prima prova Gemini il Cantiere deve verificare una sessione dello
Studio, il canale effettivamente disponibile, la quota inclusa e
l'isolamento al corpus SYN-01. Solo allora usare la richiesta già presente
in Metodo, registrare come sono state rese disponibili le nove fonti e
tenere l'eventuale risposta separata dalla bozza originale. Nessun caricamento
dell'adattatore o dato di accesso nel deposito; nessuna prova Gemini eseguita.
