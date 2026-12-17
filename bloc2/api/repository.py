from datetime import date

from bloc2.api.database import get_connection


def get_lignes_commandes(
    limit: int = 100,
    offset: int = 0,
    source: str | None = None,
    date_debut: date | None = None,
    date_fin: date | None = None,
) -> dict:
    if not 1 <= limit <= 500:
        raise ValueError("limit doit être compris entre 1 et 500.")

    if offset < 0:
        raise ValueError("offset ne peut pas être négatif.")

    if date_debut and date_fin and date_debut > date_fin:
        raise ValueError("La date de début doit précéder la date de fin.")

    conditions = []
    params = []

    if source:
        conditions.append("source = %s")
        params.append(source)

    if date_debut:
        conditions.append("date_commande >= %s")
        params.append(date_debut)

    if date_fin:
        conditions.append("date_commande <= %s")
        params.append(date_fin)

    where_clause = (
        "WHERE " + " AND ".join(conditions)
        if conditions
        else ""
    )

    with get_connection() as connection:
        total = connection.execute(
            f"""
            SELECT COUNT(*) AS total
            FROM clients_consolides
            {where_clause}
            """,
            params,
        ).fetchone()["total"]

        lignes = connection.execute(
            f"""
            SELECT
                id,
                source,
                reference_commande,
                date_commande,
                reference_produit,
                designation_produit,
                quantite,
                entrepot_destination,
                poids_unitaire_g,
                chaine_froid_requise
            FROM clients_consolides
            {where_clause}
            ORDER BY date_commande DESC, id DESC
            LIMIT %s OFFSET %s
            """,
            params + [limit, offset],
        ).fetchall()

    return {
        "total": total,
        "limit": limit,
        "offset": offset,
        "items": lignes,
    }
