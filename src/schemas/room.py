from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class RoomCreate(BaseModel):
    name: str
    capacity: int = Field(ge=1)
    description: str | None = Field(default=None, max_length=5000)
    is_active: bool = True


class RoomRead(BaseModel):
    id: int
    name: str
    capacity: int
    description: str | None
    is_active: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
