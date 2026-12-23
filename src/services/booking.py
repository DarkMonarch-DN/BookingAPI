from datetime import UTC, date, datetime, time, timedelta

from fastapi import HTTPException
from sqlalchemy import and_, select
from sqlalchemy.ext.asyncio import AsyncSession

from src.models.booking import Booking, BookingStatus
from src.models.room import Room
from src.schemas.booking import BookingCreate


class BookingService:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def create(self, booking_in: BookingCreate):
        start_time, end_time = (
            booking_in.start_time.astimezone(UTC),
            booking_in.end_time.astimezone(UTC),
        )

        room_existing = await self.session.execute(
            select(Room).where(
                and_(Room.id == booking_in.room_id, Room.is_active.is_(True))
            )
        )

        room = room_existing.scalar_one_or_none()
        if not room:
            raise HTTPException(status_code=404, detail="Room not found")

        another_bookings = await self.session.execute(
            select(Booking)
            .where(
                and_(Booking.status == BookingStatus.active, Booking.room_id == room.id)
            )
            .where(
                and_(
                    Booking.end_time > start_time,
                    Booking.start_time < end_time,
                )
            )
        )

        result = another_bookings.scalars().first()

        if result:
            raise HTTPException(status_code=409, detail="Room is blocked on this time")

        else:
            booking = Booking(**booking_in.model_dump())
            self.session.add(booking)
            await self.session.commit()
            await self.session.refresh(booking)

            return booking

    async def get_by_room_and_date(self, room_id: int, target_date: date):
        room = await self.session.execute(select(Room).where(Room.id == room_id))
        room_exists = room.scalar_one_or_none()
        if not room_exists:
            raise HTTPException(status_code=404, detail="Room not found")

        day_start = datetime.combine(target_date, time.min, tzinfo=UTC)
        day_end = datetime.combine(
            target_date + timedelta(days=1), time.min, tzinfo=UTC
        )

        bookings = await self.session.execute(
            select(Booking)
            .where(
                Booking.room_id == room_id,
                Booking.status == BookingStatus.active,
                Booking.end_time > day_start,
                Booking.start_time < day_end,
            )
            .order_by(Booking.start_time)
        )

        return bookings.scalars().all()

    async def cancel_booking(self, booking_id: int):
        existing = await self.session.execute(
            select(Booking).where(Booking.id == booking_id)
        )

        booking = existing.scalar_one_or_none()

        if not booking:
            raise HTTPException(status_code=404)

        if booking.status == BookingStatus.cancelled:
            raise HTTPException(status_code=400, detail="Booking is already cancelled")

        booking.status = BookingStatus.cancelled

        await self.session.commit()
