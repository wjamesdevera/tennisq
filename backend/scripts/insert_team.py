
import asyncio

from uuid import UUID
from app.db.engine import async_session_maker
from app.repository import record_team


async def main():
    async with async_session_maker() as session:

        team_a_id = await record_team(session,
                                      player_ids=[
                                          UUID(
                                              "68174666-7636-462a-851e-524fcb137331"),
                                          UUID("8309dbf8-3d9a-43ae-8fc1-461f4c6f61eb")])
        print(team_a_id)

        await session.commit()

asyncio.run(main())
