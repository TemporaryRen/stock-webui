#!/bin/bash

# Stock Trading WebUI - Setup Script
# Installs all dependencies for backend and frontend

set -e

echo "🚀 Stock Trading WebUI - Setup"
echo "================================"
echo ""

# Check Python version
echo "📋 Checking Python version..."
PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}' | cut -d. -f1,2)
REQUIRED_VERSION="3.10"

if [ "$(printf '%s\n' "$REQUIRED_VERSION" "$PYTHON_VERSION" | sort -V | head -n1)" != "$REQUIRED_VERSION" ]; then
    echo "❌ Error: Python $REQUIRED_VERSION or higher is required (found $PYTHON_VERSION)"
    exit 1
fi
echo "✅ Python $PYTHON_VERSION found"
echo ""

# Check Node.js version
echo "📋 Checking Node.js version..."
NODE_VERSION=$(node --version 2>&1 | cut -d'v' -f2 | cut -d. -f1)
REQUIRED_NODE_VERSION="18"

if [ "$NODE_VERSION" -lt "$REQUIRED_NODE_VERSION" ]; then
    echo "❌ Error: Node.js $REQUIRED_NODE_VERSION or higher is required (found v$NODE_VERSION)"
    exit 1
fi
echo "✅ Node.js v$NODE_VERSION found"
echo ""

# Check Poetry
echo "📋 Checking Poetry..."
if ! command -v poetry &> /dev/null; then
    echo "❌ Error: Poetry is not installed"
    echo "Install Poetry: curl -sSL https://install.python-poetry.org | python3 -"
    exit 1
fi
echo "✅ Poetry found"
echo ""

# Backend setup
echo "🔧 Setting up backend..."
cd backend

# Install Python dependencies
echo "Installing Python dependencies with Poetry..."
poetry install

# Create .env if it doesn't exist
if [ ! -f .env ]; then
    echo "Creating .env from .env.example..."
    cp .env.example .env
fi

# Create data directory for database
mkdir -p data

# Initialize database
echo "Initializing database with Alembic..."
poetry run alembic upgrade head || echo "⚠️  Database initialization skipped (migrations will be created later)"

cd ..
echo "✅ Backend setup complete"
echo ""

# Frontend setup
echo "🎨 Setting up frontend..."
cd frontend

# Install Node.js dependencies
echo "Installing Node.js dependencies with npm..."
npm install

# Create .env if it doesn't exist
if [ ! -f .env ]; then
    echo "Creating .env from .env.example..."
    cp .env.example .env
fi

cd ..
echo "✅ Frontend setup complete"
echo ""

# Summary
echo "================================"
echo "✨ Setup Complete!"
echo "================================"
echo ""
echo "Next steps:"
echo "  1. Start development servers: ./dev.sh"
echo "  2. Access frontend: http://localhost:5173"
echo "  3. Access backend: http://localhost:8000"
echo "  4. View API docs: http://localhost:8000/docs"
echo ""
echo "For more information, see README.md or specs/001-project-initialization/quickstart.md"
