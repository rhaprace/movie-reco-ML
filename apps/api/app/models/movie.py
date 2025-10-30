from sqlalchemy import Column, Integer, String, Float, Text
from pydantic import BaseModel
from ..database import Base


class Movie(Base):

    __tablename__ = "movies"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False, index=True)
    genres = Column(String, nullable=False)
    year = Column(Integer, nullable=True)
    overview = Column(Text, nullable=True)
    poster_url = Column(String, nullable=True)
    backdrop_url = Column(String, nullable=True)
    avg_rating = Column(Float, default=0.0)
    rating_count = Column(Integer, default=0)


class MovieCreate(BaseModel):

    title: str
    genres: str
    year: int | None = None
    overview: str | None = None


class MovieResponse(BaseModel):

    id: int
    title: str
    genres: str
    year: int | None
    overview: str | None
    poster_url: str | None
    backdrop_url: str | None
    avg_rating: float
    rating_count: int

    class Config:
        from_attributes = True


class MovieRecommendation(BaseModel):

    id: int
    title: str
    genres: str
    year: int | None
    overview: str | None
    poster_url: str | None
    backdrop_url: str | None
    avg_rating: float
    rating_count: int
    recommendation_score: float

    class Config:
        from_attributes = True
