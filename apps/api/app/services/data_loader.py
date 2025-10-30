import sys
from pathlib import Path
import pandas as pd

sys.path.append(str(Path(__file__).parent.parent.parent.parent))

from packages.model.preprocess import (
    download_movielens_dataset,
    load_movielens_data,
    prepare_data_for_training
)
from sqlalchemy.orm import Session
from ..models.movie import Movie
from ..models.rating import Rating
from ..models.user import User
from ..config import get_settings

settings = get_settings()


def load_movielens_to_db(db: Session):

    try:
        download_movielens_dataset(
            settings.movielens_dataset_url,
            "./data"
        )
    except Exception as e:
        print(f"Dataset already exists or error downloading: {e}")

    movies_df, ratings_df = load_movielens_data()
    movies_processed, ratings_processed = prepare_data_for_training(
        movies_df,
        ratings_df
    )

    print("Loading movies into database...")
    for _, row in movies_processed.iterrows():
        year_value = None
        if pd.notna(row['year']):
            try:
                year_value = int(row['year'])
            except (ValueError, TypeError):
                year_value = None

        movie = Movie(
            id=int(row['id']),
            title=row['title'],
            genres=row['genres'],
            year=year_value,
            avg_rating=float(row['avg_rating']),
            rating_count=int(row['rating_count'])
        )
        db.merge(movie)

    db.commit()
    print(f"Loaded {len(movies_processed)} movies")

    unique_users = ratings_processed['user_id'].unique()
    print("Loading users into database...")
    for user_id in unique_users:
        user = User(id=int(user_id), username=f"user_{user_id}")
        db.merge(user)

    db.commit()
    print(f"Loaded {len(unique_users)} users")

    print("Loading ratings into database...")
    batch_size = 1000
    for i in range(0, len(ratings_processed), batch_size):
        batch = ratings_processed.iloc[i:i+batch_size]
        for _, row in batch.iterrows():
            rating = Rating(
                user_id=int(row['user_id']),
                movie_id=int(row['movie_id']),
                rating=float(row['rating'])
            )
            db.add(rating)
        db.commit()
        print(f"Loaded {min(i+batch_size, len(ratings_processed))}/{len(ratings_processed)} ratings")

    print("Data loading complete!")
    return movies_processed, ratings_processed
