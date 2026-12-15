

from app.core.dependencies import AsyncSessionDep

from app.models.player import PlayerORM
from app.models.event import EventORM, event_player
from app.schemas.player import PlayerSex
from sqlalchemy import Uuid, select
from typing import Sequence


async def get_ready_players(session: AsyncSessionDep, event_id: Uuid, limit: int = 2, sex: PlayerSex = None) -> Sequence[PlayerORM]:
    stmt = (
        select(PlayerORM)
        .where(
            PlayerORM.is_active.is_(True),
            PlayerORM.events.any(EventORM.id == event_id),
        )
        .order_by(
            PlayerORM.matches_played.asc(),
            PlayerORM.elo_rating.asc(),
        )
    )

    if sex is not None:
        stmt = stmt.where(PlayerORM.sex == sex)

    stmt = stmt.limit(limit)

    players = await session.scalars(stmt)
    return players.all()
