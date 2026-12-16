import asyncio

from uuid import UUID

from app.db.engine import async_session_maker
from app.repository import insert_sets
from app.schemas.match_log import MatchSetIn


async def main():
    async with async_session_maker() as session:
        sets = [
            MatchSetIn(set_number=1, team_a_score=5, team_b_score=2),
            MatchSetIn(set_number=2, team_a_score=5, team_b_score=2),
        ]
        sets = await insert_sets(session, match_id=1, sets=sets)
        print(sets)

        await session.commit()  # the function only flushes, so commit to persist

asyncio.run(main())
