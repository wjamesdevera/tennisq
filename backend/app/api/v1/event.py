import uuid

from fastapi import APIRouter, HTTPException, status

from app.core.dependencies import AsyncSessionDep
from app.core.errors import AlreadyExistsError, NotFoundError, api_error
from app.repository import (
    add_match_sets,
    get_ready_players,
    insert_match,
    insert_sets,
    record_team,
    update_player_elo,
)
from app.schemas.event import CreateEvent, ReadEvent
from app.schemas.match_log import MatchCategory, MatchLogIn
from app.schemas.player import CreatePlayer
from app.services.event_service import EventService
from app.services.game_service import compute_tennis_elo, get_game_sex

router = APIRouter()


async def get_event_or_404(
    session, event_id: uuid.UUID, *, with_club: bool = False, with_players: bool = False
):
    event = await EventService(session).find_event(
        event_id, with_club=with_club, with_players=with_players
    )
    if not event:
        raise api_error(
            status.HTTP_404_NOT_FOUND,
            f"Event: {event_id} not found.",
            "EVENT_NOT_FOUND",
        )
    return event


# GET /v1/events/:event_id
@router.get("/{event_id}", status_code=status.HTTP_200_OK)
async def get_event(event_id: uuid.UUID, session: AsyncSessionDep):
    event = await get_event_or_404(session, event_id)
    formatted_event = ReadEvent.model_validate(event)
    return {
        "status": "success",
        "data": formatted_event,
    }


# GET /v1/events/:event_id/players
@router.get("/{event_id}/players", status_code=status.HTTP_200_OK)
async def get_event_players(
    event_id: uuid.UUID, session: AsyncSessionDep, limit: int = 20, offset: int = 0
):
    event_service = EventService(session)
    try:
        players = await event_service.get_event_player(event_id, limit, offset)
    except NotFoundError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "status": "error",
                "message": f"Event ID: {event_id} not found",
                "code": 404,
            },
        ) from None

    return {
        "status": "success",
        "data": players,
    }


# POST /v1/events/
@router.post("", status_code=status.HTTP_201_CREATED)
async def create_event(event: CreateEvent, session: AsyncSessionDep):
    event_service = EventService(session)
    new_event = await event_service.create_event(event)
    return {"status": "success", "data": new_event}


# POST /v1/events/:event_id/players
@router.post("/{event_id}/players", status_code=status.HTTP_201_CREATED)
async def add_player(event_id: uuid.UUID, player: CreatePlayer, session: AsyncSessionDep):
    event_service = EventService(session)
    try:
        new_player = await event_service.add_player(player=player, event_id=event_id)
    except NotFoundError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "status": "error",
                "message": f"Event ID: {event_id} not found.",
                "code": 404,
            },
        ) from None
    except AlreadyExistsError:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail={
                "status": "error",
                "message": f"Player: {player.first_name} {player.last_name} already exist.",
                "code": 409,
            },
        ) from None
    return {"status": "success", "data": new_player}


# match making
@router.get("/{event_id}/matchmaking/candidates")
async def match_making(
    event_id: uuid.UUID, session: AsyncSessionDep, category: MatchCategory = MatchCategory.ANY
):
    await get_event_or_404(session, event_id, with_players=True)

    limit = 2
    if category in [
        MatchCategory.MENS_DOUBLES,
        MatchCategory.WOMENS_DOUBLES,
        MatchCategory.MIXED_DOUBLES,
    ]:
        limit = 4

    team_a, team_b = [], []
    players_sex = get_game_sex(category)
    valid_players = await get_ready_players(session, event_id, limit, players_sex)
    for i, player in enumerate(valid_players):
        if i % 2 == 0:
            team_a.append(player)
        else:
            team_b.append(player)

    return {"status": "success", "data": {"team_a": team_a, "team_b": team_b}}


@router.post("/{event_id}/matchmaking/")
async def record_match(
    event_id: uuid.UUID,
    match_log: MatchLogIn,
    session: AsyncSessionDep,
    category: MatchCategory = MatchCategory.ANY,
):
    event = await get_event_or_404(session, event_id, with_players=True)

    # Check if players belongs to event
    event_players = {player.id: player for player in event.players}

    team_a_ids = set(match_log.team_a)
    team_b_ids = set(match_log.team_b)
    missing_a = team_a_ids - event_players.keys()
    missing_b = team_b_ids - event_players.keys()

    if missing_a or missing_b:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail={
                "status": "error",
                "message": f"Some players were not found in event {event_id}",
                "code": "PLAYER_NOT_IN_EVENT",
                "missing_players": {
                    "team_a": sorted(missing_a),
                    "team_b": sorted(missing_b),
                },
            },
        )

    # insert score

    # calculate new elo
    player_a_elo = event_players[match_log.team_a[0]].elo_rating
    player_b_elo = event_players[match_log.team_b[0]].elo_rating

    # TODO: Create a function to compute or sum all scores

    new_player_a_elo, new_player_b_elo = compute_tennis_elo(
        player_a_elo, player_b_elo, match_log.sets[0].team_a_score, match_log.sets[0].team_b_score
    )

    # TODO: check if category is valid create a function for valid category

    # TODO: Record yung match log
    team_a_id = await record_team(session, player_ids=match_log.team_a)
    team_b_id = await record_team(session, player_ids=match_log.team_b)

    match_orm = await insert_match(
        session,
        event_id=event_id,
        category=category,
        team_a_id=team_a_id,
        team_b_id=team_b_id,
    )

    match_sets = await insert_sets(session, match_id=match_orm.id, sets=match_log.sets)

    await add_match_sets(session, match_id=match_orm.id, sets=match_sets)

    await update_player_elo(session, event_players[match_log.team_a[0]].id, new_player_a_elo)
    await update_player_elo(session, event_players[match_log.team_b[0]].id, new_player_b_elo)

    await session.flush()

    return {
        "status": "success",
        "players": {
            "team_a": event_players[match_log.team_a[0]],
            "team_b": event_players[match_log.team_b[0]],
        },
    }
