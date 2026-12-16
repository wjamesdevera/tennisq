
from app.api.dependencies import SessionDep
from app.domain.players.models import Player


def create_player(db: SessionDep, *, player_name: str) -> Player | None:
    db_player = Player(name=player_name)
    db.add(db_player)
    db.commit()
    db.refresh(db_player)
    return db_player
