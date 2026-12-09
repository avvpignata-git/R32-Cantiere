# R33 T16 | Antigravity su Windows: verifica dei pacchetti
9 dicembre 2026 · Analisi statica da Linux · Nessuna esecuzione Windows

Google pubblica la CLI ufficiale 1.5.27 in due eseguibili Windows nativi, x64 e ARM64. Ho scaricato i pacchetti dagli URL Google dei rispettivi manifest di release: **in entrambi i casi lo SHA-512 coincide** e l'intestazione PE conferma l'architettura dichiarata. Entrambi contengono una struttura Authenticode PKCS#7 con certificato intestato a Google LLC e CA intermedia DigiCert. È un riscontro statico del contenuto, non una convalida della firma, della catena di fiducia e della revoca sul computer Windows.

## Passaggio successivo, se si sceglie un PC Windows
Usare la [distribuzione ufficiale Google](https://antigravity.google/download/) per l'architettura effettiva. Prima dell'esecuzione, confrontare con il manifest fissato tramite `Get-FileHash -Algorithm SHA512` e verificare localmente `Get-AuthenticodeSignature`: richiedere stato `Valid` e firmatario atteso. [Riferimento Microsoft](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/get-authenticodesignature). Non aggirare gli avvisi di Windows o la policy aziendale.

Non ho eseguito né installato nulla su Windows, né avviato un login. Prima di inferenza occorre più del check dei pacchetti: sessione ACP nativa autorizzata, quota e impostazione CLI dei crediti extra verificate separatamente, nessun accesso a pratiche o strumenti. Poiché il runner Linux è già pronto, Windows non è un prerequisito ulteriore per la prova dal vivo nel ciclo Work. Nessun acquisto e nessun eseguibile redistribuito.

Prossimo lavoro T16 indipendente avviato: corpus di ammissione per un ponte locale Rust che legga esclusivamente risultati REA e Craft Anything come dati. L'oracolo derivato dall'importatore Python esistente produce già undici casi sintetici: tre ammessi come non fidati e otto respinti. Nessuna esecuzione dei due motori, nessuna modifica al Frame.
