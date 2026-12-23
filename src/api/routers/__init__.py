from fastapi import APIRouter

from src.api.routers.bookings import router as bookings_router
from src.api.routers.rooms import router as rooms_router

router = APIRouter()

router.include_router(rooms_router, prefix="/v1", tags=["Room"])
router.include_router(bookings_router, prefix="/v1", tags=["Booking"])
