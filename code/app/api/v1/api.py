from fastapi import APIRouter

from app.api.v1.endpoints import health
from app.modules.linka.api.v1.endpoints import linka

api_router = APIRouter()

api_router.include_router(health.router, prefix="/health", tags=["health"])
api_router.include_router(linka.router, prefix="/linka", tags=["linka"])
