# 🚀 Quick Start Guide

Get your Movie Recommender System up and running in minutes!

## Prerequisites

- **Node.js** 18 or higher ([Download](https://nodejs.org/))
- **Python** 3.11 or higher ([Download](https://www.python.org/))
- **Git** ([Download](https://git-scm.com/))

## Installation

### Option 1: Automated Setup (Recommended)

**On Windows (PowerShell):**
```powershell
.\setup.ps1
```

**On macOS/Linux:**
```bash
chmod +x setup.sh
./setup.sh
```

### Option 2: Manual Setup

1. **Install dependencies:**
```bash
# Root dependencies
npm install

# Frontend dependencies
cd apps/web
npm install
cd ../..

# Backend dependencies
pip install -r packages/model/requirements.txt
```

2. **Create environment files:**
```bash
# Frontend
cp apps/web/.env.example apps/web/.env

# Backend
cp apps/api/.env.example apps/api/.env
```

3. **Create directories:**
```bash
mkdir -p apps/api/app/model_storage
mkdir -p data
```

## Running the Application

### Start Development Servers

```bash
npm run dev
```

This starts:
- **Frontend**: http://localhost:5173
- **Backend**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

### Initialize the System

**1. Load MovieLens Dataset** (takes 1-2 minutes)
```bash
curl -X POST http://localhost:8000/api/admin/load-data
```

**2. Train ML Model** (takes 2-3 minutes)
```bash
curl -X POST http://localhost:8000/api/admin/train-model
```

**3. Verify Setup**
```bash
curl http://localhost:8000/api/admin/stats
```

You should see:
```json
{
  "movies": 9742,
  "ratings": 100836,
  "users": 610
}
```

## Using the Application

1. **Open your browser** to http://localhost:5173

2. **Browse movies** - See popular movies and search by title

3. **Get recommendations** - View personalized recommendations for user ID 1

4. **Explore similar movies** - Click on any movie to see similar titles

## Testing the API

### Get Popular Movies
```bash
curl http://localhost:8000/api/recommendations/popular?limit=5
```

### Get User Recommendations
```bash
curl http://localhost:8000/api/recommendations/user/1?limit=10
```

### Search Movies
```bash
curl "http://localhost:8000/api/movies/?search=matrix&limit=5"
```

### Add a Rating
```bash
curl -X POST http://localhost:8000/api/ratings/ \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1, "movie_id": 1, "rating": 4.5}'
```

## Troubleshooting

### Port Already in Use

**Frontend (5173):**
```bash
# Change port in apps/web/vite.config.ts
server: {
  port: 3000  // or any other port
}
```

**Backend (8000):**
```bash
# In apps/api/main.py
uvicorn.run("main:app", host="0.0.0.0", port=8001)
```

### Python Module Not Found

```bash
# Make sure you're in the project root
pip install -r packages/model/requirements.txt

# Or use pip3
pip3 install -r packages/model/requirements.txt
```

### Database Errors

```bash
# Delete and recreate database
rm movie_recommender.db
curl -X POST http://localhost:8000/api/admin/load-data
curl -X POST http://localhost:8000/api/admin/train-model
```

### CORS Errors

Make sure your backend is running and the CORS origins in `apps/api/app/config.py` include your frontend URL.

## Next Steps

- Explore the API documentation at http://localhost:8000/docs
- Customize the UI in `apps/web/src/`
- Modify ML models in `packages/model/`
- Add new features following the CleanCode.txt principles
- Deploy to production (see README.md)

## Need Help?

- Check the full [README.md](README.md) for detailed documentation
- Review [CleanCode.txt](CleanCode.txt) for coding standards
- Open an issue on GitHub

Happy coding! 🎬✨

