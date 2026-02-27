
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.modules.linka.repositories.linka import LinkaRepository
from app.modules.linka.repositories.linka_click import LinkaClickRepository

from app.modules.linka.services.linka_service import LinkaService


def get_linka_service(db: AsyncSession = Depends(get_db)) -> LinkaService:
    return LinkaService(db, LinkaRepository(db), LinkaClickRepository(db))