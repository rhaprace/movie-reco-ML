from fastapi import APIRouter, Depends, BackgroundTasks
from sqlalchemy.orm import Session
from ..database import get_db
from ..services.data_loader import load_movielens_to_db
from ..services.recommender_service import recommender
from ..config import get_settings
import pandas as pd
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent.parent.parent))

router = APIRouter()
settings = get_settings()


@router.post("/load-data")
def load_data(background_tasks: BackgroundTasks, db: Session = Depends(get_db)):

    try:
        background_tasks.add_task(load_movielens_to_db, db)
        return {"message": "Data loading started in background"}
    except Exception as e:
        return {"error": str(e)}


@router.post("/train-model")
def train_model(db: Session = Depends(get_db)):

    try:
        from ..models.movie import Movie
        from ..models.rating import Rating
        
        movies = db.query(Movie).all()
        ratings = db.query(Rating).all()
        
        movies_df = pd.DataFrame([{
            'id': m.id,
            'title': m.title,
            'genres': m.genres,
            'year': m.year
        } for m in movies])
        
        ratings_df = pd.DataFrame([{
            'user_id': r.user_id,
            'movie_id': r.movie_id,
            'rating': r.rating
        } for r in ratings])
        
        print("Training recommendation model...")
        recommender.fit(movies_df, ratings_df)
        
        print("Saving model...")
        recommender.save(settings.model_path)
        
        return {
            "message": "Model trained successfully",
            "movies_count": len(movies_df),
            "ratings_count": len(ratings_df)
        }
    except Exception as e:
        return {"error": str(e)}


@router.get("/stats")
def get_stats(db: Session = Depends(get_db)):
    from ..models.movie import Movie
    from ..models.rating import Rating
    from ..models.user import User

    movies_count = db.query(Movie).count()
    ratings_count = db.query(Rating).count()
    users_count = db.query(User).count()
    movies_with_posters = db.query(Movie).filter(Movie.poster_url.isnot(None)).count()

    return {
        "movies": movies_count,
        "ratings": ratings_count,
        "users": users_count,
        "movies_with_posters": movies_with_posters
    }


@router.post("/fetch-posters")
async def fetch_posters(
    background_tasks: BackgroundTasks,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Fetch movie posters from TMDb for movies without posters."""
    from ..models.movie import Movie
    from ..services.tmdb_service import search_movie_tmdb, get_placeholder_poster

    async def fetch_posters_task():
        movies = db.query(Movie).filter(Movie.poster_url.is_(None)).limit(limit).all()

        for movie in movies:
            tmdb_data = await search_movie_tmdb(movie.title, movie.year)

            if tmdb_data:
                movie.poster_url = tmdb_data.get("poster_url") or get_placeholder_poster(movie.title)
                movie.backdrop_url = tmdb_data.get("backdrop_url")
                if tmdb_data.get("overview") and not movie.overview:
                    movie.overview = tmdb_data.get("overview")
            else:
                movie.poster_url = get_placeholder_poster(movie.title)

            db.commit()
            print(f"Fetched poster for: {movie.title}")

    background_tasks.add_task(fetch_posters_task)

    return {
        "message": f"Fetching posters for up to {limit} movies in background",
        "note": "Set TMDB_API_KEY environment variable for real posters"
    }

