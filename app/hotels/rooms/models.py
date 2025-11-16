from sqlalchemy import Column, String, Integer, JSON, ForeignKey, Date, Computed, VARCHAR
from app.database import Base

class Rooms(Base):
    __tablename__ = "rooms"
    id = Column(Integer, primary_key=True)
    hotel_id = Column(Integer,ForeignKey("hotels.id"),nullable=False)
    name = Column(VARCHAR(255), nullable=False)
    description=Column(VARCHAR(255), nullable=False)
    price = Column(Integer, nullable=False)
    services = Column(JSON, nullable=False)
    quantity = Column(Integer, nullable=False)
    image_id = Column(Integer)