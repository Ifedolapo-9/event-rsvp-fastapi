from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class RSVPCreate(BaseModel):
    name: Optional[str] = None
    email: str


class RSVPResponse(RSVPCreate):
    id: int
    event_id: int
    created_at: datetime

    class Config:
        from_attributes = True
