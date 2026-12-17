from datetime import date

from fastapi import Depends, FastAPI, HTTPException, Query

from bloc2.api.auth import get_current_role
from bloc2.api.repository import get_lignes_commandes

app = FastAPI(
    title="Omega Data API",
    description=(
        "API REST sécurisée permettant aux équipes BI et Data Science "
        "de consulter les données logistiques consolidées d'Omega."
    ),
    version="1.0.0",
)

@app.get("/health", tags=["Santé"])
def health_check():
    return {"status": "ok"}

@app.get(
    "/api/v1/lignes-commandes",
    tags=["Données consolidées"],
    dependencies=[Depends(get_current_role)],
)
def read_lignes_commandes(
    limit: int = Query(default=100, ge=1, le=500),
    offset: int = Query(default=0, ge=0),
    source: str | None = Query(default=None, max_length=30),
    date_debut: date | None = None,
    date_fin: date | None = None,
):
    if date_debut and date_fin and date_debut > date_fin:
        raise HTTPException(
            status_code=422,
            detail="La date de début doit précéder ou égaler la date de fin.",
        )

    try:
        return get_lignes_commandes(
            limit=limit,
            offset=offset,
            source=source,
            date_debut=date_debut,
            date_fin=date_fin,
        )
    except ValueError as exc:
        raise HTTPException(
            status_code=422,
            detail=str(exc),
        ) from exc