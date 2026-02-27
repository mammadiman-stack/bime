from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, HttpUrl


class LinkaBase(BaseModel):
    """Base schema shared across Linka schemas"""
    
    original_url: HttpUrl = Field(
        ...,
        description="The original long URL to be shortened",

    )
    class Config:
        from_attributes = True 
        orm_mode = True


class LinkaCreate(LinkaBase):
    pass


class LinkaResponse(LinkaBase):
    """Schema returned to client"""
    
    id: int
    short_code: str
    created_at: datetime
    updated_at: datetime
