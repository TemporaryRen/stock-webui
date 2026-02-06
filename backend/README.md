# Stock Trading WebUI - Backend

FastAPI backend for quantitative trading platform with SQLite database and async SQLAlchemy.

## Tech Stack

- **Python**: 3.10+
- **Framework**: FastAPI
- **Database**: SQLite with async SQLAlchemy
- **Migrations**: Alembic
- **Dependency Management**: Poetry
- **Testing**: pytest with async support

## Quick Start

### Prerequisites

- Python 3.10 or higher
- Poetry (install via `curl -sSL https://install.python-poetry.org | python3 -`)

### Installation

```bash
# Install dependencies
poetry install

# Activate virtual environment
poetry shell

# Copy environment template
cp .env.example .env

# Initialize database
poetry run alembic upgrade head

# Start development server
poetry run uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at:
- **API**: http://localhost:8000
- **Interactive Docs**: http://localhost:8000/docs
- **OpenAPI Spec**: http://localhost:8000/openapi.json

## Project Structure

```
backend/
├── src/
│   ├── __init__.py
│   ├── main.py              # FastAPI application entry point
│   ├── config.py            # Environment configuration
│   ├── database.py          # SQLAlchemy setup
│   ├── logging_config.py    # Structured logging
│   ├── api/
│   │   ├── __init__.py
│   │   ├── middleware.py    # Error handling middleware
│   │   └── v1/              # API version 1
│   │       ├── __init__.py
│   │       ├── router.py    # Main router
│   │       └── health.py    # Health check endpoint
│   ├── models/              # SQLAlchemy ORM models
│   ├── schemas/             # Pydantic models
│   ├── services/            # Business logic
│   └── utils/               # Utilities
├── alembic/                 # Database migrations
├── tests/
│   ├── unit/                # Unit tests
│   ├── integration/         # Integration tests
│   └── contract/            # API contract tests
├── pyproject.toml           # Poetry dependencies
└── .env.example             # Environment template
```

## Development

### Run Tests

```bash
# Run all tests
poetry run pytest

# Run with coverage
poetry run pytest --cov=src

# Run specific test file
poetry run pytest tests/contract/test_health.py
```

### Code Quality

```bash
# Linting (target: 9.0/10)
poetry run pylint src/

# Type checking
poetry run mypy src/

# Format code
poetry run black src/
poetry run isort src/
```

### Database Migrations

```bash
# Create new migration
poetry run alembic revision --autogenerate -m "description"

# Apply migrations
poetry run alembic upgrade head

# Rollback migration
poetry run alembic downgrade -1

# View migration history
poetry run alembic history
```

## Environment Variables

See `.env.example` for all available configuration options:

- `APP_NAME`: Application name
- `DEBUG`: Debug mode (true/false)
- `DATABASE_URL`: SQLite connection string
- `LOG_LEVEL`: Logging level (DEBUG, INFO, WARNING, ERROR)
- `CORS_ORIGINS`: Allowed CORS origins (JSON array)

## API Documentation

Once the server is running, visit:
- Interactive Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Troubleshooting

### Port Already in Use

```bash
# Find process using port 8000
lsof -ti:8000

# Kill process
kill -9 $(lsof -ti:8000)
```

### Database Locked

```bash
# Kill any running uvicorn processes
pkill -f uvicorn

# Restart server
poetry run uvicorn src.main:app --reload
```

## Contributing

See the main project README for contribution guidelines.

## License

See LICENSE file in the project root.
