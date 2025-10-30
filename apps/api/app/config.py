from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):

    app_name: str = "Movie Recommender API"
    app_version: str = "1.0.0"
    debug: bool = True

    database_url: str = "sqlite:///./movie_recommender.db"

    cors_origins: list[str] = [
        "http://localhost:5173",
        "http://localhost:3000",
        "https://*.vercel.app"
    ]

    movielens_dataset_url: str = "https://files.grouplens.org/datasets/movielens/ml-latest-small.zip"
    model_path: str = "./app/model_storage"

    min_ratings_for_recommendation: int = 5
    default_recommendation_count: int = 10

    class Config:
        env_file = ".env"
        case_sensitive = False


@lru_cache()
def get_settings() -> Settings:
    return Settings()
