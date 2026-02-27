from typing import Optional
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from ..models.linka import Linka
from app.repositories.base import BaseRepository

class LinkaRepository(BaseRepository[Linka]):
    """Repository for user-related database operations"""
    
    def __init__(self, db: AsyncSession):
        """
        Initialize the repository with database session.
        
        Args:
            db: SQLAlchemy async session
        """
        super().__init__(db, Linka)
    
    async def get_by_short_code(self, short_code: str) -> Optional[Linka]:
        """
        Get a Linka by short code.
        
        Args:
            short_code: short code of linka
            
        Returns:
            Linka if found, None otherwise
        """
        query = select(Linka).where(Linka.short_code == short_code)
        result = await self.db.execute(query)
        return result.scalars().first()
    
    async def get_link_id_and_url_by_short_code(self, short_code:str) -> Optional[tuple[int, str]]:
        query = select(Linka.id, Linka.original_url).where(Linka.short_code == short_code)
        result = await self.db.execute(query)
        row = result.one_or_none()
        return row