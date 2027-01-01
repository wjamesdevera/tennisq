import datetime as dt
from sqlalchemy.orm import Session
from app.domain.events.service import EventService
from app.domain.events.schemas import EventCreate
from app.core.errors import BusinessRuleViolationError
from zoneinfo import ZoneInfo
import pytest
import time_machine


asia_singapore_tz = ZoneInfo("Asia/Singapore")


@pytest.fixture(name="service")
def event_service_fixture(session: Session):
    return EventService(session)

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

