from random import Random
from uuid import uuid4
import datetime as dt
from sqlalchemy.orm import Session
from app.domain.events.service import EventService
from app.domain.events.schemas import EventCreate
from app.domain.events.models import Event
from app.domain.players.models import Player
from app.core.errors import BusinessRuleViolationError, ResourceNotFoundError
from zoneinfo import ZoneInfo
import pytest
import time_machine


asia_singapore_tz = ZoneInfo("Asia/Singapore")


@pytest.fixture(name="service")
def event_service_fixture(session: Session):
    return EventService(session)


@pytest.fixture(name="event")
@time_machine.travel(dt.datetime(2027, 1, 1, 1, 24, tzinfo=asia_singapore_tz))
def event_fixture(session: Session):
    event = Event(name="test event", description="test description", date=dt.date(2027, 1, 1))
    session.add(event)
    session.flush()
    session.commit()
    return event


@time_machine.travel(dt.datetime(2027, 1, 1, 1, 24, tzinfo=asia_singapore_tz))
def test_create_event(service):
    data = EventCreate(
        name="TZ",
        description="d",
        date=dt.date(2027, 1, 1)
        )
    event = service.create(data)
    assert event.name == "TZ"
    assert event.description == "d"
    assert event.date == dt.date(2027, 1, 1)


@time_machine.travel(dt.datetime(2027, 1, 1, 1, 24, tzinfo=asia_singapore_tz))
def test_yesterday_date_raises_error(service):
    date_today = dt.date.today()
    date_before = date_today - dt.timedelta(days=1)
    data = EventCreate(
        name="Test Event",
        description="Test Event Description",
        date=date_before
        )

    with pytest.raises(BusinessRuleViolationError):
        event = service.create(data)


@time_machine.travel(dt.datetime(2027, 1, 1, 1, 24, tzinfo=asia_singapore_tz))
def test_get_a_valid_event_returns_an_event(service, event):
    fetch_event = service.get(event.id)

    assert fetch_event.id == event.id
    assert fetch_event.name == event.name
    assert fetch_event.description == event.description
    assert fetch_event.date == dt.date(2027, 1, 1)


def test_get_a_non_existing_event_raises_error(service):
    with pytest.raises(ResourceNotFoundError):
        service.get(str(uuid4()))


@pytest.fixture(name="player")
def player_fixture(session: Session):
    player = Player(name="test player")
    session.add(player)
    session.flush()
    session.commit()
    return player


def test_adding_a_player(service, event, player):
    event = service.add_player(event.id, player)

    assert event.players
    assert len(event.players) != 0


def test_adding_a_player_to_non_existing_event(service, player):
    with pytest.raises(ResourceNotFoundError):
        service.add_player(str(uuid4()), player)


PLAYER_COUNT = 100
 
 
def realistic_elos(count: int, seed: int = 42) -> list[int]:
    """Bell curve around 1500 (SD 250), kept within 100-2800."""
    rng = Random(seed)
    return [min(2800, max(100, round(rng.gauss(1500, 250)))) for _ in range(count)]
 
 
ELOS = realistic_elos(PLAYER_COUNT)
RANKED_ELOS = sorted(ELOS, reverse=True)


@pytest.fixture(name="event_with_players")
@time_machine.travel(dt.datetime(2027, 1, 1, 1, 24, tzinfo=asia_singapore_tz))
def event_with_players_fixture(session: Session) -> Event:
    event = Event(
        name="test event",
        description="test description",
        date=dt.date(2027, 1, 1),
        players=[
            Player(name=f"player_{i}", elo_rating=elo)
            for i, elo in enumerate(ELOS, start=1)
        ],
    )
    session.add(event)  # cascades to the players
    session.commit()
    return event


def test_get_players_unknown_event_raises(service):
    with pytest.raises(ResourceNotFoundError):
        service.get_players(str(uuid4()))


def test_get_players_event_without_players_returns_empty(service, event):
    assert list(service.get_players(event.id)) == []


@pytest.mark.parametrize(
    ("pagination", "expected_elos"),
    [
        pytest.param({}, RANKED_ELOS[:10], id="default-page"),
        pytest.param({"limit": 20}, RANKED_ELOS[:20], id="limit"),
        pytest.param({"offset": 10}, RANKED_ELOS[10:20], id="offset"),
        pytest.param({"limit": 5, "offset": 10}, RANKED_ELOS[10:15], id="limit-and-offset"),
        pytest.param({"offset": 95}, RANKED_ELOS[95:], id="partial-last-page"),
        pytest.param({"offset": PLAYER_COUNT}, [], id="offset-past-end"),
    ],
)
def test_get_players_pagination(service, event_with_players, pagination, expected_elos):
    players = service.get_players(event_with_players.id, **pagination)
 
    assert [player.elo_rating for player in players] == expected_elos