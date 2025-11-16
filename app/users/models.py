from sqlalchemy import Column, String, Integer, JSON, ForeignKey, Date, Computed, VARCHAR
from app.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    email = Column(VARCHAR(255), unique=True)
    hashed_password = Column(VARCHAR(255), nullable=False)
