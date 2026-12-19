from fastapi import FastAPI

from src.api.routers import router
from src.models.booking import Booking, BookingStatus
from src.models.room import Room

app = FastAPI(title="Booking")


@app.get("/ping")
async def ping():
    return {"ping": "pong"}


app.include_router(router, prefix="/api")
