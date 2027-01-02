
from app.domain.players.service import PlayerService
from app.domain.players.schemas import PlayerCreate
import pytest
from sqlalchemy.orm import Session

@pytest.fixture(name="service")
def player_service_fixture(session: Session):
    return PlayerService(session)





class TestCreate:
    def test_valid_name(self, service):
        data = PlayerCreate(
            name="Serena Wiliams"
        )
        player = service.create(data)
        assert player.name == data.name.lower()
