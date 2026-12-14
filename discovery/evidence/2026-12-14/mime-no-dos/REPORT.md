# ArtCraft MIME: profilo ristretto senza il crate delle tabelle DOS

**Risultato:** nel profilo sintetico a solo corpo testuale si può
rimuovere `craft-codepage` dalla compilazione senza perdere le quattro
codifiche comuni provate. Non basta togliere la dipendenza: il decoder
nudo ripiega su UTF-8. Sullo stesso EML IBM850 l'originale legge
`cä`; la libreria modificata senza il controllo restituisce `c�`.
L'adattatore respinge il messaggio in entrambe le configurazioni e
non restituisce testo parziale.

Su Rust 1.100.1, Linux x86_64, build offline in namespace senza rete,
[quattro gruppi](results.txt) eseguiti su entrambi i bracci con gli
stessi input. Le due [chiusure](baseline.tree) [Cargo](restricted.tree)
differiscono per il solo crate interno `craft-codepage`. In quello
ridotto non è nemmeno estratto. Rimangono `encoding_rs` e i relativi
obblighi di attribuzione (compresa la componente BSD-3-Clause): non
si è dimostrata l'assenza di tutti i codec IBM dal binario, né chiusa
la qualificazione di licenza del pacchetto.

| Controllo | Esito |
|---|---|
| UTF-8, US-ASCII, ISO-8859-1 senza C1, Windows-1252 | Corpo identico nei due build e al testo atteso. |
| IBM437, CP850, IBM852, IBM866, charset vuoto o ignoto | Rifiuto; nessun tentativo di indovinare la codifica. IBM866 è deliberatamente fuori profilo, anche se `encoding_rs` può gestirlo. |
| UTF-8 non valido, high byte in ASCII, C1 in ISO-8859-1, byte non assegnato Windows-1252 | Rifiuto prima del decoder testuale. |
| Nome in RFC 2231, oggetto codificato, header piegato, multipart, base64, superamento del limite | Esclusi dal prototipo; non sono dichiarati messaggi invalidi. |

Il confronto è su una porzione deliberatamente piccola: testo semplice
a singola parte, header ASCII controllati, transfer 7bit/8bit fino a
64 KiB. Non è un parser EML generale e non verifica firme PEC. Nel banco non
sono stati letti messaggi da caselle o utilizzati dati professionali.

## Nomi degli allegati: profilo distinto

Il [manifest storico](../../2026-12-09/mime-intake/REPORT.md) resta
distinto dal profilo per il testo. Riutilizza la sua verifica di struttura
e limiti, con [un controllo precedente all'estrazione del nome](name-guard.rs).
Nei campioni ammessi il nome dichiarato e i byte risultano uguali tanto
nel build originale quanto in quello senza `craft-codepage`, e coincidono
con le letture di Python. Il nome resta un dato dichiarato, non un percorso.

- Ammessi nei test: nomi ASCII anche quotati (compreso il punto e virgola
  letterale), RFC 2231 UTF-8 a segmento singolo e allegato senza nome.
  I tre messaggi storici restano conformi, inclusi i duplicati, quello
  annidato e il nome Unicode.
- Rifiutati nei test: nome RFC 2231 in CP850, encoded-word nel parametro,
  continuazione a più segmenti, percentuali o sequenze UTF-8 non valide,
  più nomi concorrenti nello stesso campo o tra i due campi. Un rifiuto
  non qualifica il messaggio come invalido e non produce un elenco parziale.
- Controllo decisivo: nel secondo allegato di uno stesso EML il parser
  non protetto restituisce `Perizia-cittä.pdf` con le tabelle e
  `Perizia-citt�.pdf` senza. I tre byte `ABC` non cambiano, ma la
  provenienza nominale sì. In entrambe le configurazioni, il controllo
  respinge il manifesto intero anche se il primo allegato è leggibile.

[Esiti](name-results.txt): 7 gruppi per braccio (4 storici, 3 aggiunti);
microbenchmark storico non eseguito. Copertura dei formati deliberatamente
ristretta: non si deducono compatibilità con tutta la posta reale,
tracciabilità della consegna o autenticità. Le codifiche non ammesse
richiederebbero una regola separata o la conservazione per verifica
manuale, non un fallback silenzioso. Nessuna adozione.

## Riproduzione

`sh reproduce.sh /checkout/R32-Cantiere /checkout/craft-libs /path/cargo /path/rustc /nuova/directory`.
Il runner riutilizza manifest e lock del banco sintetico già depositato,
controlla gli SHA-256 dei pacchetti registry prima della preparazione
locale e separa acquisizione da compilazione offline. Il codice
[upstream](https://github.com/storytold/craft-libs/tree/32764922248316a8888aa68721cda80c368d505b)
non è ridistribuito: [prepare.py](prepare.py) applica le sole modifiche
di prova alle copie isolate. Nessuna misura prestazionale per questo
lotto, nessuna promozione o adozione.
