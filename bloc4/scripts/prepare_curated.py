#!/usr/bin/env python3
"""Préparation de la zone Curated et pseudonymisation de la géolocalisation."""

import csv
import hashlib
import hmac
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path

from dotenv import dotenv_values


ROOT = Path(__file__).resolve().parents[2]
ENV_FILE = ROOT / "bloc4" / ".env"
STAGING_ROOT = ROOT / "bloc4" / "data_lake" / "staging"
CURATED_ROOT = ROOT / "bloc4" / "data_lake" / "curated"

GEO_FILE = "geoloc_flotte.csv"
OTHER_FILES = [
    "camera_comptage.csv",
    "capteurs_temperature.csv",
    "rfid_scans.json",
]


def load_hmac_key():
    if not ENV_FILE.is_file():
        raise FileNotFoundError("Fichier bloc4/.env introuvable.")

    values = dotenv_values(ENV_FILE)
    secret = values.get("OMEGA_GEO_HMAC_KEY")

    if not secret:
        raise ValueError("Clé OMEGA_GEO_HMAC_KEY absente.")

    try:
        key = bytes.fromhex(secret)
    except ValueError as exc:
        raise ValueError("Format de clé invalide.") from exc

    if len(key) < 32:
        raise ValueError("La clé doit contenir au moins 32 octets.")

    return key


def latest_staging_run():
    runs = sorted(
        path for path in STAGING_ROOT.iterdir()
        if path.is_dir() and (path / "rapport_staging.json").is_file()
    )

    if not runs:
        raise FileNotFoundError("Aucune exécution Staging disponible.")

    return runs[-1]


def pseudonymize_vehicle(vehicle_id, key):
    digest = hmac.new(
        key,
        vehicle_id.encode("utf-8"),
        hashlib.sha256,
    ).hexdigest()

    return "veh_" + digest


def main():
    key = load_hmac_key()
    staging_run = latest_staging_run()
    output_dir = CURATED_ROOT / staging_run.name

    if output_dir.exists():
        raise FileExistsError(
            f"La sortie existe déjà : {output_dir}. "
            "Aucun fichier n'a été écrasé."
        )

    for filename in OTHER_FILES + [GEO_FILE]:
        if not (staging_run / filename).is_file():
            raise FileNotFoundError(
                f"Fichier Staging absent : {filename}"
            )

    output_dir.mkdir(parents=True)

    try:
        # Copie sans transformation des sources non concernées.
        for filename in OTHER_FILES:
            shutil.copy2(
                staging_run / filename,
                output_dir / filename,
            )

        # Transformation de la géolocalisation.
        source_geo = staging_run / GEO_FILE
        target_geo = output_dir / GEO_FILE

        count = 0
        vehicles = set()
        pseudonyms = set()

        with source_geo.open(
            encoding="utf-8-sig", newline=""
        ) as source:
            reader = csv.DictReader(source)

            expected = [
                "timestamp", "vehicule_id", "lat",
                "lon", "vitesse_kmh"
            ]

            if reader.fieldnames != expected:
                raise ValueError(
                    "Schéma inattendu dans le fichier de géolocalisation."
                )

            output_fields = [
                "timestamp", "vehicule_pseudo",
                "lat", "lon", "vitesse_kmh"
            ]

            with target_geo.open(
                "w", encoding="utf-8", newline=""
            ) as target:
                writer = csv.DictWriter(
                    target, fieldnames=output_fields
                )
                writer.writeheader()

                for row in reader:
                    vehicle_id = row["vehicule_id"]

                    if not vehicle_id:
                        raise ValueError(
                            "Identifiant véhicule vide rencontré."
                        )

                    pseudo = pseudonymize_vehicle(vehicle_id, key)

                    writer.writerow({
                        "timestamp": row["timestamp"],
                        "vehicule_pseudo": pseudo,
                        "lat": row["lat"],
                        "lon": row["lon"],
                        "vitesse_kmh": row["vitesse_kmh"],
                    })

                    count += 1
                    vehicles.add(vehicle_id)
                    pseudonyms.add(pseudo)

        report = {
            "execution_utc": datetime.now(timezone.utc).isoformat(),
            "run_id": staging_run.name,
            "zone_source": "staging",
            "zone_destination": "curated",
            "fichiers_copies_sans_transformation": OTHER_FILES,
            "geolocalisation": {
                "fichier": GEO_FILE,
                "lignes_traitees": count,
                "vehicules_distincts": len(vehicles),
                "pseudonymes_distincts": len(pseudonyms),
                "champ_source_remplace": "vehicule_id",
                "champ_cible": "vehicule_pseudo",
                "algorithme": "HMAC-SHA256",
                "cle_stockee_dans": "bloc4/.env",
                "correspondance_identifiants_stockee": False,
            },
            "limites": [
                "La pseudonymisation ne constitue pas une anonymisation.",
                "Les coordonnées GPS et horodatages restent potentiellement identifiants.",
                "Les accès et la conservation doivent être définis selon la finalité."
            ],
        }

        report_path = output_dir / "rapport_curated.json"
        report_path.write_text(
            json.dumps(report, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

        print("Exécution Staging :", staging_run.name)
        print("Fichiers copiés :", len(OTHER_FILES))
        print("Positions traitées :", count)
        print("Véhicules distincts :", len(vehicles))
        print("Pseudonymes distincts :", len(pseudonyms))
        print("Rapport :", report_path.relative_to(ROOT))
        print("Clé secrète : non affichée.")

    except Exception:
        shutil.rmtree(output_dir, ignore_errors=True)
        raise


if __name__ == "__main__":
    main()
