# R33 | Un progetto, due adapter: prima prova di ripresa
9 dicembre 2026 · T16 · Prototipo reversibile, solo dati sintetici

## Risultato
Ho avviato due processi separati che ricevono lo stesso progetto R33 attraverso due adapter fittizi con formati diversi. Entrambi ricevono la stessa identità di progetto, la stessa decisione, la stessa revisione della procedura, lo stesso riferimento di memoria ammesso e la stessa azione da riprendere. L'impronta del pacchetto è identica. La sessione privata del primo adapter non è necessaria e non viene trasferita. Non vengono inviati riferimenti di un altro progetto o non approvati.

Sette test hanno verificato il passaggio via riga di comando, la separazione fra progetti, la mancata trasmissione della sessione precedente, il legame con la revisione della procedura e il rigetto di input oltre limite, chiavi duplicate o campi estranei. Nessun provider effettivo, account, rete, strumento o dato reale. Nessuna modifica al Frame: il file è una fixture, non uno schema definitivo o un nuovo archivio di progetto.

## Funzione selezionata
- [Claude Code](https://code.claude.com/docs/en/how-claude-code-works) documenta istruzioni di progetto in `CLAUDE.md` e riapertura di una propria sessione. Riprendiamo il comportamento utile, istruzioni e lavoro riprendibili, non il suo formato o la sua sessione.
- [Codex App Server](https://developers.openai.com/siwc/token-sharing-open-source/codex-app-server) documenta la ripresa di un proprio thread identificato. In R33 l'identità primaria è il progetto R33, non un thread del provider.
- [T17 / G0](https://github.com/avvpignata-git/R32-Cantiere/issues/4) segue adapter reali, quota e accessi. Al controllo il branch T17 aveva il probe Codex e la procedura live; questa è una prova di accettazione indipendente del passaggio di contesto, non un secondo adapter Codex/Antigravity. Nessun codice di terzi incorporato. Psycarness e Grokbot non sono attribuiti a un repository senza riscontro.
- REA e Craft Anything restano strumenti di costruzione e qualifica: il prossimo lotto verifica quali funzioni dei due consentono di isolare e confrontare moduli d'origine. Non sono stati eseguiti per questo test e non c'è alcun nuovo importatore.

## Riproduzione
Dalla cartella `discovery/v2/qualification/harness-handoff`:
```sh
python3 -B -m unittest -v
python3 -B handoff.py project-fixture.json --project demo-a --adapter alpha
python3 -B handoff.py project-fixture.json --project demo-a --adapter beta
```
I test registrati sono stati eseguiti su Linux con rete isolata, senza dipendenze esterne. Gli output sono sintetici. Il controllo di appartenenza e l'indicatore di approvazione operano sulla fixture R33: non sono un sistema di autenticazione e non autorizzano la spedizione di dati reali.
