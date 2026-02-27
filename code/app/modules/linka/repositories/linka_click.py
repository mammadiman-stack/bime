from sqlalchemy.ext.asyncio import AsyncSession
from ..models.linka import LinkaClick, Linka
from sqlalchemy import select, func
from app.repositories.base import BaseRepository

class LinkaClickRepository(BaseRepository[LinkaClick]):
    def __init__(self, session: AsyncSession):
        super().__init__(session, LinkaClick)

    async def create_click(self, linka_id: int, user_ip: str) -> LinkaClick:
        click_data = {"linka_id": linka_id, "user_ip": user_ip}
        return await self.create(obj_in=click_data)

    async def count_clicks_by_short_code(self, short_code: str) -> tuple[int, bool]:
        query = (
            select(func.count(LinkaClick.id), Linka.id)
            .outerjoin(LinkaClick, Linka.id == LinkaClick.linka_id)
            .where(Linka.short_code == short_code)
            .group_by(Linka.id)
        )

        result = await self.db.execute(query)
        row = result.first()

        if not row:
            return 0, False

        click_count, _ = row
        return click_count, True