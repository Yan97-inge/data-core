#!/usr/bin/env python3
"""Validation des événements SSE Raw vers Staging."""

import hashlib
import json
import math
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
RAW_ROOT = ROOT / "bloc4" / "data_lake" / "raw" / "streaming"
STAGING_ROOT = ROOT / "bloc4" / "data_lake" / "staging" / "streaming"

REQUIRED_FIELDS = {
    "timestamp", "entrepot", "zone", "temperature_c",
    "vehicule_id", "lat", "lon",
}


def validate_event(event):
    if not isinstance(event, dict):
        raise ValueError("L'événement doit être un objet JSON.")

    missing = REQUIRED_FIELDS - event.keys()
    if missing:
        raise ValueError("Champs manquants : " + ", ".join(sorted(missing)))

    for field in ("entrepot", "zone", "vehicule_id"):
        if not isinstance(event[field], str) or not event[field].strip():
            raise ValueError(f"{field} doit être une chaîne non vide.")

    timestamp = event["timestamp"]
    if not isinstance(timestamp, str) or not timestamp.strip():
        raise ValueError("timestamp doit être une chaîne non vide.")

    try:
        parsed = datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError("timestamp n'est pas au format ISO.") from exc

    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)

    normalized = dict(event)
    normalized["timestamp"] = parsed.isoformat()

    for field in ("temperature_c", "lat", "lon"):
        value = event[field]
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"{field} doit être numérique.")
        if not math.isfinite(value):
            raise ValueError(f"{field} doit être fini.")

    if not -90 <= event["lat"] <= 90:
        raise ValueError("Latitude hors plage [-90, 90].")

    if not -180 <= event["lon"] <= 180:
        raise ValueError("Longitude hors plage [-180, 180].")

    return normalized


def main():
    if not RAW_ROOT.is_dir():
        raise FileNotFoundError(f"Dossier Raw absent : {RAW_ROOT}")

    sources = sorted(
        path for path in RAW_ROOT.iterdir()
        if path.is_dir() and (path / "capteurs.jsonl").is_file()
    )

    if not sources:
        raise FileNotFoundError("Aucun flux SSE Raw disponible.")

    source_dir = sources[-1]
    source_file = source_dir / "capteurs.jsonl"
    processing_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    output_dir = STAGING_ROOT / f"{source_dir.name}_staging_{processing_id}"

    output_dir.mkdir(parents=True, exist_ok=False)

    accepted_file = output_dir / "capteurs.jsonl"
    rejected_file = output_dir / "rejets.jsonl"
    report_file = output_dir / "rapport_staging_streaming.json"

    accepted_count = 0
    rejected_count = 0
    digest = hashlib.sha256()

    with source_file.open("r", encoding="utf-8") as source, \
         accepted_file.open("w", encoding="utf-8", newline="\n") as accepted, \
         rejected_file.open("w", encoding="utf-8", newline="\n") as rejected:

        for line_number, line in enumerate(source, start=1):
            try:
                event = json.loads(line)
                validated = validate_event(event)
                serialized = json.dumps(
                    validated, ensure_ascii=False, separators=(",", ":")
                )
                output_line = serialized + "\n"
                accepted.write(output_line)
                digest.update(output_line.encode("utf-8"))
                accepted_count += 1

            except (json.JSONDecodeError, ValueError, TypeError) as exc:
                rejection = {
                    "line": line_number,
                    "reason": str(exc),
                }
                rejected.write(
                    json.dumps(rejection, ensure_ascii=False) + "\n"
                )
                rejected_count += 1

    report = {
        "source": str(source_file.relative_to(ROOT)),
        "source_run_id": source_dir.name,
        "processed_at_utc": datetime.now(timezone.utc).isoformat(),
        "records_accepted": accepted_count,
        "records_rejected": rejected_count,
        "records_total": accepted_count + rejected_count,
        "status": "success" if rejected_count == 0 else "with_rejections",
        "output_file": str(accepted_file.relative_to(ROOT)),
        "rejections_file": str(rejected_file.relative_to(ROOT)),
        "sha256_accepted_file": digest.hexdigest(),
    }

    report_file.write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    print(f"Exécution Raw traitée : {source_dir.name}")
    print(f"Événements acceptés : {accepted_count}")
    print(f"Événements rejetés : {rejected_count}")
    print(f"Rapport : {report_file.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
