from __future__ import annotations

import hashlib
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from dataset.api.app import API_KEY  # Réutilisation de la clé, sans la recopier

URL = "http://127.0.0.1:5050/api/stream/capteurs"
DURATION_SECONDS = 20

REQUIRED_FIELDS = {
    "timestamp",
    "entrepot",
    "zone",
    "temperature_c",
    "vehicule_id",
    "lat",
    "lon",
}


def utc_now():
    return datetime.now(timezone.utc).isoformat()


def main():
    run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    output_dir = ROOT / "bloc4" / "data_lake" / "raw" / "streaming" / run_id
    logs_dir = ROOT / "bloc4" / "logs"

    output_dir.mkdir(parents=True, exist_ok=False)
    logs_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / "capteurs.jsonl"
    manifest_file = logs_dir / f"ingestion_stream_{run_id}.json"

    started_at = utc_now()
    start = time.monotonic()
    received = 0
    rejected = 0
    error_message = None
    digest = hashlib.sha256()

    try:
        with requests.get(
            URL,
            headers={"X-API-Key": API_KEY},
            stream=True,
            timeout=(5, 5),
        ) as response:
            response.raise_for_status()

            with output_file.open("w", encoding="utf-8", newline="\n") as output:
                for line in response.iter_lines(decode_unicode=True):
                    if time.monotonic() - start >= DURATION_SECONDS:
                        break

                    if not line:
                        continue

                    if isinstance(line, bytes):
                        line = line.decode("utf-8")

                    if not line.startswith("data:"):
                        continue

                    raw_data = line[5:].strip()

                    try:
                        event = json.loads(raw_data)
                        if not isinstance(event, dict):
                            raise ValueError("Événement JSON non objet")
                        if not REQUIRED_FIELDS.issubset(event.keys()):
                            raise ValueError("Champs obligatoires manquants")
                        if not isinstance(event["timestamp"], str):
                            raise ValueError("Horodatage invalide")
                        for field in ("temperature_c", "lat", "lon"):
                            if not isinstance(event[field], (int, float)):
                                raise ValueError(f"Valeur numérique invalide : {field}")
                    except (json.JSONDecodeError, ValueError, TypeError):
                        rejected += 1
                        continue

                    serialized = json.dumps(
                        event, ensure_ascii=False, separators=(",", ":")
                    )
                    output.write(serialized + "\n")
                    digest.update((serialized + "\n").encode("utf-8"))
                    received += 1

    except requests.RequestException as exc:
        error_message = type(exc).__name__
    except Exception as exc:
        error_message = type(exc).__name__

    duration = round(time.monotonic() - start, 2)
    status = "success" if received > 0 and error_message is None else (
        "partial" if received > 0 else "error"
    )

    manifest = {
        "run_id": run_id,
        "source": URL,
        "started_at_utc": started_at,
        "duration_seconds": duration,
        "requested_duration_seconds": DURATION_SECONDS,
        "events_received": received,
        "events_rejected": rejected,
        "status": status,
        "output_file": str(output_file.relative_to(ROOT)),
        "sha256": digest.hexdigest(),
        "error_type": error_message,
    }

    manifest_file.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    print(f"Statut : {status}")
    print(f"Événements reçus : {received}")
    print(f"Événements rejetés : {rejected}")
    print(f"Durée : {duration} secondes")
    print(f"Fichier Raw : {output_file.relative_to(ROOT)}")
    print(f"Manifeste : {manifest_file.relative_to(ROOT)}")

    if status == "error":
        print(f"Type d'erreur : {error_message}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
