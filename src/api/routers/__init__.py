from fastapi import APIRouter

from src.api.routers.rooms import router as rooms_router

router = APIRouter()

router.include_router(rooms_router, prefix="/v1", tags=["Room"])
