from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import Engine, create_engine
from sqlalchemy.orm import Session, sessionmaker

from app.api.dependencies import get_db
from app.core.config import get_settings
from app.domain.events.models import Event
from app.domain.players.models import Player
from app.infrastructure.database.base import Base
from app.main import create_app

app = create_app()


@pytest.fixture(scope="session")
def engine() -> Iterator[Engine]:
    settings = get_settings()
    engine = create_engine(
        str(settings.db_test_url),
        echo=settings.debug,
        pool_pre_ping=True,
        hide_parameters=True,
        connect_args={"connect_timeout": 5},
    )
    yield engine
    engine.dispose()


@pytest.fixture(name="session")
def session_fixture(engine: Engine) -> Iterator[Session]:
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    test_session_factory = sessionmaker(
        bind=engine,
        autoflush=False,
        expire_on_commit=False,
    )

    with test_session_factory() as session:
        yield session

    Base.metadata.drop_all(engine)


@pytest.fixture(name="client")
def client_fixture(session: Session) -> Iterator[TestClient]:
    previous_override = app.dependency_overrides.get(get_db)

    def get_session_override():
        yield session

    app.dependency_overrides[get_db] = get_session_override
    try:
        with TestClient(app) as client:
            yield client
    finally:
        if previous_override is None:
            app.dependency_overrides.pop(get_db, None)
        else:
            app.dependency_overrides[get_db] = previous_override


@pytest.fixture(name="event")
def event_fixture(session: Session) -> Event:
    event = Event(name="Test Event", description="Event for tests")
    event.players.extend(Player(name=f"Test Player {i}") for i in range(40))
    session.add(event)
    session.commit()
    session.refresh(event)
    return event
