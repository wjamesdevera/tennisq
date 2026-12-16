import pytest


def test_create_event_returns_201_with_created_event(client):
    response = client.post("/v1/events", json={"name": "Open Play"})

    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Open Play"
    assert data["id"]
    assert data["createdAt"]
    assert data["updatedAt"]


@pytest.mark.parametrize(
    "payload",
    [
        {},
        {"name": None},
        {"name": 123},
    ],
)
def test_create_event_with_invalid_payload_returns_422(client, payload):
    response = client.post("/v1/events", json=payload)

    assert response.status_code == 422
    assert any(
        error["loc"][-1] == "name"
        for error in response.json()["detail"]
    )
