from fastapi import APIRouter

from src.api.dependencies.services import RoomServiceDep
from src.schemas.room import RoomCreate, RoomRead

router = APIRouter()


@router.post("/rooms", response_model=RoomRead, status_code=201)
async def create_room(room_in: RoomCreate, room_service: RoomServiceDep):
    room = await room_service.create(room_in)
    return room


@router.get("/rooms", response_model=list[RoomRead])
async def get_active_rooms(room_service: RoomServiceDep):
    return await room_service.get_all()
