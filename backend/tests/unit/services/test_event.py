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
        service.get("54224c6b-cf24-4a1c-b2a6-4e9fd51c5060")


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
        service.add_player("54224c6b-cf24-4a1c-b2a6-4e9fd51c5060", player)