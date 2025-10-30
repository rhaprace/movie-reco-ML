from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db
from ..models.movie import MovieRecommendation
from ..services.recommender_service import (
    get_recommendations_for_user,
    get_similar_movies,
    get_popular_movies
)

router = APIRouter()


@router.get("/user/{user_id}", response_model=List[MovieRecommendation])
def get_user_recommendations(
    user_id: int,
    limit: int = 10,
    db: Session = Depends(get_db)
):

    recommendations = get_recommendations_for_user(user_id, db, limit)
    return recommendations


@router.get("/similar/{movie_id}", response_model=List[MovieRecommendation])
def get_similar_movie_recommendations(
    movie_id: int,
    limit: int = 10,
    db: Session = Depends(get_db)
):

    similar = get_similar_movies(movie_id, db, limit)
    if not similar:
        raise HTTPException(status_code=404, detail="Movie not found or no similar movies")
    return similar


@router.get("/popular", response_model=List[MovieRecommendation])
def get_popular_movie_recommendations(
    limit: int = 10,
    db: Session = Depends(get_db)
):

    return get_popular_movies(db, limit)

