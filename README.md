# AZ-104 · Microsoft Azure Administrator

Materiali complementari di **Silvio Torre** per *Guida alla certificazione con laboratori, esercizi e scenari operativi*.

Un’applicazione riceve un errore 403 dopo una modifica DNS. Hai a disposizione gli eventi, le richieste del client e i log di Storage. Da quale controllo cominceresti? Puoi provare subito con [LAB-12](labs/lab-12/README.md).

## Come iniziare

1. [Scarica lo ZIP della versione preliminare 0.1.1](https://github.com/silviotorre/az-104-companion/archive/refs/tags/v0.1.1.zip) ed estrailo. Per seguire gli aggiornamenti consulta le [release](https://github.com/silviotorre/az-104-companion/releases).
2. Apri la scheda del laboratorio e i relativi dati. Tutti i file sono leggibili come testo. I CSV sono in UTF-8 con separatore virgola.
3. Lavora offline con il libro e una copia della [scheda di lavoro](docs/scheda.md). Le soluzioni commentate sono nel volume.

Gli esercizi usano il caso simulato Argine. **Non servono una sottoscrizione Azure, credenziali o risorse a pagamento.** I file di esempio illustrano anche operazioni reali da studiare senza eseguirle. Leggi i [prerequisiti e i controlli locali](docs/getting-started.md).

## Laboratori

| Capitolo | Scheda e materiali |
| --- | --- |
| C02 | [LAB-01 · Dall'identità all'accesso effettivo](labs/lab-01/README.md) |
| C03 | [LAB-02 · Separare vincoli, ciclo di vita e segnali di spesa](labs/lab-02/README.md) |
| C04 | [LAB-03 · Leggere e modificare un deployment ARM e Bicep](labs/lab-03/README.md) |
| C05–C06 | [LAB-04 · Topologia e routing](labs/lab-04/README.md) |
| C06–C07 | [LAB-05 · Endpoint e DNS](labs/lab-05/README.md) |
| C07 | [LAB-06 · Account e ridondanza](labs/lab-06/README.md) |
| C08 | [LAB-07 · VM e disponibilità](labs/lab-07/README.md) |
| C09 | [LAB-08 · Rilascio di un’app su App Service](labs/lab-08/README.md) |
| C10 | [LAB-09 · Registry, job e servizio HTTP](labs/lab-09/README.md) |
| C11 | [LAB-10 · Dal degrado alla notifica](labs/lab-10/README.md) |
| C12 | [LAB-11 · Verificare il recupero di Argine](labs/lab-11/README.md) |
| C13 | [LAB-12 · Incidente integrato Argine](labs/lab-12/README.md) |

## Esempi e aggiornamenti

- [Esempi dei capitoli](examples/README.md) · PowerShell, Azure CLI, AzCopy e KQL.
- [Errata corrige](ERRATA.md) · [Segnala un problema](https://github.com/silviotorre/az-104-companion/issues/new/choose) · [Cronologia](CHANGELOG.md).
- [Licenza MIT del codice](LICENSE-CODE) · [Elenco dei 14 file coperti e condizioni per gli altri materiali](LICENSE).

La MIT comprende gli strumenti Python, i comandi di esempio, i template ARM e Bicep, la configurazione del ciclo di vita e le query KQL con i dati incorporati. Per le schede, i CSV autonomi e il diagramma valgono le condizioni generali. Opera indipendente da Microsoft.

La serie 0.x accompagna le prove editoriali. Per la prima edizione cartacea è previsto il tag `v1.0.0`. La versione corrente di `main` può includere modifiche successive.
