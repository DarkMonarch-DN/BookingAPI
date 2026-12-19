from typing import Sequence  # noqa: UP035

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.models.room import Room
from src.schemas.room import RoomCreate


class RoomService:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def get_all(self) -> Sequence[Room]:
        rooms = await self.session.execute(select(Room).where(Room.is_active.is_(True)))
        return rooms.scalars().all()

    async def create(self, room_in: RoomCreate) -> Room:
        room = Room(**room_in.model_dump())

        self.session.add(room)
        await self.session.commit()
        await self.session.refresh(room)
        return room
