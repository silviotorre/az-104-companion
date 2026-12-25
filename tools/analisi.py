"""Analisi locale dei CSV di LAB-10 e LAB-12."""
import argparse
import csv
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "datasets"


def read_rows(name):
    with (DATA / name).open(encoding="utf-8", newline="") as stream:
        yield from csv.DictReader(stream)


def http_errors():
    counts = Counter()
    for row in read_rows("lab-10-http.csv"):
        if 500 <= int(row["Status"]) <= 599:
            minute = datetime.fromisoformat(row["TimeGenerated"]).replace(second=0, microsecond=0)
            counts[minute, row["Instance"]] += 1
    print("Minuto UTC | Istanza | Errori 5xx")
    for (minute, instance), count in sorted(counts.items()):
        print(f"{minute:%Y-%m-%d %H:%M} | {instance} | {count}")


def correlate():
    storage = defaultdict(list)
    for row in read_rows("lab-12-blob.csv"):
        if row["OperationName"] == "GetBlob":
            storage[row["ClientRequestId"]].append(row)
    clients = sorted(read_rows("lab-12-client.csv"),
                     key=lambda row: (row["ClientUtc"], row["ClientRequestId"]))
    print("Client UTC | ID | Nome | IP | Corrispondenza | Storage UTC | Stato | Dettaglio | Identità | ETag")
    for row in clients:
        key = row["ClientRequestId"]
        matches = sorted(storage[key], key=lambda item: item["TimeGenerated"])
        for item in matches or [{}]:
            fields = [row["ClientUtc"], key, row["Fqdn"], row["Address"], str(bool(matches))]
            fields.extend(item.get(name, "") for name in
                          ("TimeGenerated", "StatusCode", "StatusText", "RequesterObjectId", "Etag"))
            print(" | ".join(fields))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("laboratorio", choices=["10", "12"])
    args = parser.parse_args()
    if args.laboratorio == "10":
        http_errors()
    else:
        correlate()
