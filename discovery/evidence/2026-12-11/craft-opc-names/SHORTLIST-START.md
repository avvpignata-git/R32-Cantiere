# Proposta T16: rosa di componenti per una prima integrazione di laboratorio

Bozza aperta. Obiettivo: ottenere una scelta motivata per funzione, non sommare moduli. Le righe indicano un primo confronto, non acquisizioni.

| Funzione utile all’harness | Evidenza | Indicazione provvisoria | Prossimo riscontro |
|---|---|---|---|
| Citazioni esportate senza perdita | [craft-xml, frammento](../craft-xml-lexical/REPORT.md) | Candidato stretto: scrittura di campi fissi con rifiuto esplicito, non lettore | Costo e fedeltà a parità di requisiti rispetto a un writer indipendente; ricontrollo su macOS |
| Individuare le note collegate in Word | [craft-opc, frammento](REPORT.md) | Ammissibile come calcolo/inventario, subordinato alla verifica della parte | Confrontare con lettore DOCX qualificato e misurare il vantaggio rispetto alla lettura attuale |
| Lettura di copie SQLite | [craft-sqlite e WAL](../craft-sqlite-wal/REPORT.md) | Riserva: supporto per analizzare copie, non sostituzione di SQLite | Motivare un caso che richieda il lettore limitato; comparare con SQLite ufficiale con stessi input e vincoli |

Non è una seconda specifica dell’harness. Il seguito aggiungerà i candidati pertinenti di dicembre e distinguerà prove indipendenti, piattaforme effettive, costo delle dipendenze e termini di distribuzione.
