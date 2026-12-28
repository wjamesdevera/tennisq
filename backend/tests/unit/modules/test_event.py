import pytest


def test_create_event_returns_201_with_created_event(client):
    response = client.post(
        "/v1/events",
        json={
            "name": "Open Play",
            "description": "Casual games",
            "date": "2026-06-15T10:00:00",
        },
    )

    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Open Play"
    assert data["description"] == "Casual games"
    assert data["date"]
    assert data["id"]
    assert data["createdAt"]
    assert data["updatedAt"]


@pytest.mark.parametrize(
    "payload",
    [
        {},
        {"name": None},
        {"name": 123},
        {"name": "Open Play", "description": "Casual games"},
    ],
)
def test_create_event_with_invalid_payload_returns_422(client, payload):
    response = client.post("/v1/events", json=payload)

    assert response.status_code == 422
    assert any(
        error["loc"][-1] in {"name", "description", "date"}
        for error in response.json()["detail"]
    )


def test_get_event_returns_event(client, event):
    response = client.get(f"/v1/events/{event.id}")

    assert response.status_code == 200
    data = response.json()
    assert data["id"] == str(event.id)
    assert data["name"] == event.name


def test_get_missing_event_returns_404(client):
    response = client.get("/v1/events/00000000-0000-0000-0000-000000000000")

    assert response.status_code == 404
    assert response.json()["error"]["code"] == "NOT_FOUND"


def test_get_event_with_invalid_id_returns_422(client):
    response = client.get("/v1/events/not-a-uuid")

    assert response.status_code == 422
