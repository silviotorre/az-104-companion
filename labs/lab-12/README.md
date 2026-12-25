# LAB-12 · Incidente integrato Argine

C13 · Esercizio offline con dati sintetici. Bastano il volume e un editor di testo. Nessuna risorsa Azure da creare o eliminare.

## Materiali

- [lab-12-blob.csv](../../datasets/lab-12-blob.csv)
- [lab-12-client.csv](../../datasets/lab-12-client.csv)
- [lab-12-eventi.csv](../../datasets/lab-12-eventi.csv)
- [lab-12.kql](../../examples/kql/lab-12.kql)

## Prova

Ricostruisci la sequenza r-pre, r-fail e r-post. Abbina le righe client ai GetBlob con lo stesso ClientRequestId. Conserva anche le richieste prive di corrispondenza e tutte le risposte dei retry.

## Verifica

Confronta IP, identità, codice ed ETag. Tratta r-alt, r-nolog e r-retry come varianti indipendenti. Motiva il primo controllo da eseguire prima di cambiare i ruoli.

Per controllare il risultato sui CSV dalla cartella principale usa `python tools/analisi.py 12`. Il programma riproduce le operazioni sui dati in locale. La query KQL si può studiare in un editor.

Confronta il ragionamento con il laboratorio del volume. Conserva le risposte nella tua [scheda](../../docs/scheda.md) ed elimina eventuali copie di lavoro.

[Torna ai laboratori](../../README.md)
