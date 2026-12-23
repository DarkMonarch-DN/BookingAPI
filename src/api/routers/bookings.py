from datetime import date
from typing import Annotated

from fastapi import APIRouter, Query

from src.api.dependencies.services import BookingServiceDep
from src.schemas.booking import BookingCreate, BookingRead

router = APIRouter()


@router.post("/bookings", response_model=BookingRead)
async def create_booking(booking_in: BookingCreate, booking_service: BookingServiceDep):
    booking = await booking_service.create(booking_in)
    return booking


@router.get("/bookings/{room_id}", response_model=list[BookingRead])
async def get_by_room(
    room_id: int,
    date: Annotated[date, Query(description="Must be in UTC")],
    booking_service: BookingServiceDep,
):
    bookings = await booking_service.get_by_room_and_date(room_id, date)
    return bookings


@router.patch("/bookings/{booking_id}/cancel", response_model=None, status_code=204)
async def cancel_booking(booking_id: int, booking_service: BookingServiceDep):
    return await booking_service.cancel_booking(booking_id)
