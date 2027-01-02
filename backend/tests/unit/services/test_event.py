from random import Random, randint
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


manila_tz = ZoneInfo("Asia/Manila")


@pytest.fixture(name="service")
def event_service_fixture(session: Session):
    return EventService(session)


@pytest.fixture(name="event")
@time_machine.travel(dt.datetime(2027, 1, 1, 1, 24, tzinfo=manila_tz))
def event_fixture(session: Session):
    event = Event(name="test event", description="test description", date=dt.date(2027, 1, 1))
    session.add(event)
    session.flush()
    session.commit()
    return event


class TestCreate:

    @time_machine.travel(dt.datetime(2027, 1, 1, 1, 24, tzinfo=manila_tz))
    def test_create_event(self, service):
        data = EventCreate(
            name="TZ",
            description="d",
            date=dt.date(2027, 1, 1)
            )
        event = service.create(data)
        assert event.name == "TZ"
        assert event.description == "d"
        assert event.date.date() == dt.date(2027, 1, 1)


    @time_machine.travel(dt.datetime(2027, 1, 1, 1, 24, tzinfo=manila_tz))
    def test_yesterday_date_raises_error(self, service):
        date_today = dt.date.today()
        date_before = date_today - dt.timedelta(days=1)
        data = EventCreate(
            name="Test Event",
            description="Test Event Description",
            date=date_before
            )

        with pytest.raises(BusinessRuleViolationError):
            event = service.create(data)

    @time_machine.travel(dt.datetime(2027, 1, 1, 1, 24, tzinfo=manila_tz))
    def test_50_days_ahead_raises_error(self, service):
        date_today = dt.date.today()
        date_before = date_today - dt.timedelta(days=50)
        data = EventCreate(
            name="Test Event",
            description="Test Event Description",
            date=date_before
            )

        with pytest.raises(BusinessRuleViolationError):
            event = service.create(data)


class TestGet:
    @time_machine.travel(dt.datetime(2027, 1, 1, 1, 24, tzinfo=manila_tz))
    def test_get_a_valid_event_returns_an_event(self, service, event):
        fetch_event = service.get(event.id)

        assert fetch_event.id == event.id
        assert fetch_event.name == event.name
        assert fetch_event.description == event.description
        assert fetch_event.date == dt.date(2027, 1, 1)


    def test_get_a_non_existing_event_raises_error(self, service):
        with pytest.raises(ResourceNotFoundError):
            service.get(str(uuid4()))


@pytest.fixture(name="player")
def player_fixture(session: Session):
    player = Player(name="test player")
    session.add(player)
    session.flush()
    session.commit()
    return player


class TestAddPlayer:
    def test_adding_a_player(self, service, event, player):
        event = service.add_player(event.id, player)

        assert event.players
        assert len(event.players) != 0


    def test_adding_a_player_to_non_existing_event(self, service, player):
        with pytest.raises(ResourceNotFoundError):
            service.add_player(str(uuid4()), player)


PLAYER_COUNT = 100

def realistic_elos(count: int, seed: int = 42) -> list[int]:
    """Bell curve around 1500 (SD 250), kept within 100-2800."""
    rng = Random(seed)
    return [min(2800, max(100, round(rng.gauss(1500, 250)))) for _ in range(count)]


def realistic_matches_played(count: int, seed: int = 42) -> list[int]:
    """Bell curve around 1500 5 (SD 250), kept within 1-10."""
    rng = Random(seed)
    return [min(10, max(1, round(rng.gauss(5, 2)))) for _ in range(count)]


def associate_matches_played(match_count: list[int]) -> dict[str, int]:
    """Randomly split a number of matches into wins and losses"""
    wins = randint(0, match_count)
    return {"win": wins, "lost": match_count - wins}


ELOS = realistic_elos(PLAYER_COUNT)
MATCHES_PLAYED = realistic_matches_played(PLAYER_COUNT)
WIN_LOSS_RECORDS = [
    associate_matches_played(match_count)
    for match_count in MATCHES_PLAYED
]
RANKED_ELOS = sorted(ELOS, reverse=True)
SORTED_MATCHES_PLAYED = sorted(MATCHES_PLAYED)

@pytest.fixture(name="event_with_players")
@time_machine.travel(dt.datetime(2027, 1, 1, 1, 24, tzinfo=manila_tz))
def event_with_players_fixture(session: Session) -> Event:
    player_params = [
        {
            "elo_rating": ELOS[i],
            "matches_won": WIN_LOSS_RECORDS[i]["win"], 
            "matches_lost": WIN_LOSS_RECORDS[i]["lost"]
        }
        for i in range(PLAYER_COUNT)
    ]
    event = Event(
        name="test event",
        description="test description",
        date=dt.date(2027, 1, 1),
        players=[
            Player(name=f"player_{i}", **player_param)
            for i, player_param in enumerate(player_params, start=1)
        ],
    )
    session.add(event)  # cascades to the players
    session.commit()
    return event

class TestGetPlayers:

    def test_get_players_unknown_event_raises(self, service):
        with pytest.raises(ResourceNotFoundError):
            service.get_players(str(uuid4()))


    def test_get_players_event_without_players_returns_empty(self, service, event):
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
    def test_get_players_pagination(self, service, event_with_players, pagination, expected_elos):
        players = service.get_players(event_with_players.id, **pagination)
    
        assert [player.elo_rating for player in players] == expected_elos


class TestEnsurePlayersInEvent:
    PLAYER_COUNT = 4

    def _random_ids(self, count: int):
        return [str(uuid4()) for _ in range(count)]


    def test_ensure_players_in_event_unknown_event_raises(self, service):
        unknown_event_id = str(uuid4())
        player_ids = self._random_ids(PLAYER_COUNT)

        with pytest.raises(ResourceNotFoundError):
            service.ensure_players_in_event(unknown_event_id, player_ids)


    def test_succeeds_for_existing_players(self, service, event_with_players):
        player_ids = [p.id for p in event_with_players.players[:PLAYER_COUNT]]
        # Guard against the fixture silently providing too few players
        assert len(player_ids) == PLAYER_COUNT 

        result = service.ensure_players_in_event(event_with_players.id, player_ids)

        assert result

    @pytest.mark.parametrize("unknown_count", [1, 2, 3, 4])
    def test_unknown_players_raise(self, service, event_with_players, unknown_count):
        known_count = PLAYER_COUNT - unknown_count
        player_ids = [p.id for p in event_with_players.players[:known_count]]
        player_ids += self._random_ids(unknown_count)
        assert len(player_ids) == PLAYER_COUNT

        with pytest.raises(ResourceNotFoundError):
            service.ensure_players_in_event(event_with_players.id, player_ids)


class TestGetCandidatePlayer:
    def test_unknown_event_raise(self, service):
        unknown_event_id = str(uuid4())

        with pytest.raises(ResourceNotFoundError):
            service.get_candidate_player(unknown_event_id)

    def test_insufficient_players_raise(self, service, event):
        with pytest.raises(BusinessRuleViolationError):
            service.get_candidate_player(event.id)

    def test_returns_sorted_matches_played(self, service, event_with_players):
        candidate_players = service.get_candidate_player(event_with_players.id)

        assert [cp.matches_played for cp in candidate_players] == SORTED_MATCHES_PLAYED[:4]