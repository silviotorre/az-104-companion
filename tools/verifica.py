"""Controlla i materiali originali senza modificarli."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    errors = []
    for name, expected in manifest.items():
        path = (ROOT / name).resolve()
        if not path.is_relative_to(ROOT) or not path.is_file():
            errors.append(f"File mancante o esterno: {name}")
        elif hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            errors.append(f"File modificato: {name}")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Verificati {len(manifest)} materiali.")


if __name__ == "__main__":
    main()
