from types import SimpleNamespace
from unittest.mock import Mock

import pytest
from fastapi.testclient import TestClient

from bloc2.api import auth, main


@pytest.fixture
def api_client(monkeypatch):
    """Client API isolé : aucune clé réelle ni connexion PostgreSQL."""
    settings = SimpleNamespace(
        api_key_bi="test-bi-key",
        api_key_data_science="test-ds-key",
    )

    monkeypatch.setattr(auth, "load_settings", lambda: settings)

    repository_mock = Mock(
        return_value={
            "total": 2,
            "limit": 100,
            "offset": 0,
            "items": [
                {"id": 1, "source": "NORDDRIVE"},
                {"id": 2, "source": "FRESHMARKET"},
            ],
        }
    )
    monkeypatch.setattr(main, "get_lignes_commandes", repository_mock)

    return TestClient(main.app), repository_mock


def test_health(api_client):
    client, _ = api_client

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_authentication_missing_key(api_client):
    client, repository_mock = api_client

    response = client.get("/api/v1/lignes-commandes")

    assert response.status_code == 401
    repository_mock.assert_not_called()


def test_authentication_invalid_key(api_client):
    client, repository_mock = api_client

    response = client.get(
        "/api/v1/lignes-commandes",
        headers={"X-API-Key": "invalid-key"},
    )

    assert response.status_code == 401
    repository_mock.assert_not_called()


@pytest.mark.parametrize(
    "api_key",
    ["test-bi-key", "test-ds-key"],
)
def test_authentication_valid_keys(api_client, api_key):
    client, repository_mock = api_client

    response = client.get(
        "/api/v1/lignes-commandes",
        headers={"X-API-Key": api_key},
    )

    assert response.status_code == 200
    assert response.json()["total"] == 2
    repository_mock.assert_called_once()


@pytest.mark.parametrize("limit", [0, 501])
def test_invalid_limit(api_client, limit):
    client, repository_mock = api_client

    response = client.get(
        "/api/v1/lignes-commandes",
        params={"limit": limit},
        headers={"X-API-Key": "test-bi-key"},
    )

    assert response.status_code == 422
    repository_mock.assert_not_called()


def test_negative_offset(api_client):
    client, repository_mock = api_client

    response = client.get(
        "/api/v1/lignes-commandes",
        params={"offset": -1},
        headers={"X-API-Key": "test-bi-key"},
    )

    assert response.status_code == 422
    repository_mock.assert_not_called()


def test_invalid_date_range(api_client):
    client, repository_mock = api_client

    response = client.get(
        "/api/v1/lignes-commandes",
        params={
            "date_debut": "2026-12-17",
            "date_fin": "2026-12-01",
        },
        headers={"X-API-Key": "test-bi-key"},
    )

    assert response.status_code == 422
    repository_mock.assert_not_called()


def test_filters_and_pagination_are_forwarded(api_client):
    client, repository_mock = api_client

    response = client.get(
        "/api/v1/lignes-commandes",
        params={
            "limit": 25,
            "offset": 10,
            "source": "NORDDRIVE",
            "date_debut": "2026-01-01",
            "date_fin": "2026-12-31",
        },
        headers={"X-API-Key": "test-bi-key"},
    )

    assert response.status_code == 200
    repository_mock.assert_called_once()

    kwargs = repository_mock.call_args.kwargs
    assert kwargs["limit"] == 25
    assert kwargs["offset"] == 10
    assert kwargs["source"] == "NORDDRIVE"
    assert str(kwargs["date_debut"]) == "2026-01-01"
    assert str(kwargs["date_fin"]) == "2026-12-31"
