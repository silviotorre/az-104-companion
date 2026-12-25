# LAB-10 · Dal degrado alla notifica

C11 · Esercizio offline con dati sintetici. Bastano il volume e un editor di testo. Nessuna risorsa Azure da creare o eliminare.

## Materiali

- [lab-10-cpu.csv](../../datasets/lab-10-cpu.csv)
- [lab-10-diagnosi.csv](../../datasets/lab-10-diagnosi.csv)
- [lab-10-http.csv](../../datasets/lab-10-http.csv)
- [lab-10-monitor.csv](../../datasets/lab-10-monitor.csv)
- [lab-10.kql](../../examples/kql/lab-10.kql)

## Prova

Raggruppa le risposte HTTP 5xx per istanza e minuto UTC. Nel CSV CPU applica la soglia strettamente maggiore dell’80% e cerca tre valutazioni consecutive senza violazione dopo l’attivazione. Considera ogni valore già aggregato su cinque minuti.

## Verifica

Confronta la tua aggregazione con la query e, se vuoi, con il comando locale indicato sotto. Il conteggio HTTP e lo stato dell’alert CPU sono due esercizi distinti.

Per controllare il risultato sui CSV dalla cartella principale usa `python tools/analisi.py 10`. Il programma riproduce le operazioni sui dati in locale. La query KQL si può studiare in un editor.

Confronta il ragionamento con il laboratorio del volume. Conserva le risposte nella tua [scheda](../../docs/scheda.md) ed elimina eventuali copie di lavoro.

[Torna ai laboratori](../../README.md)
