from collections.abc import Sequence

from sqlalchemy import Uuid, select
from sqlalchemy.orm import selectinload

from app.core.dependencies import AsyncSessionDep
from app.models.event import EventORM
from app.models.match import MatchLogORM, SetORM
from app.models.player import PlayerORM
from app.models.team import TeamORM
from app.schemas.match_log import MatchCategory, MatchSetIn
from app.schemas.player import PlayerSex


async def get_ready_players(
    session: AsyncSessionDep, event_id: Uuid, limit: int = 2, sex: PlayerSex = None
) -> Sequence[PlayerORM]:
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


async def get_player(player_id: Uuid, *, session: AsyncSessionDep) -> PlayerORM | None:
    stmt = select(PlayerORM).where(PlayerORM.id == player_id)
    return (await session.scalars(stmt)).first()


async def _get_players(session: AsyncSessionDep, *, player_ids: list[Uuid]) -> Sequence[PlayerORM]:
    stmt = select(PlayerORM).where(PlayerORM.id.in_(player_ids))
    players = (await session.execute(stmt)).scalars().all()

    if missing := set(player_ids) - {p.id for p in players}:
        raise ValueError(f"Unknown player ids: {missing}")

    return players


async def record_match_log(session: AsyncSessionDep, event_id: Uuid):
    raise NotImplementedError


async def record_team(
    session: AsyncSessionDep,
    *,
    player_ids: list[Uuid],
) -> int:
    players = await _get_players(session, player_ids=player_ids)

    team = TeamORM(players=players)
    session.add(team)
    await session.flush()
    return team.id


async def insert_match(
    session: AsyncSessionDep,
    *,
    event_id: Uuid,
    category: MatchCategory,
    team_a_id: int,
    team_b_id: int,
) -> MatchLogORM:
    new_match = MatchLogORM(
        event_id=event_id, category=category, team_a_id=team_a_id, team_b_id=team_b_id
    )
    session.add(new_match)
    await session.flush()
    return new_match


async def insert_sets(
    session: AsyncSessionDep, match_id: int, sets: list[MatchSetIn]
) -> list[SetORM]:
    new_sets = [
        SetORM(
            match_id=match_id,
            set_number=m_set.set_number,
            team_a_score=m_set.team_a_score,
            team_b_score=m_set.team_b_score,
        )
        for m_set in sets
    ]

    session.add_all(new_sets)
    await session.flush()
    return new_sets


async def update_player_elo(session: AsyncSessionDep, player_id: Uuid, elo_rating: int) -> bool:
    player = await get_player(player_id, session=session)
    player.matches_played += 1
    player.elo_rating = int(elo_rating)

    return player is not None


async def add_match_sets(
    session: AsyncSessionDep,
    *,
    match_id: int,
    sets: list[SetORM],
) -> MatchLogORM | None:
    match = await session.scalar(
        select(MatchLogORM)
        .where(MatchLogORM.id == match_id)
        .options(selectinload(MatchLogORM.sets))
    )
    if match is None:
        return None

    match.sets.extend(sets)
    await session.flush()
    return match
