from datetime import datetime

from app.domain.events.repository import insert_event
from app.infrastructure.database.session import SessionLocal

if __name__ == "__main__":
    with SessionLocal() as session, session.begin():
        event = insert_event(
            session, name="new_event", description="description", date=datetime(2026, 12, 25)
        )
        print(event)
