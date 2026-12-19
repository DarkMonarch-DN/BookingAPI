from datetime import datetime

from pydantic import BaseModel, Field


class RoomCreate(BaseModel):
    name: str
    capacity: int = Field(ge=1)
    description: str = Field(max_length=5000)
    is_active: bool = False


class RoomRead(BaseModel):
    id: int
    name: str
    capacity: int
    description: str
    is_active: bool
    created_at: datetime
