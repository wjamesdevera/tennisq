from uuid import UUID

from app.domain.events.repository import get_event_player
from app.infrastructure.database.session import SessionLocal

if __name__ == "__main__":
    with SessionLocal() as session, session.begin():
        player = get_event_player(
            session,
            event_id=UUID("bb2e788c-89ac-41a7-82a0-9c848b4fd0e4"),
            player_id=UUID("db90957c-e2c7-4bf7-8e0c-2e9ec4bd5a45"),
        )
        print(player)
