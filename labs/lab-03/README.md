# LAB-03 · Leggere e modificare un deployment ARM e Bicep

C04 · Esercizio offline con dati sintetici. Bastano il volume e un editor di testo. Nessuna risorsa Azure da creare o eliminare.

## Materiali

- [lab-03-anteprima.csv](../../datasets/lab-03-anteprima.csv)
- [argine.arm.json](argine.arm.json)
- [argine.bicep](argine.bicep)
- [conversione.txt](conversione.txt)

## Prova

In una copia dei due modelli modifica il prefisso predefinito da 10.42.1.0/24 a 10.42.2.0/24. Segui il riferimento al gruppo di sicurezza. Nel CSV individua la risorsa che la modalità Complete propone di eliminare.

## Verifica

Confronta scope, parametri, subnet e dipendenze. Con Bicep CLI già installata puoi leggere conversione.txt e usare i comandi locali in una cartella vuota con le sole copie. La decompilazione crea roundtrip.bicep. Mantieni separati originale e variante.

Confronta il ragionamento con il laboratorio del volume. Conserva le risposte nella tua [scheda](../../docs/scheda.md) ed elimina eventuali copie di lavoro.

[Torna ai laboratori](../../README.md)
