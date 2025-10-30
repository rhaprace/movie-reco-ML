import numpy as np
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import TfidfVectorizer
from typing import List, Tuple
import joblib
from pathlib import Path


class ContentBasedRecommender:

    def __init__(self):
        self.tfidf_vectorizer = TfidfVectorizer(stop_words='english')
        self.tfidf_matrix = None
        self.movie_indices = None

    def fit(self, movies_df: pd.DataFrame):
        movies_df['combined_features'] = movies_df['genres'].fillna('')

        self.tfidf_matrix = self.tfidf_vectorizer.fit_transform(
            movies_df['combined_features']
        )
        self.movie_indices = pd.Series(
            movies_df.index,
            index=movies_df['id']
        ).to_dict()

    def get_similar_movies(
        self,
        movie_id: int,
        top_n: int = 10
    ) -> List[Tuple[int, float]]:
        if movie_id not in self.movie_indices:
            return []

        idx = self.movie_indices[movie_id]

        similarity_scores = cosine_similarity(
            self.tfidf_matrix[idx:idx+1],
            self.tfidf_matrix
        ).flatten()

        similar_indices = similarity_scores.argsort()[::-1][1:top_n+1]

        return [
            (int(list(self.movie_indices.keys())[i]), float(similarity_scores[i]))
            for i in similar_indices
        ]

    def save(self, path: str):
        Path(path).mkdir(parents=True, exist_ok=True)
        joblib.dump(self.tfidf_vectorizer, f"{path}/tfidf_vectorizer.pkl")
        joblib.dump(self.tfidf_matrix, f"{path}/tfidf_matrix.pkl")
        joblib.dump(self.movie_indices, f"{path}/movie_indices.pkl")

    def load(self, path: str):
        self.tfidf_vectorizer = joblib.load(f"{path}/tfidf_vectorizer.pkl")
        self.tfidf_matrix = joblib.load(f"{path}/tfidf_matrix.pkl")
        self.movie_indices = joblib.load(f"{path}/movie_indices.pkl")


class CollaborativeFilteringRecommender:

    def __init__(self):
        self.user_similarity_matrix = None
        self.ratings_matrix = None
        self.user_ids = None
        self.movie_ids = None

    def fit(self, ratings_df: pd.DataFrame):
        self.ratings_matrix = ratings_df.pivot_table(
            index='user_id',
            columns='movie_id',
            values='rating',
            fill_value=0
        )

        self.user_ids = self.ratings_matrix.index.tolist()
        self.movie_ids = self.ratings_matrix.columns.tolist()

        self.user_similarity_matrix = cosine_similarity(self.ratings_matrix)

    def get_recommendations_for_user(
        self,
        user_id: int,
        top_n: int = 10
    ) -> List[Tuple[int, float]]:
        if user_id not in self.user_ids:
            return []

        user_idx = self.user_ids.index(user_id)

        similar_users = self.user_similarity_matrix[user_idx]

        weighted_ratings = np.dot(
            similar_users,
            self.ratings_matrix.values
        )

        user_ratings = self.ratings_matrix.iloc[user_idx].values
        unrated_movies = np.where(user_ratings == 0)[0]

        recommendations = [
            (self.movie_ids[i], float(weighted_ratings[i]))
            for i in unrated_movies
        ]

        recommendations.sort(key=lambda x: x[1], reverse=True)

        return recommendations[:top_n]

    def save(self, path: str):
        Path(path).mkdir(parents=True, exist_ok=True)
        joblib.dump(self.user_similarity_matrix, f"{path}/user_similarity.pkl")
        joblib.dump(self.ratings_matrix, f"{path}/ratings_matrix.pkl")
        joblib.dump(self.user_ids, f"{path}/user_ids.pkl")
        joblib.dump(self.movie_ids, f"{path}/movie_ids.pkl")

    def load(self, path: str):
        self.user_similarity_matrix = joblib.load(f"{path}/user_similarity.pkl")
        self.ratings_matrix = joblib.load(f"{path}/ratings_matrix.pkl")
        self.user_ids = joblib.load(f"{path}/user_ids.pkl")
        self.movie_ids = joblib.load(f"{path}/movie_ids.pkl")


class HybridRecommender:

    def __init__(self, content_weight: float = 0.5):
        self.content_based = ContentBasedRecommender()
        self.collaborative = CollaborativeFilteringRecommender()
        self.content_weight = content_weight

    def fit(self, movies_df: pd.DataFrame, ratings_df: pd.DataFrame):
        self.content_based.fit(movies_df)
        self.collaborative.fit(ratings_df)

    def get_recommendations(
        self,
        user_id: int,
        top_n: int = 10
    ) -> List[Tuple[int, float]]:
        collab_recs = dict(
            self.collaborative.get_recommendations_for_user(user_id, top_n * 2)
        )

        if not collab_recs:
            return []

        hybrid_scores = {}

        for movie_id, collab_score in collab_recs.items():
            content_recs = dict(
                self.content_based.get_similar_movies(movie_id, 5)
            )

            content_score = content_recs.get(movie_id, 0)

            hybrid_score = (
                self.content_weight * content_score +
                (1 - self.content_weight) * collab_score
            )

            hybrid_scores[movie_id] = hybrid_score

        sorted_recs = sorted(
            hybrid_scores.items(),
            key=lambda x: x[1],
            reverse=True
        )

        return sorted_recs[:top_n]

    def save(self, path: str):
        self.content_based.save(f"{path}/content")
        self.collaborative.save(f"{path}/collaborative")

    def load(self, path: str):
        self.content_based.load(f"{path}/content")
        self.collaborative.load(f"{path}/collaborative")
