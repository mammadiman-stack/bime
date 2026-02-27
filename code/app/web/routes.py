from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import RedirectResponse

from app.modules.linka.services.linka_service import LinkaService
from app.modules.linka.dependencies.services import get_linka_service
from app.web.endpoints.clicker import router

web_router = APIRouter()

web_router.include_router(router, prefix="", tags=["web"])
