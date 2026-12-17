#!/usr/bin/env python3
"""Pseudonymisation des événements IoT issus du streaming."""

import hashlib
import json
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
STAGING_ROOT = ROOT / "bloc4" / "data_lake" / "staging" / "streaming"
CURATED_ROOT = ROOT / "bloc4" / "data_lake" / "curated" / "streaming"

# Réutilisation des fonctions HMAC du traitement batch.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from prepare_curated import load_hmac_key, pseudonymize_vehicle


REQUIRED_FIELDS = {
    "timestamp",
    "entrepot",
    "zone",
    "temperature_c",
    "vehicule_id",
    "lat",
    "lon",
}


def latest_successful_staging_run():
    candidates = []

    for folder in STAGING_ROOT.iterdir():
        if not folder.is_dir():
            continue

        report_path = folder / "rapport_staging_streaming.json"
        events_path = folder / "capteurs.jsonl"

        if not report_path.is_file() or not events_path.is_file():
            continue

        try:
            report = json.loads(report_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue

        if report.get("status") == "success":
            candidates.append(folder)

    if not candidates:
        raise FileNotFoundError(
            "Aucune exécution Staging Streaming réussie disponible."
        )

    return max(candidates, key=lambda folder: folder.name)


def sha256_file(path):
    digest = hashlib.sha256()

    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(65536), b""):
            digest.update(chunk)

    return digest.hexdigest()


def main():
    key = load_hmac_key()
    staging_run = latest_successful_staging_run()

    source_file = staging_run / "capteurs.jsonl"
    output_dir = CURATED_ROOT / staging_run.name

    if output_dir.exists():
        raise FileExistsError(
            f"La sortie existe déjà : {output_dir}. "
            "Aucun fichier n'a été écrasé."
        )

    output_dir.mkdir(parents=True, exist_ok=False)

    try:
        target_file = output_dir / "capteurs.jsonl"

        count = 0
        vehicles = set()
        pseudonyms = set()

        with source_file.open("r", encoding="utf-8") as source, \
                target_file.open("w", encoding="utf-8", newline="\n") as target:

            for line_number, line in enumerate(source, start=1):
                if not line.strip():
                    continue

                event = json.loads(line)

                if not isinstance(event, dict):
                    raise ValueError(
                        f"Événement {line_number} : objet JSON attendu."
                    )

                missing = REQUIRED_FIELDS - event.keys()
                if missing:
                    raise ValueError(
                        f"Événement {line_number} : champs manquants."
                    )

                vehicle_id = event["vehicule_id"]
                if not isinstance(vehicle_id, str) or not vehicle_id.strip():
                    raise ValueError(
                        f"Événement {line_number} : identifiant véhicule invalide."
                    )

                pseudo = pseudonymize_vehicle(vehicle_id, key)

                curated_event = {
                    field: value
                    for field, value in event.items()
                    if field != "vehicule_id"
                }
                curated_event["vehicule_pseudo"] = pseudo

                target.write(
                    json.dumps(curated_event, ensure_ascii=False) + "\n"
                )

                count += 1
                vehicles.add(vehicle_id)
                pseudonyms.add(pseudo)

        if count == 0:
            raise ValueError("Aucun événement à traiter.")

        report = {
            "execution_utc": datetime.now(timezone.utc).isoformat(),
            "run_id": staging_run.name,
            "zone_source": "staging/streaming",
            "zone_destination": "curated/streaming",
            "fichier": "capteurs.jsonl",
            "evenements_traites": count,
            "vehicules_distincts": len(vehicles),
            "pseudonymes_distincts": len(pseudonyms),
            "champ_source_remplace": "vehicule_id",
            "champ_cible": "vehicule_pseudo",
            "algorithme": "HMAC-SHA256",
            "cle_stockee_dans": "bloc4/.env",
            "correspondance_identifiants_stockee": False,
            "sha256": sha256_file(target_file),
            "limites": [
                "La pseudonymisation ne constitue pas une anonymisation.",
                "Les coordonnées GPS et horodatages restent potentiellement identifiants.",
                "Les accès et la conservation doivent être définis selon la finalité."
            ],
        }

        report_path = output_dir / "rapport_curated_streaming.json"
        report_path.write_text(
            json.dumps(report, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

        print("Staging traité :", staging_run.name)
        print("Événements pseudonymisés :", count)
        print("Véhicules distincts :", len(vehicles))
        print("Pseudonymes distincts :", len(pseudonyms))
        print("Statut : success")
        print("Rapport :", report_path.relative_to(ROOT))
        print("Clé secrète : non affichée.")

    except Exception:
        shutil.rmtree(output_dir, ignore_errors=True)
        raise


if __name__ == "__main__":
    main()
