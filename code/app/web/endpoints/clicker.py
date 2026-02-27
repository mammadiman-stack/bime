from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import RedirectResponse

from app.modules.linka.services.linka_service import LinkaService
from app.modules.linka.dependencies.services import get_linka_service

router = APIRouter()

@router.get("/{short_code}", summary="Redirect to original URL")
async def redirect_short_link(short_code: str, request: Request, linka_service: LinkaService = Depends(get_linka_service)):
    result = await linka_service.get_link_id_and_url_by_short_code(short_code)
    if not result:
        raise HTTPException(status_code=404, detail="Short code not found")
    link_id, original_url = result
    if not link_id or not original_url:
        raise HTTPException(status_code=404, detail="Short code not found")
    await linka_service.log_click(link_id, request.client.host if request.client else "unknown")
    return RedirectResponse(url=original_url)