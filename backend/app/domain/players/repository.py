from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.domain.players.models import Player


class PlayerRepository:
    def __init__(self, session: Session):
        self.session = session

    def add(self, player: Player):
        return self.session.add(player)

    def get(self, id: UUID) -> Player:
        stmt = select(Player).where(Player.id == id)
        return self.session.scalar(stmt)
