from sqlalchemy.orm import Session

from app.domain.players.models import Player
from app.domain.players.repository import PlayerRepository
from app.domain.players.schemas import PlayerCreate


class PlayerService:
    def __init__(self, session: Session):
        self.session = session
        self.repo = PlayerRepository(session)

    def _normalize_name(self, name: str) -> str:
        return name.strip().lower()

    def create(self, data: PlayerCreate):
        data.name = self._normalize_name(data.name)

        player = Player(**data.model_dump())
        self.repo.add(player)
        self.session.commit()
        self.session.refresh(player)

        return player
