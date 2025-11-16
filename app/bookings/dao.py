from sqlalchemy import select

from app.DAO.base import BaseDAO
from app.bookings.models import Bookings
from app.database import async_session_maker

class BookingsDAO(BaseDAO):
    model = Bookings
