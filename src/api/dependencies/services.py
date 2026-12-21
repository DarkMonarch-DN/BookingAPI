from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.api.dependencies.database import get_async_session
from src.services.booking import BookingService
from src.services.room import RoomService


def get_room_service(session: Annotated[AsyncSession, Depends(get_async_session)]):
    return RoomService(session)


def get_booking_service(session: Annotated[AsyncSession, Depends(get_async_session)]):
    return BookingService(session)


# Aliases
RoomServiceDep = Annotated[RoomService, Depends(get_room_service)]
BookingServiceDep = Annotated[BookingService, Depends(get_booking_service)]
