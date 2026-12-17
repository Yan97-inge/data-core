#!/usr/bin/env python3
"""Ingestion batch des sources IoT vers la zone Raw du Data Lake."""

import hashlib
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE_DIR = ROOT / "dataset" / "data" / "iot"
RAW_DIR = ROOT / "bloc4" / "data_lake" / "raw"
LOG_DIR = ROOT / "bloc4" / "logs"

SOURCES = {
    "camera": "camera_comptage.csv",
    "temperature": "capteurs_temperature.csv",
    "geolocalisation": "geoloc_flotte.csv",
    "rfid": "rfid_scans.json",
}

def sha256_file(path: Path) -> str:
    """Calcule l'empreinte SHA-256 d'un fichier."""
    digest = hashlib.sha256()

    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)

    return digest.hexdigest()

def main() -> None:
    run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    records = []

    LOG_DIR.mkdir(parents=True, exist_ok=True)

    for category, filename in SOURCES.items():
        source = SOURCE_DIR / filename
        destination_dir = RAW_DIR / category / run_id
        destination = destination_dir / filename

        if not source.is_file():
            raise FileNotFoundError(f"Source introuvable : {source}")

        if source.stat().st_size == 0:
            raise ValueError(f"Fichier source vide : {source}")

        destination_dir.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)

        source_hash = sha256_file(source)
        destination_hash = sha256_file(destination)

        if source_hash != destination_hash:
            raise RuntimeError(f"Empreinte différente après copie : {filename}")

        records.append({
            "source": str(source.relative_to(ROOT)),
            "destination": str(destination.relative_to(ROOT)),
            "format": source.suffix.lower().lstrip("."),
            "taille_octets": destination.stat().st_size,
            "sha256": destination_hash,
            "statut": "copie_verifiee",
        })

        print(f"[OK] {filename} -> {destination.relative_to(ROOT)}")

    manifest = {
        "execution_utc": datetime.now(timezone.utc).isoformat(),
        "run_id": run_id,
        "type_ingestion": "batch",
        "zone": "raw",
        "nombre_fichiers": len(records),
        "fichiers": records,
    }

    manifest_path = LOG_DIR / f"ingestion_batch_{run_id}.json"
    manifest_path.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    print(f"\nIngestion terminée : {len(records)} fichiers vérifiés.")
    print(f"Manifeste : {manifest_path.relative_to(ROOT)}")

if __name__ == "__main__":
    main()