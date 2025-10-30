import httpx
import os
from typing import Optional

TMDB_API_KEY = os.getenv("TMDB_API_KEY", "")
TMDB_BASE_URL = "https://api.themoviedb.org/3"
TMDB_IMAGE_BASE_URL = "https://image.tmdb.org/t/p"


async def search_movie_tmdb(title: str, year: Optional[int] = None) -> Optional[dict]:
    if not TMDB_API_KEY:
        return None
    
    try:
        async with httpx.AsyncClient() as client:
            params = {
                "api_key": TMDB_API_KEY,
                "query": title,
                "include_adult": False,
            }
            if year:
                params["year"] = year
            
            response = await client.get(
                f"{TMDB_BASE_URL}/search/movie",
                params=params,
                timeout=5.0
            )
            
            if response.status_code == 200:
                data = response.json()
                if data.get("results"):
                    movie = data["results"][0]
                    return {
                        "poster_url": f"{TMDB_IMAGE_BASE_URL}/w500{movie['poster_path']}" if movie.get("poster_path") else None,
                        "backdrop_url": f"{TMDB_IMAGE_BASE_URL}/w1280{movie['backdrop_path']}" if movie.get("backdrop_path") else None,
                        "overview": movie.get("overview"),
                    }
    except Exception as e:
        print(f"Error fetching TMDb data for {title}: {e}")
    
    return None


def get_placeholder_poster(title: str) -> str:
    return f"https://ui-avatars.com/api/?name={title.replace(' ', '+')}&size=500&background=random&color=fff&bold=true&format=svg"

