from typing import List, Optional, Union
import secrets
import string
from ..models.linka import Linka, LinkaClick
from app.modules.linka.schemas.linka import LinkaCreate
from ..repositories.linka import LinkaRepository
from ..repositories.linka_click import LinkaClickRepository

from sqlalchemy.ext.asyncio import AsyncSession



BASE62_ALPHABET = string.ascii_letters + string.digits

class LinkaService:    

    def __init__(self, db: AsyncSession, linka_repo: LinkaRepository, linka_click_repo: LinkaClickRepository):
        self.db = db
        self.linka_repo = linka_repo
        self.linka_click_repo = linka_click_repo

    async def get(self, linka_id: int) -> Optional[Linka]:
        result = await self.linka_repo.get(linka_id)
        return result

    async def get_by_short_code(self, short_code: str) -> Optional[Linka]:
        result = await self.linka_repo.get_by_short_code(short_code)
        return result
    
    async def get_link_id_and_url_by_short_code(self, short_code: str) -> Optional[tuple[int, str]]:
        result = await self.linka_repo.get_link_id_and_url_by_short_code(short_code)
        return result

    async def list(self) -> List[Linka]:
        result, _ = await self.linka_repo.get_multi()
        return result
    
    async def log_click(self, linka_id: int, user_ip: str):
        await self.linka_click_repo.create_click(linka_id, user_ip)
    
    @staticmethod 
    def generate_short_code(length: int = 8) -> str:
        """Generate a random base62 short code"""
        return ''.join(secrets.choice(BASE62_ALPHABET) for _ in range(length))

    async def create(self, obj_in: LinkaCreate) -> Linka:
        db_obj = obj_in.dict()

        if not db_obj.get("short_code"):
            for _ in range(5):
                short_code = self.generate_short_code(8)

                exists = await self.linka_repo.get_by_short_code(short_code)
                if not exists:
                    db_obj["short_code"] = short_code
                    break
            else:
                raise Exception("Failed to generate unique short code")
        return await self.linka_repo.create(obj_in=db_obj)
    
    async def get_click_count(self, short_code: str) -> tuple[int, bool]:
        """
        Get total click count for a short code.
        """
        return await self.linka_click_repo.count_clicks_by_short_code(short_code)
