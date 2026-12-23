from datetime import UTC, datetime, timedelta
from typing import Self

from pydantic import AwareDatetime, BaseModel, EmailStr, model_validator

from src.core.config import settings
from src.models.booking import BookingStatus


class BookingCreate(BaseModel):
    room_id: int
    user_email: EmailStr

    start_time: AwareDatetime
    end_time: AwareDatetime

    @model_validator(mode="after")
    def time_validate(self) -> Self:
        if self.start_time >= datetime.now(
            tz=UTC
        ) and self.end_time >= self.start_time + timedelta(
            minutes=settings.min_booking_time_minutes
        ):
            return self
        else:
            raise ValueError("Time validation error")


class BookingRead(BaseModel):
    id: int
    room_id: int
    user_email: str
    start_time: datetime
    end_time: datetime

    status: BookingStatus
    created_at: datetime
