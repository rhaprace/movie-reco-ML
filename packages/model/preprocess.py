import pandas as pd
import zipfile
import urllib.request
from pathlib import Path
import re


def download_movielens_dataset(url: str, extract_path: str = "./data"):
    Path(extract_path).mkdir(parents=True, exist_ok=True)

    zip_path = f"{extract_path}/movielens.zip"

    print(f"Downloading MovieLens dataset from {url}...")
    urllib.request.urlretrieve(url, zip_path)

    print("Extracting dataset...")
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(extract_path)

    print("Dataset downloaded and extracted successfully!")
    return extract_path


def load_movielens_data(data_path: str = "./data/ml-latest-small"):
    movies_df = pd.read_csv(f"{data_path}/movies.csv")
    ratings_df = pd.read_csv(f"{data_path}/ratings.csv")

    return movies_df, ratings_df


def extract_year_from_title(title: str) -> tuple[str, int | None]:
    match = re.search(r'\((\d{4})\)$', title)
    if match:
        year = int(match.group(1))
        clean_title = title[:match.start()].strip()
        return clean_title, year
    return title, None


def preprocess_movies(movies_df: pd.DataFrame) -> pd.DataFrame:
    movies_df = movies_df.copy()

    movies_df[['title', 'year']] = movies_df['title'].apply(
        lambda x: pd.Series(extract_year_from_title(x))
    )

    movies_df['genres'] = movies_df['genres'].replace('(no genres listed)', '')

    return movies_df


def preprocess_ratings(ratings_df: pd.DataFrame) -> pd.DataFrame:
    ratings_df = ratings_df.copy()

    ratings_df = ratings_df.rename(columns={
        'userId': 'user_id',
        'movieId': 'movie_id'
    })

    return ratings_df


def calculate_movie_statistics(ratings_df: pd.DataFrame) -> pd.DataFrame:
    stats = ratings_df.groupby('movie_id').agg({
        'rating': ['mean', 'count']
    }).reset_index()

    stats.columns = ['movie_id', 'avg_rating', 'rating_count']

    return stats


def prepare_data_for_training(
    movies_df: pd.DataFrame,
    ratings_df: pd.DataFrame
) -> tuple[pd.DataFrame, pd.DataFrame]:
    movies_processed = preprocess_movies(movies_df)
    ratings_processed = preprocess_ratings(ratings_df)

    movie_stats = calculate_movie_statistics(ratings_processed)

    movies_with_stats = movies_processed.merge(
        movie_stats,
        left_on='movieId',
        right_on='movie_id',
        how='left'
    )

    movies_with_stats['avg_rating'] = movies_with_stats['avg_rating'].fillna(0)
    movies_with_stats['rating_count'] = movies_with_stats['rating_count'].fillna(0)

    movies_with_stats = movies_with_stats.rename(columns={'movieId': 'id'})

    return movies_with_stats, ratings_processed
