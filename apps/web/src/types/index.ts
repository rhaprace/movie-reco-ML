export interface Movie {
  id: number;
  title: string;
  genres: string;
  year: number | null;
  overview: string | null;
  poster_url: string | null;
  backdrop_url: string | null;
  avg_rating: number;
  rating_count: number;
}

export interface MovieRecommendation extends Movie {
  recommendation_score: number;
}

export interface Rating {
  id: number;
  user_id: number;
  movie_id: number;
  rating: number;
  timestamp: string;
}

export interface User {
  id: number;
  username: string;
  created_at: string;
}

