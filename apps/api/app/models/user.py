from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from pydantic import BaseModel
from datetime import datetime
from ..database import Base


class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, nullable=False, index=True)
    created_at = Column(DateTime, default=func.now())


class UserCreate(BaseModel):

    username: str


class UserResponse(BaseModel):

    id: int
    username: str
    created_at: datetime

    class Config:
        from_attributes = True
