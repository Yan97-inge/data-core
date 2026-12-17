#!/usr/bin/env python3
"""Validation et préparation des données IoT Raw vers Staging."""

import csv
import json
import math
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
RAW_DIR = ROOT / "bloc4" / "data_lake" / "raw"
STAGING_DIR = ROOT / "bloc4" / "data_lake" / "staging"

CSV_SOURCES = {
    "camera": {
        "filename": "camera_comptage.csv",
        "fields": ["timestamp", "entrepot", "zone", "nb_passages", "sens"],
        "key": ["timestamp", "entrepot", "zone", "sens"],
    },
    "temperature": {
        "filename": "capteurs_temperature.csv",
        "fields": ["timestamp", "entrepot", "zone", "temperature_c", "alerte"],
        "key": ["timestamp", "entrepot", "zone"],
    },
    "geolocalisation": {
        "filename": "geoloc_flotte.csv",
        "fields": ["timestamp", "vehicule_id", "lat", "lon", "vitesse_kmh"],
        "key": ["timestamp", "vehicule_id"],
    },
}

RFID_FIELDS = [
    "scan_id", "timestamp", "palette_id",
    "entrepot", "zone", "produit_sku"
]


def parse_timestamp(value):
    parsed = datetime.fromisoformat(value)
    return parsed.isoformat()


def parse_number(value, field):
    number = float(value)
    if not math.isfinite(number):
        raise ValueError(f"{field} doit être un nombre fini")
    return number


def latest_common_run():
    run_sets = []

    for category in ["camera", "temperature", "geolocalisation", "rfid"]:
        folder = RAW_DIR / category
        if not folder.is_dir():
            raise FileNotFoundError(f"Dossier Raw absent : {folder}")

        run_sets.append({
            item.name for item in folder.iterdir() if item.is_dir()
        })

    common = set.intersection(*run_sets)

    if not common:
        raise FileNotFoundError("Aucune exécution Raw commune aux 4 sources")

    return sorted(common)[-1]


def validate_csv_record(category, row):
    record = dict(row)

    for field in CSV_SOURCES[category]["fields"]:
        if not record.get(field, "").strip():
            raise ValueError(f"Champ obligatoire vide : {field}")

    record["timestamp"] = parse_timestamp(record["timestamp"])

    if category == "camera":
        value = int(record["nb_passages"])
        if value < 0:
            raise ValueError("nb_passages doit être positif ou nul")
        if record["sens"] not in {"entree", "sortie"}:
            raise ValueError("sens doit être entree ou sortie")
        record["nb_passages"] = value

    elif category == "temperature":
        record["temperature_c"] = parse_number(
            record["temperature_c"], "temperature_c"
        )
        if record["alerte"] not in {"0", "1"}:
            raise ValueError("alerte doit valoir 0 ou 1")
        record["alerte"] = int(record["alerte"])

    elif category == "geolocalisation":
        record["lat"] = parse_number(record["lat"], "lat")
        record["lon"] = parse_number(record["lon"], "lon")
        record["vitesse_kmh"] = parse_number(
            record["vitesse_kmh"], "vitesse_kmh"
        )

        if not -90 <= record["lat"] <= 90:
            raise ValueError("Latitude hors plage [-90, 90]")
        if not -180 <= record["lon"] <= 180:
            raise ValueError("Longitude hors plage [-180, 180]")
        if record["vitesse_kmh"] < 0:
            raise ValueError("Vitesse négative")

    return record


def validate_rfid_record(row):
    record = dict(row)

    for field in RFID_FIELDS:
        if record.get(field) is None or str(record[field]).strip() == "":
            raise ValueError(f"Champ obligatoire vide : {field}")

    record["timestamp"] = parse_timestamp(str(record["timestamp"]))
    record["scan_id"] = str(record["scan_id"]).strip()

    return record


def process_records(category, rows, fields, key_fields, validator):
    accepted = []
    rejected = []
    seen = set()

    for index, row in enumerate(rows, start=1):
        try:
            record = validator(row)
            key = tuple(str(record[field]) for field in key_fields)

            if key in seen:
                raise ValueError(f"Doublon fonctionnel : {key}")

            seen.add(key)
            accepted.append(record)

        except (ValueError, TypeError, KeyError, OverflowError) as exc:
            rejected.append({
                "ligne": index,
                "motif": str(exc),
                "donnee_source": row,
            })

    return accepted, rejected


def read_csv_source(path, expected_fields):
    with path.open(encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        if reader.fieldnames != expected_fields:
            raise ValueError(
                f"Colonnes inattendues dans {path.name} : {reader.fieldnames}"
            )

        return list(reader)


def write_csv(path, records, fields):
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(records)


def write_json(path, records):
    path.write_text(
        json.dumps(records, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def main():
    run_id = latest_common_run()
    output_dir = STAGING_DIR / run_id
    reject_dir = output_dir / "rejets"

    output_dir.mkdir(parents=True, exist_ok=True)
    reject_dir.mkdir(parents=True, exist_ok=True)

    report = {
        "run_id": run_id,
        "zone_source": "raw",
        "zone_destination": "staging",
        "sources": {},
    }

    for category, config in CSV_SOURCES.items():
        source = RAW_DIR / category / run_id / config["filename"]
        rows = read_csv_source(source, config["fields"])

        accepted, rejected = process_records(
            category,
            rows,
            config["fields"],
            config["key"],
            lambda row, c=category: validate_csv_record(c, row),
        )

        write_csv(
            output_dir / config["filename"],
            accepted,
            config["fields"],
        )
        write_json(reject_dir / f"{category}_rejets.json", rejected)

        report["sources"][category] = {
            "lues": len(rows),
            "acceptees": len(accepted),
            "rejetees": len(rejected),
        }

    rfid_source = RAW_DIR / "rfid" / run_id / "rfid_scans.json"
    rfid_rows = json.loads(rfid_source.read_text(encoding="utf-8"))

    if not isinstance(rfid_rows, list):
        raise ValueError("La source RFID doit contenir une liste JSON")

    accepted, rejected = process_records(
        "rfid",
        rfid_rows,
        RFID_FIELDS,
        ["scan_id"],
        validate_rfid_record,
    )

    write_json(output_dir / "rfid_scans.json", accepted)
    write_json(reject_dir / "rfid_rejets.json", rejected)

    report["sources"]["rfid"] = {
        "lues": len(rfid_rows),
        "acceptees": len(accepted),
        "rejetees": len(rejected),
    }

    report["total"] = {
        "lues": sum(item["lues"] for item in report["sources"].values()),
        "acceptees": sum(item["acceptees"] for item in report["sources"].values()),
        "rejetees": sum(item["rejetees"] for item in report["sources"].values()),
    }

    report_path = output_dir / "rapport_staging.json"
    write_json(report_path, report)

    print(f"Exécution Raw traitée : {run_id}")
    for category, stats in report["sources"].items():
        print(
            f"{category}: {stats['acceptees']} acceptées, "
            f"{stats['rejetees']} rejetées"
        )

    print(
        f"TOTAL : {report['total']['acceptees']} acceptées, "
        f"{report['total']['rejetees']} rejetées"
    )
    print(f"Rapport : {report_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
