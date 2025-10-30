#!/bin/bash

echo "🎬 Setting up Movie Recommender System..."

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    echo "Node.js is not installed. Please install Node.js 18+ first."
    exit 1
fi

# Check if Python is installed
if ! command -v python &> /dev/null && ! command -v python3 &> /dev/null; then
    echo "Python is not installed. Please install Python 3.11+ first."
    exit 1
fi

echo "Prerequisites check passed"

# Install root dependencies
echo "📦 Installing root dependencies..."
npm install

# Install frontend dependencies
echo "📦 Installing frontend dependencies..."
cd apps/web
npm install
cd ../..

# Install backend dependencies
echo "📦 Installing backend dependencies..."
if command -v python3 &> /dev/null; then
    python3 -m pip install -r packages/model/requirements.txt
else
    python -m pip install -r packages/model/requirements.txt
fi

# Create environment files
echo "Creating environment files..."
if [ ! -f apps/web/.env ]; then
    cp apps/web/.env.example apps/web/.env
    echo "Created apps/web/.env"
fi

if [ ! -f apps/api/.env ]; then
    cp apps/api/.env.example apps/api/.env
    echo "Created apps/api/.env"
fi

# Create necessary directories
echo "Creating necessary directories..."
mkdir -p apps/api/app/model_storage
mkdir -p data

echo ""
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Start the development servers:"
echo "   npm run dev"
echo ""
echo "2. Load the MovieLens dataset:"
echo "   curl -X POST http://localhost:8000/api/admin/load-data"
echo ""
echo "3. Train the ML model:"
echo "   curl -X POST http://localhost:8000/api/admin/train-model"
echo ""
echo "4. Open http://localhost:5173 in your browser"
echo ""

