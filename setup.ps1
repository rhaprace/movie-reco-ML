Write-Host "🎬 Setting up Movie Recommender System..." -ForegroundColor Cyan

# Check if Node.js is installed
if (-not (Get-Command node -ErrorAction SilentlyContinue)) {
    Write-Host "Node.js is not installed. Please install Node.js 18+ first." -ForegroundColor Red
    exit 1
}

# Check if Python is installed
if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
    Write-Host "Python is not installed. Please install Python 3.11+ first." -ForegroundColor Red
    exit 1
}

Write-Host "Prerequisites check passed" -ForegroundColor Green

# Install root dependencies
Write-Host "Installing root dependencies..." -ForegroundColor Yellow
npm install

# Install frontend dependencies
Write-Host "Installing frontend dependencies..." -ForegroundColor Yellow
Set-Location apps/web
npm install
Set-Location ../..

# Install backend dependencies
Write-Host "Installing backend dependencies..." -ForegroundColor Yellow
python -m pip install -r packages/model/requirements.txt

# Create environment files
Write-Host "Creating environment files..." -ForegroundColor Yellow
if (-not (Test-Path apps/web/.env)) {
    Copy-Item apps/web/.env.example apps/web/.env
    Write-Host "Created apps/web/.env" -ForegroundColor Green
}

if (-not (Test-Path apps/api/.env)) {
    Copy-Item apps/api/.env.example apps/api/.env
    Write-Host "Created apps/api/.env" -ForegroundColor Green
}

# Create necessary directories
Write-Host "Creating necessary directories..." -ForegroundColor Yellow
New-Item -ItemType Directory -Force -Path apps/api/app/model_storage | Out-Null
New-Item -ItemType Directory -Force -Path data | Out-Null

Write-Host ""
Write-Host "Setup complete!" -ForegroundColor Green
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Cyan
Write-Host "1. Start the development servers:"
Write-Host "   npm run dev"
Write-Host ""
Write-Host "2. Load the MovieLens dataset:"
Write-Host "   Invoke-WebRequest -Method POST -Uri http://localhost:8000/api/admin/load-data"
Write-Host ""
Write-Host "3. Train the ML model:"
Write-Host "   Invoke-WebRequest -Method POST -Uri http://localhost:8000/api/admin/train-model"
Write-Host ""
Write-Host "4. Open http://localhost:5173 in your browser"
Write-Host ""

