#!/bin/bash

# Stock Trading WebUI - Development Server Launcher
# Starts both backend (FastAPI) and frontend (Vite) servers in parallel

set -e

echo "🚀 Stock Trading WebUI - Development Servers"
echo "============================================="
echo ""

# Function to cleanup background processes on exit
cleanup() {
    echo ""
    echo "🛑 Shutting down servers..."
    pkill -P $$ || true
    exit 0
}

trap cleanup SIGINT SIGTERM

# Check if dependencies are installed
if [ ! -d "backend/.venv" ] && [ ! -d "backend/venv" ]; then
    echo "❌ Backend dependencies not installed. Run ./setup.sh first."
    exit 1
fi

if [ ! -d "frontend/node_modules" ]; then
    echo "❌ Frontend dependencies not installed. Run ./setup.sh first."
    exit 1
fi

# Start backend
echo "🔧 Starting backend server (FastAPI)..."
cd backend
poetry run uvicorn src.main:app --reload --host 0.0.0.0 --port 8000 &
BACKEND_PID=$!
cd ..

# Wait a moment for backend to start
sleep 2

# Start frontend
echo "🎨 Starting frontend server (Vite)..."
cd frontend
npm run dev &
FRONTEND_PID=$!
cd ..

echo ""
echo "============================================="
echo "✨ Development servers are running!"
echo "============================================="
echo ""
echo "Frontend: http://localhost:5173"
echo "Backend:  http://localhost:8000"
echo "API Docs: http://localhost:8000/docs"
echo ""
echo "Press Ctrl+C to stop both servers"
echo ""

# Wait for both processes
wait $BACKEND_PID $FRONTEND_PID
