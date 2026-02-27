from typing import List
from fastapi import APIRouter, Depends, status, HTTPException
from fastapi.responses import RedirectResponse

from app.dtos.custom_response_dto import CustomResponse
from app.utils.response import create_response
from ....schemas.linka import LinkaCreate, LinkaResponse
from ....services.linka_service import LinkaService
from ....dependencies.services import get_linka_service



router = APIRouter()

@router.post(
    "/",
    response_model=CustomResponse[LinkaResponse],
    summary="Create short link",
    description="Create a new shortened URL"
)
async def create_link(
    obj_in: LinkaCreate,
    linka_service: LinkaService = Depends(get_linka_service)
) -> CustomResponse[LinkaResponse]:

    link = await linka_service.create(obj_in)

    return create_response(
        data=LinkaResponse.from_orm(link)
    )

@router.get(
    "/",
    response_model=CustomResponse[List[LinkaResponse]],
    summary="List all links",
    description="Get all shortened URLs"
)
async def list_links(
    linka_service: LinkaService = Depends(get_linka_service)
) -> CustomResponse[List[LinkaResponse]]:

    links = await linka_service.list()

    if not links:
        return create_response(data=[])

    return create_response(
        data=[LinkaResponse.from_orm(link) for link in links]
    )

@router.get(
    "/code/{short_code}",
    response_model=CustomResponse[LinkaResponse],
    summary="Get link by short code",
    description="Resolve short code to original URL"
)
async def get_by_short_code(
    short_code: str,
    linka_service: LinkaService = Depends(get_linka_service)
) -> CustomResponse[LinkaResponse]:

    link = await linka_service.get_by_short_code(short_code)

    if not link:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Short code not found"
        )

    return create_response(
        data=LinkaResponse.from_orm(link)
    )

@router.get(
    "/{short_code}",
    response_model=CustomResponse[LinkaResponse],
    summary="Get link by short code",
    description="Resolve short code to original URL"
)
async def get_by_short_code(
    short_code: str,
    linka_service: LinkaService = Depends(get_linka_service)
) -> CustomResponse[LinkaResponse]:

    link = await linka_service.get_by_short_code(short_code)

    if not link:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Short code not found"
        )

    return create_response(
        data=LinkaResponse.from_orm(link)
    )

@router.get(
    "/stats/{short_code}", 
    response_model=CustomResponse,
    summary="Short Link Count",
    description="Get Short Link Visited Count"
)
async def get_click_count(
    short_code: str,
    linka_service: LinkaService = Depends(get_linka_service)
)-> CustomResponse[LinkaResponse]:
    count, exist = await linka_service.get_click_count(short_code)
    if not exist:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Short code not found"
        )
    return CustomResponse(data={"short_code": short_code, "click_count": count})

