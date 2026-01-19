from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class EventCreate(BaseModel):
    title: str
    description: str
    date: str
    location: str


class EventResponse(EventCreate):
    id: int
    flyer_filename: str | None
    # created_at: datetime

    class Config:
        from_attributes = True
