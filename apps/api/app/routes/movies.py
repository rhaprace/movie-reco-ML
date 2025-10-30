from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db
from ..models.movie import Movie, MovieResponse

router = APIRouter()


@router.get("/", response_model=List[MovieResponse])
def get_movies(
    skip: int = 0,
    limit: int = 20,
    search: str | None = None,
    genre: str | None = None,
    db: Session = Depends(get_db)
):
    query = db.query(Movie)

    if search:
        query = query.filter(Movie.title.ilike(f"%{search}%"))

    if genre:
        query = query.filter(Movie.genres.ilike(f"%{genre}%"))

    movies = query.offset(skip).limit(limit).all()
    return movies


@router.get("/{movie_id}", response_model=MovieResponse)
def get_movie(movie_id: int, db: Session = Depends(get_db)):

    movie = db.query(Movie).filter(Movie.id == movie_id).first()
    if not movie:
        raise HTTPException(status_code=404, detail="Movie not found")
    return movie


@router.get("/genres/list")
def get_genres(db: Session = Depends(get_db)):

    movies = db.query(Movie.genres).all()
    genres_set = set()

    for (genres_str,) in movies:
        if genres_str:
            for genre in genres_str.split('|'):
                genres_set.add(genre.strip())

    return {"genres": sorted(list(genres_set))}
