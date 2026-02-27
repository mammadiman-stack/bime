from typing import List, Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from ..models.linka import LinkaClick
from app.repositories.base import BaseRepository


class LinkaClickRepository(BaseRepository[LinkaClick]):
    """Repository for link click tracking"""

    def __init__(self, db: AsyncSession):
        """
        Initialize the repository with database session.

        Args:
            db: SQLAlchemy async session
        """
        super().__init__(db, LinkaClick)

    async def create_click(self, linka_id: int, user_ip: str) -> LinkaClick:
        """
        Create a new click record for a link.

        Args:
            linka_id: ID of the Linka
            user_ip: IP address of the client

        Returns:
            The created LinkaClick object
        """
        click = LinkaClick(linka_id=linka_id, user_ip=user_ip)
        return await self.create(obj_in=click)

    async def get_clicks_by_link(self, linka_id: int) -> List[LinkaClick]:
        """
        Get all clicks for a specific link.

        Args:
            linka_id: ID of the Linka

        Returns:
            List of LinkaClick objects
        """
        query = select(LinkaClick).where(LinkaClick.linka_id == linka_id)
        result = await self.db.execute(query)
        return result.scalars().all()

    async def count_clicks(self, linka_id: int) -> int:
        """
        Count the number of clicks for a specific link.

        Args:
            linka_id: ID of the Linka

        Returns:
            Number of clicks
        """
        query = select(func.count(LinkaClick.id)).where(LinkaClick.linka_id == linka_id)
        result = await self.db.execute(query)
        return result.scalar() or 0