from datetime import datetime
from pydantic import BaseModel, Field
from typing import Literal

JourneyStatus = Literal["active", "paused", "completed", "cancelled"]

class JourneyCreate(BaseModel):
    user_name: str = Field(..., min_length=2, max_length=80)
    title: str = Field(..., min_length=3, max_length=120)
    origin: str = Field(..., min_length=2, max_length=120)
    destination: str = Field(..., min_length=2, max_length=120)

class JourneyResponse(BaseModel):
    id: str
    user_name: str
    title: str
    origin: str
    destination: str
    status: JourneyStatus
    created_at: datetime
