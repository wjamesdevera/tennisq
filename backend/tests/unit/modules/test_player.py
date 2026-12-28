import pytest


def test_add_player_to_event_returns_created_player(client, event):
    response = client.post(
        f"/v1/events/{event.id}/players",
        json={"name": "Serena Williams"},
    )

    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Serena Williams"
    assert data["id"]
    assert data["isActive"] is True
    assert data["matchesWon"] == 0
    assert data["matchesLost"] == 0
    assert data["matchesPlayed"] == 0
    assert data["createdAt"]
    assert data["updatedAt"]


@pytest.mark.parametrize("payload", [{}, {"name": None}, {"name": 123}])
def test_add_player_with_invalid_payload_returns_422(client, event, payload):
    response = client.post(f"/v1/events/{event.id}/players", json=payload)

    assert response.status_code == 422
    assert any(error["loc"][-1] == "name" for error in response.json()["detail"])


def test_add_player_to_missing_event_returns_404(client):
    response = client.post(
        "/v1/events/00000000-0000-0000-0000-000000000000/players",
        json={"name": "Serena Williams"},
    )

    assert response.status_code == 404
    assert response.json()["error"]["code"] == "NOT_FOUND"


def test_get_event_players_supports_pagination(client, event):
    response = client.get(f"/v1/events/{event.id}/players?limit=3&offset=2")

    assert response.status_code == 200
    players = response.json()
    assert len(players) == 3
    assert all(player["id"] and player["name"] for player in players)


def test_get_event_players_requires_pagination_parameters(client, event):
    response = client.get(f"/v1/events/{event.id}/players")

    assert response.status_code == 422
