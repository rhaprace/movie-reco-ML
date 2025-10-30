import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent.parent.parent))

from packages.model.recommender import HybridRecommender
from sqlalchemy.orm import Session
from ..models.movie import Movie, MovieRecommendation
from ..config import get_settings
import pandas as pd

settings = get_settings()

recommender = HybridRecommender(content_weight=0.4)


def load_recommender():
    try:
        recommender.load(settings.model_path)
        print("Recommender model loaded successfully!")
    except Exception as e:
        print(f"Error loading recommender: {e}")
        print("Please train the model first using the /train endpoint")


def get_recommendations_for_user(
    user_id: int,
    db: Session,
    top_n: int = 10
) -> list[MovieRecommendation]:
    try:
        recommendations = recommender.get_recommendations(user_id, top_n)

        if not recommendations:
            return get_popular_movies(db, top_n)

        movie_ids = [movie_id for movie_id, _ in recommendations]
        scores_dict = {movie_id: score for movie_id, score in recommendations}

        movies = db.query(Movie).filter(Movie.id.in_(movie_ids)).all()

        result = []
        for movie in movies:
            result.append(MovieRecommendation(
                id=movie.id,
                title=movie.title,
                genres=movie.genres,
                year=movie.year,
                overview=movie.overview,
                poster_url=movie.poster_url,
                backdrop_url=movie.backdrop_url,
                avg_rating=movie.avg_rating,
                rating_count=movie.rating_count,
                recommendation_score=scores_dict.get(movie.id, 0.0)
            ))

        result.sort(key=lambda x: x.recommendation_score, reverse=True)

        return result
    except Exception as e:
        print(f"Error getting recommendations: {e}")
        return get_popular_movies(db, top_n)


def get_similar_movies(
    movie_id: int,
    db: Session,
    top_n: int = 10
) -> list[MovieRecommendation]:
    try:
        similar = recommender.content_based.get_similar_movies(movie_id, top_n)

        if not similar:
            return []

        movie_ids = [mid for mid, _ in similar]
        scores_dict = {mid: score for mid, score in similar}

        movies = db.query(Movie).filter(Movie.id.in_(movie_ids)).all()

        result = []
        for movie in movies:
            result.append(MovieRecommendation(
                id=movie.id,
                title=movie.title,
                genres=movie.genres,
                year=movie.year,
                overview=movie.overview,
                poster_url=movie.poster_url,
                backdrop_url=movie.backdrop_url,
                avg_rating=movie.avg_rating,
                rating_count=movie.rating_count,
                recommendation_score=scores_dict.get(movie.id, 0.0)
            ))

        result.sort(key=lambda x: x.recommendation_score, reverse=True)

        return result
    except Exception as e:
        print(f"Error getting similar movies: {e}")
        return []


def get_popular_movies(db: Session, top_n: int = 10) -> list[MovieRecommendation]:
    movies = db.query(Movie).filter(
        Movie.rating_count >= 50
    ).order_by(
        Movie.avg_rating.desc()
    ).limit(top_n).all()

    return [
        MovieRecommendation(
            id=movie.id,
            title=movie.title,
            genres=movie.genres,
            year=movie.year,
            overview=movie.overview,
            poster_url=movie.poster_url,
            backdrop_url=movie.backdrop_url,
            avg_rating=movie.avg_rating,
            rating_count=movie.rating_count,
            recommendation_score=movie.avg_rating
        )
        for movie in movies
    ]
