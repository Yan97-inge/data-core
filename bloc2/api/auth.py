import hmac
from typing import Annotated

from fastapi import HTTPException, Security, status
from fastapi.security import APIKeyHeader

from bloc2.api.config import load_settings


api_key_header = APIKeyHeader(
    name="X-API-Key",
    auto_error=False,
)


def get_current_role(
    api_key: Annotated[str | None, Security(api_key_header)],
) -> str:
    settings = load_settings()

    if not api_key:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Clé API manquante ou invalide.",
        )

    is_bi = hmac.compare_digest(api_key, settings.api_key_bi)
    is_data_science = hmac.compare_digest(
        api_key,
        settings.api_key_data_science,
    )

    if is_bi:
        return "BI"

    if is_data_science:
        return "DATA_SCIENCE"

    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Clé API manquante ou invalide.",
    )
