import psycopg
from psycopg.rows import dict_row

from bloc2.api.config import load_settings


def get_connection():
    settings = load_settings()

    return psycopg.connect(
        host=settings.postgres_host,
        port=settings.postgres_port,
        dbname=settings.postgres_db,
        user=settings.postgres_user,
        password=settings.postgres_password,
        connect_timeout=5,
        row_factory=dict_row,
        options="-c default_transaction_read_only=on",
    )
