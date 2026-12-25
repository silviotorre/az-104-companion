# Lavorare offline

Scarica ed estrai l’intero archivio prima di scollegarti. Apri `README.md` nella cartella principale con un editor. Se non hai un visualizzatore Markdown, segui i percorsi indicati tra parentesi. Le schede in `labs` indicano quali file aprire. Per i CSV importa le colonne come testo per conservare indirizzi, identificativi e orari UTC.

Per LAB-03 puoi modificare i template in un editor. Se hai già Bicep CLI, i comandi locali in `conversione.txt` consentono anche di confrontare i risultati della compilazione. Usa una cartella di lavoro separata. Il diagramma di LAB-04 descrive i due collegamenti anche in formato testuale.

## Controlli facoltativi

Con Python 3.10 o successivo, dalla cartella estratta, puoi eseguire questi comandi in PowerShell. Usano solo la libreria standard e leggono file locali.

```powershell
python tools/verifica.py
python tools/analisi.py 10
python tools/analisi.py 12
```

Se il comando disponibile sul tuo computer è `python3`, usalo al posto di `python`. La verifica confronta i 37 materiali estratti con le impronte del pacchetto. In caso di differenze ripeti la prova su una copia appena estratta. L’analisi calcola gli errori per istanza o le correlazioni tra richieste e risposte. La verifica della sintassi KQL richiede un motore compatibile.

Per ricominciare elimina solo le copie modificate e riparti dai file originali. [Indice](../README.md)
