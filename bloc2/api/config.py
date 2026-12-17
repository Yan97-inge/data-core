import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv


ENV_FILE = Path(__file__).resolve().parent / ".env"

load_dotenv(dotenv_path=ENV_FILE, override=False)


@dataclass(frozen=True)
class Settings:
    api_host: str
    api_port: int
    api_key_bi: str
    api_key_data_science: str
    postgres_db: str
    postgres_user: str
    postgres_password: str
    postgres_host: str
    postgres_port: int


def load_settings() -> Settings:
    required = [
        "API_HOST",
        "API_PORT",
        "API_KEY_BI",
        "API_KEY_DATA_SCIENCE",
        "POSTGRES_DB",
        "POSTGRES_USER",
        "POSTGRES_PASSWORD",
        "POSTGRES_HOST",
        "POSTGRES_PORT",
    ]

    missing = [
        name for name in required
        if not os.getenv(name)
    ]

    if missing:
        raise ValueError(
            "Variables d'environnement manquantes : "
            + ", ".join(missing)
        )

    if os.getenv("API_KEY_BI", "").startswith("replace_with_"):
        raise ValueError("La clé API BI doit être remplacée.")

    if os.getenv("API_KEY_DATA_SCIENCE", "").startswith("replace_with_"):
        raise ValueError("La clé API Data Science doit être remplacée.")

    try:
        api_port = int(os.environ["API_PORT"])
        postgres_port = int(os.environ["POSTGRES_PORT"])
    except ValueError as exc:
        raise ValueError("Les ports doivent être numériques.") from exc

    if not 1 <= api_port <= 65535:
        raise ValueError("API_PORT doit être compris entre 1 et 65535.")

    if not 1 <= postgres_port <= 65535:
        raise ValueError("POSTGRES_PORT doit être compris entre 1 et 65535.")

    return Settings(
        api_host=os.environ["API_HOST"],
        api_port=api_port,
        api_key_bi=os.environ["API_KEY_BI"],
        api_key_data_science=os.environ["API_KEY_DATA_SCIENCE"],
        postgres_db=os.environ["POSTGRES_DB"],
        postgres_user=os.environ["POSTGRES_USER"],
        postgres_password=os.environ["POSTGRES_PASSWORD"],
        postgres_host=os.environ["POSTGRES_HOST"],
        postgres_port=postgres_port,
    )
