from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List
from ..database import get_db
from ..models.rating import Rating, RatingCreate, RatingResponse
from ..models.movie import Movie

router = APIRouter()


@router.post("/", response_model=RatingResponse)
def create_rating(
    rating_data: RatingCreate,
    db: Session = Depends(get_db)
):

    existing_rating = db.query(Rating).filter(
        Rating.user_id == rating_data.user_id,
        Rating.movie_id == rating_data.movie_id
    ).first()

    if existing_rating:
        existing_rating.rating = rating_data.rating
        db.commit()
        db.refresh(existing_rating)
        rating = existing_rating
    else:
        rating = Rating(**rating_data.model_dump())
        db.add(rating)
        db.commit()
        db.refresh(rating)

    update_movie_statistics(rating_data.movie_id, db)

    return rating


@router.get("/user/{user_id}", response_model=List[RatingResponse])
def get_user_ratings(
    user_id: int,
    skip: int = 0,
    limit: int = 50,
    db: Session = Depends(get_db)
):

    ratings = db.query(Rating).filter(
        Rating.user_id == user_id
    ).offset(skip).limit(limit).all()

    return ratings


@router.get("/movie/{movie_id}", response_model=List[RatingResponse])
def get_movie_ratings(
    movie_id: int,
    skip: int = 0,
    limit: int = 50,
    db: Session = Depends(get_db)
):

    ratings = db.query(Rating).filter(
        Rating.movie_id == movie_id
    ).offset(skip).limit(limit).all()

    return ratings


def update_movie_statistics(movie_id: int, db: Session):

    stats = db.query(
        func.avg(Rating.rating).label('avg_rating'),
        func.count(Rating.id).label('rating_count')
    ).filter(Rating.movie_id == movie_id).first()

    movie = db.query(Movie).filter(Movie.id == movie_id).first()
    if movie and stats:
        movie.avg_rating = float(stats.avg_rating) if stats.avg_rating else 0.0
        movie.rating_count = int(stats.rating_count) if stats.rating_count else 0
        db.commit()
