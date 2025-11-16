from fastapi import APIRouter
from sqlalchemy import select

from app.bookings.dao import BookingsDAO
from app.bookings.models import Bookings
from app.bookings.schemas import SBooking
from app.database import async_session_maker
#result.mappings().all()

router = APIRouter(
    prefix="/bookings",
    tags=["Бронирование"]
)

@router.get("", response_model=list[SBooking])
async def get_bookings():
    bookings = await BookingsDAO.find_all()
    return [SBooking.from_orm(b) for b in bookings]
