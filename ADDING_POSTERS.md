# Adding Movie Posters

Your Movie Recommender now supports movie posters! Here's how to add them:

## Quick Start (Using Placeholders)

The system automatically generates placeholder posters for all movies. **No setup required!**

The placeholders use the movie title to create colorful avatar-style images.

## Option 1: Use TMDb API (Recommended - Real Posters)

Get real movie posters from The Movie Database (TMDb):

### Step 1: Get a Free TMDb API Key

1. Go to https://www.themoviedb.org/signup
2. Create a free account
3. Go to https://www.themoviedb.org/settings/api
4. Request an API key (choose "Developer" option)
5. Fill out the form (you can use "Personal/Educational" for purpose)
6. Copy your API key

### Step 2: Add API Key to Environment

Create or edit `apps/api/.env`:

```bash
TMDB_API_KEY=your_api_key_here
```

### Step 3: Fetch Posters

Restart your server, then run:

```powershell
# Fetch posters for 100 movies
Invoke-RestMethod -Method POST -Uri "http://127.0.0.1:8000/api/admin/fetch-posters?limit=100"

# Or fetch all movies (may take a while)
Invoke-RestMethod -Method POST -Uri "http://127.0.0.1:8000/api/admin/fetch-posters?limit=9742"
```

This runs in the background. Check progress in the terminal logs.

### Step 4: Verify

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/admin/stats"
```

You should see `movies_with_posters` increasing.

## Option 2: Keep Using Placeholders

If you don't want to set up TMDb:

- The system automatically generates placeholder posters
- They're colorful, unique per movie, and look decent
- No setup required!

## What You Get

With posters enabled, each movie card shows:

- **Movie Poster** - Full poster image (2:3 aspect ratio)
- **Rating Badge** - Overlaid on the poster bottom
- **Match Percentage** - For recommendations (top-right corner)
- **Hover Effect** - Poster zooms slightly on hover
- **Fallback** - If poster fails to load, shows placeholder

## Poster Features

- **Lazy Loading** - Images load as you scroll
- **Error Handling** - Automatic fallback to placeholders
- **Responsive** - Posters scale perfectly on all screen sizes
- **Performance** - Optimized image sizes from TMDb

## Troubleshooting

### Posters not showing?

1. Check that the backend restarted after adding `TMDB_API_KEY`
2. Verify the API key is correct
3. Check terminal logs for errors
4. Try fetching a small batch first (limit=10)

### Rate Limiting?

TMDb has rate limits. If you hit them:
- Fetch in smaller batches (limit=100)
- Wait a few minutes between batches
- The free tier allows 40 requests per 10 seconds

### Want to re-fetch posters?

Currently, the endpoint only fetches for movies without posters. To re-fetch:

1. Delete the database: `movie_recommender.db`
2. Reload data: `POST /api/admin/load-data`
3. Train model: `POST /api/admin/train-model`
4. Fetch posters: `POST /api/admin/fetch-posters`

## Technical Details

- Posters stored in database as URLs
- TMDb provides multiple sizes (using w500 for posters, w1280 for backdrops)
- Placeholder service: UI Avatars (https://ui-avatars.com)
- Images cached by browser automatically

Enjoy your movie posters! 🎬🖼️

