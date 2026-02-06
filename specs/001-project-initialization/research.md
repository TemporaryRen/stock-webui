# Research: Project Initialization Best Practices

**Feature**: Stock Trading Web Application - Project Initialization
**Date**: 2026-02-06
**Status**: Complete

## Executive Summary

This research document covers best practices and technical decisions for initializing a full-stack quantitative trading web application. The stack includes Python 3.10+/FastAPI backend, React/Vite/TypeScript frontend, SQLite database, and comprehensive tooling for code quality, testing, and development experience.

Key findings prioritize:
- Modern Python dependency management with Poetry
- Async-first FastAPI architecture with structured logging
- Type-safe frontend with React + TypeScript + Vite
- Component-driven UI with shadcn/ui and dark mode support
- Rigorous linting and type checking to ensure code quality

---

## 1. Poetry Setup & Configuration

### 1.1 Decision: Poetry for Dependency Management

**Decision**: Use Poetry 1.7+ as the Python dependency manager with strict version constraints and dependency groups.

**Rationale**:
- **Deterministic Builds**: Poetry.lock ensures reproducible installations across environments
- **Modern Resolver**: Handles complex dependency graphs better than pip + requirements.txt
- **Integrated Virtual Environments**: Automatic venv creation and management
- **Project Metadata**: Single source of truth in pyproject.toml (PEP 518)
- **Dependency Groups**: Native support for separating dev, test, and production dependencies
- **Version Management**: Semantic versioning support with flexible constraints

**Alternatives Considered**:
1. **pip + requirements.txt**: Rejected due to lack of deterministic locking, manual venv management, and fragmented configuration files (requirements.txt, setup.py, setup.cfg)
2. **Pipenv**: Rejected due to slower performance, known resolver issues, and declining community adoption
3. **PDM**: Considered but rejected due to smaller ecosystem and less mature tooling compared to Poetry
4. **Conda**: Rejected as overkill for pure Python project; better suited for scientific computing with C/C++ dependencies

**Implementation Notes**:

#### pyproject.toml Structure for FastAPI Projects

```toml
[tool.poetry]
name = "stock-webui-backend"
version = "0.1.0"
description = "Quantitative trading platform backend API"
authors = ["Your Name <your.email@example.com>"]
readme = "README.md"
packages = [{include = "src"}]

[tool.poetry.dependencies]
python = "^3.10"
fastapi = "^0.109.0"
uvicorn = {extras = ["standard"], version = "^0.27.0"}
sqlalchemy = "^2.0.25"
alembic = "^1.13.1"
pydantic = "^2.5.3"
pydantic-settings = "^2.1.0"
structlog = "^24.1.0"
aiosqlite = "^0.19.0"
python-dotenv = "^1.0.0"

[tool.poetry.group.dev.dependencies]
pylint = "^3.0.3"
mypy = "^1.8.0"
black = "^24.1.0"
isort = "^5.13.2"
pre-commit = "^3.6.0"

[tool.poetry.group.test.dependencies]
pytest = "^7.4.4"
pytest-asyncio = "^0.23.3"
pytest-cov = "^4.1.0"
httpx = "^0.26.0"
faker = "^22.0.0"

[build-system]
requires = ["poetry-core"]
build-backend = "poetry.core.masonry.api"
```

#### Best Practices

1. **Version Constraints**:
   - Use caret (`^`) for libraries: `^2.0.0` allows `>=2.0.0 <3.0.0`
   - Use tilde (`~`) for tighter constraints: `~2.0.0` allows `>=2.0.0 <2.1.0`
   - Pin exact versions for critical security packages: `cryptography = "41.0.7"`

2. **Dependency Groups**:
   - `dependencies`: Production runtime requirements only
   - `group.dev`: Development tools (linters, formatters, type checkers)
   - `group.test`: Testing frameworks and utilities
   - Install all groups: `poetry install`
   - Install production only: `poetry install --only main`

3. **Python Version Constraints**:
   - Minimum version: `python = "^3.10"` (required by spec)
   - For library development: `python = ">=3.10,<4.0"` for broader compatibility
   - For application: `python = "^3.10"` is sufficient

4. **Extras for Optional Dependencies**:
   ```toml
   uvicorn = {extras = ["standard"], version = "^0.27.0"}
   ```
   This includes watchfiles, websockets, and httptools for better performance.

5. **Poetry Commands**:
   ```bash
   poetry install              # Install all dependencies
   poetry add fastapi          # Add production dependency
   poetry add --group dev black  # Add dev dependency
   poetry update               # Update dependencies within constraints
   poetry show --tree          # View dependency tree
   poetry export -f requirements.txt --output requirements.txt  # Export for Docker
   ```

---

## 2. FastAPI Project Structure

### 2.1 Decision: Layered Architecture with API Router Pattern

**Decision**: Use a layered architecture separating concerns into API routes, business logic (future), database access, and configuration layers.

**Rationale**:
- **Scalability**: Easy to add new features without affecting existing code
- **Testability**: Each layer can be tested independently with mocked dependencies
- **Maintainability**: Clear separation of concerns makes codebase navigation intuitive
- **Team Collaboration**: Multiple developers can work on different layers simultaneously
- **FastAPI Alignment**: Matches FastAPI's recommended patterns with APIRouter

**Alternatives Considered**:
1. **Flat Structure**: Single file or flat module - rejected as unmaintainable beyond trivial apps
2. **Domain-Driven Design (DDD)**: Full DDD with bounded contexts - rejected as overengineered for initial phase; can evolve toward this later
3. **Feature-Based Structure**: Organize by feature rather than layer - considered but deferred; layered is simpler for initial setup

**Implementation Notes**:

#### Recommended Directory Layout

```
backend/
├── src/
│   ├── __init__.py
│   ├── main.py              # Application factory and startup
│   ├── config.py            # Settings management
│   ├── database.py          # Database session and connection
│   ├── logging_config.py    # Structured logging setup
│   │
│   ├── api/                 # API layer
│   │   ├── __init__.py
│   │   ├── dependencies.py  # Reusable dependencies (DB sessions, auth)
│   │   ├── middleware.py    # Custom middleware (error handling, logging)
│   │   └── v1/              # API version 1
│   │       ├── __init__.py
│   │       ├── router.py    # Main v1 router aggregation
│   │       ├── health.py    # Health check endpoints
│   │       └── [future features]/
│   │
│   ├── models/              # SQLAlchemy ORM models
│   │   ├── __init__.py
│   │   └── base.py          # Base model class
│   │
│   ├── schemas/             # Pydantic models (request/response)
│   │   ├── __init__.py
│   │   └── health.py        # Health check schemas
│   │
│   ├── services/            # Business logic layer (future)
│   │   └── __init__.py
│   │
│   └── utils/               # Shared utilities
│       ├── __init__.py
│       └── datetime.py      # Date/time helpers
│
├── alembic/                 # Database migrations
│   ├── versions/
│   ├── env.py
│   └── script.py.mako
│
├── tests/
│   ├── conftest.py          # Pytest configuration and fixtures
│   ├── contract/            # API contract tests
│   ├── integration/         # Integration tests
│   └── unit/                # Unit tests
│
├── pyproject.toml
├── poetry.lock
├── .env.example
├── .pylintrc
└── mypy.ini
```

#### Key Files

**main.py - Application Factory Pattern**:
```python
"""FastAPI application initialization."""

from contextlib import asynccontextmanager
from typing import AsyncIterator

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .api.middleware import error_handling_middleware
from .api.v1.router import api_router
from .config import settings
from .database import init_db
from .logging_config import setup_logging


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    """
    Application lifespan manager.

    Handles startup and shutdown events.
    """
    # Startup
    setup_logging()
    await init_db()
    yield
    # Shutdown - cleanup resources if needed


def create_app() -> FastAPI:
    """
    Create and configure FastAPI application.

    Returns:
        FastAPI: Configured application instance.
    """
    app = FastAPI(
        title=settings.PROJECT_NAME,
        version="0.1.0",
        docs_url="/docs",
        redoc_url="/redoc",
        openapi_url="/openapi.json",
        lifespan=lifespan,
    )

    # Middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.ALLOWED_ORIGINS,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    app.middleware("http")(error_handling_middleware)

    # Routers
    app.include_router(api_router, prefix="/api/v1")

    return app


app = create_app()
```

**config.py - Environment Configuration**:
```python
"""Application configuration management."""

from typing import List

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Application settings loaded from environment variables.

    Attributes:
        PROJECT_NAME: Application name for documentation.
        DATABASE_URL: SQLite database connection string.
        LOG_LEVEL: Logging level (DEBUG, INFO, WARNING, ERROR).
        ALLOWED_ORIGINS: CORS allowed origins list.
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
    )

    # Application
    PROJECT_NAME: str = "Stock Trading API"
    DEBUG: bool = False

    # Database
    DATABASE_URL: str = "sqlite+aiosqlite:///./data/trading.db"

    # Logging
    LOG_LEVEL: str = "INFO"

    # CORS
    ALLOWED_ORIGINS: List[str] = ["http://localhost:5173"]


settings = Settings()
```

### 2.2 Configuration Management Patterns

**Decision**: Use pydantic-settings with .env files for environment-based configuration.

**Rationale**:
- **Type Safety**: Pydantic validates and coerces environment variables
- **Environment Isolation**: Separate .env files for dev/test/prod
- **12-Factor App Compliance**: Configuration via environment variables
- **IDE Support**: Type hints provide autocomplete for settings
- **Validation**: Automatic validation with clear error messages

**Alternatives Considered**:
1. **python-decouple**: Simpler but lacks type validation
2. **dynaconf**: Feature-rich but adds complexity; overkill for this scale
3. **Hardcoded Config Classes**: Rejected due to inflexibility and security risks

**Implementation Notes**:

```bash
# .env.example - Template for developers
PROJECT_NAME="Stock Trading API"
DEBUG=True
DATABASE_URL="sqlite+aiosqlite:///./data/trading.db"
LOG_LEVEL="DEBUG"
ALLOWED_ORIGINS=["http://localhost:5173"]
```

### 2.3 SQLAlchemy Async vs Sync for SQLite

**Decision**: Use SQLAlchemy 2.0 with async support (aiosqlite driver) for future-proof architecture.

**Rationale**:
- **FastAPI Compatibility**: FastAPI is async-native; async DB access prevents blocking
- **Scalability**: Easy migration to PostgreSQL async driver later
- **Performance**: Non-blocking I/O allows handling multiple requests concurrently
- **Modern Best Practice**: SQLAlchemy 2.0 recommends async for new projects
- **WebSocket Support**: Future real-time features will require async patterns

**Alternatives Considered**:
1. **Synchronous SQLAlchemy**: Simpler but blocks the event loop, reducing concurrency
2. **run_in_executor for Sync**: Workaround but adds complexity and overhead
3. **Pure aiosqlite**: Lower-level, loses ORM benefits

**Implementation Notes**:

```python
"""Database session and connection management."""

from typing import AsyncGenerator

from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.orm import declarative_base

from .config import settings

# SQLAlchemy 2.0 async engine
engine = create_async_engine(
    settings.DATABASE_URL,
    echo=settings.DEBUG,
    future=True,
)

# Session factory
AsyncSessionLocal = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,
)

# Base class for ORM models
Base = declarative_base()


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """
    Dependency that provides database session.

    Yields:
        AsyncSession: Database session for request.
    """
    async with AsyncSessionLocal() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise


async def init_db() -> None:
    """Initialize database tables."""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
```

**Key Considerations**:
- SQLite in async mode has limitations (no true concurrent writes), but this is acceptable for development
- For production scale, migration to PostgreSQL with asyncpg driver is straightforward
- All DB operations must use `await`: `await session.execute(query)`

---

## 3. Alembic Migration Setup

### 3.1 Decision: Alembic with Async Support and Empty Initial Schema

**Decision**: Configure Alembic for async SQLAlchemy with an initial empty migration establishing the migrations framework only.

**Rationale**:
- **Version Control for Schema**: All schema changes tracked in version control
- **Rollback Capability**: Every migration has an upgrade and downgrade path
- **Team Collaboration**: Prevents schema conflicts in multi-developer environments
- **Production Safety**: Tested migrations reduce deployment risk
- **Async Compatibility**: Alembic 1.13+ supports async engines natively

**Alternatives Considered**:
1. **Manual Schema Management**: Rejected due to lack of versioning and rollback
2. **SQLAlchemy create_all()**: Only for development; no migration history
3. **Django Migrations**: Not applicable outside Django framework

**Implementation Notes**:

#### Initial Configuration

```bash
# Initialize Alembic in backend directory
cd backend
poetry run alembic init alembic
```

**alembic.ini Configuration**:
```ini
[alembic]
# Path to migration scripts
script_location = alembic

# SQLAlchemy URL - can be overridden by env.py
sqlalchemy.url = sqlite+aiosqlite:///./data/trading.db

# Template used for migration files
file_template = %%(year)d%%(month).2d%%(day).2d_%%(hour).2d%%(minute).2d_%%(rev)s_%%(slug)s

# Logging configuration
[loggers]
keys = root,sqlalchemy,alembic

[handlers]
keys = console

[formatters]
keys = generic

[logger_root]
level = WARN
handlers = console

[logger_sqlalchemy]
level = WARN
handlers =
qualname = sqlalchemy.engine

[logger_alembic]
level = INFO
handlers =
qualname = alembic

[handler_console]
class = StreamHandler
args = (sys.stderr,)
level = NOTSET
formatter = generic

[formatter_generic]
format = %(levelname)-5.5s [%(name)s] %(message)s
```

**alembic/env.py - Async Configuration**:
```python
"""Alembic environment configuration for async SQLAlchemy."""

import asyncio
from logging.config import fileConfig

from sqlalchemy import pool
from sqlalchemy.engine import Connection
from sqlalchemy.ext.asyncio import async_engine_from_config

from alembic import context
from src.config import settings
from src.models.base import Base

# Alembic Config object
config = context.config

# Override sqlalchemy.url from settings
config.set_main_option("sqlalchemy.url", settings.DATABASE_URL)

# Interpret the config file for Python logging
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Target metadata for autogenerate
target_metadata = Base.metadata


def run_migrations_offline() -> None:
    """
    Run migrations in 'offline' mode.

    This configures the context with just a URL and not an Engine,
    though an Engine is acceptable here as well. By skipping Engine
    creation we don't even need a DBAPI to be available.
    """
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        compare_type=True,
    )

    with context.begin_transaction():
        context.run_migrations()


def do_run_migrations(connection: Connection) -> None:
    """Run migrations with provided connection."""
    context.configure(
        connection=connection,
        target_metadata=target_metadata,
        compare_type=True,
    )

    with context.begin_transaction():
        context.run_migrations()


async def run_async_migrations() -> None:
    """Run migrations in 'online' mode with async engine."""
    connectable = async_engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    async with connectable.connect() as connection:
        await connection.run_sync(do_run_migrations)

    await connectable.dispose()


def run_migrations_online() -> None:
    """Run migrations in 'online' mode."""
    asyncio.run(run_async_migrations())


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
```

### 3.2 Migration Naming Conventions

**Decision**: Use timestamp-based naming with descriptive slugs.

**Format**: `YYYYMMDD_HHMM_<revision>_<slug>.py`

**Examples**:
- `20260206_1430_a1b2c3d4e5f6_initial_empty_schema.py`
- `20260207_0915_b2c3d4e5f6g7_add_users_table.py`
- `20260210_1620_c3d4e5f6g7h8_add_trades_table.py`

**Rationale**:
- **Chronological Order**: Easy to understand migration sequence
- **Descriptive**: Slug indicates what the migration does
- **Conflict Prevention**: Timestamp reduces merge conflicts in team environments

**Implementation**:
```bash
# Create new migration with descriptive message
alembic revision -m "add_users_table"

# Autogenerate migration from model changes
alembic revision --autogenerate -m "add_users_table"

# Apply migrations
alembic upgrade head

# Rollback one migration
alembic downgrade -1

# View current migration status
alembic current

# View migration history
alembic history
```

### 3.3 Rollback Strategy Best Practices

**Decision**: Every migration must have both upgrade and downgrade functions with data preservation considerations.

**Principles**:
1. **Reversibility**: Every schema change must be reversible
2. **Data Safety**: Downgrade should preserve data when possible
3. **Testing**: Test both upgrade and downgrade paths before merging
4. **Documentation**: Comment complex migrations with rollback implications

**Implementation Notes**:

```python
"""
Add users table

Revision ID: b2c3d4e5f6g7
Revises: a1b2c3d4e5f6
Create Date: 2026-02-07 09:15:23.456789
"""

from alembic import op
import sqlalchemy as sa

# Revision identifiers
revision = 'b2c3d4e5f6g7'
down_revision = 'a1b2c3d4e5f6'
branch_labels = None
depends_on = None


def upgrade() -> None:
    """
    Add users table for authentication.

    Creates users table with email, hashed password, and timestamps.
    """
    op.create_table(
        'users',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('email', sa.String(255), nullable=False),
        sa.Column('hashed_password', sa.String(255), nullable=False),
        sa.Column('is_active', sa.Boolean(), default=True, nullable=False),
        sa.Column('created_at', sa.DateTime(), server_default=sa.func.now(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), server_default=sa.func.now(), onupdate=sa.func.now(), nullable=False),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('email'),
    )
    op.create_index('ix_users_email', 'users', ['email'])


def downgrade() -> None:
    """
    Remove users table.

    WARNING: This will permanently delete all user data.
    Ensure data backup exists before running this downgrade.
    """
    op.drop_index('ix_users_email', table_name='users')
    op.drop_table('users')
```

**Best Practices**:
- **Never delete data in downgrade without warning**: Add comments about data loss
- **Preserve data when adding constraints**: Use temporary columns or multi-step migrations
- **Test migrations**: Run upgrade, downgrade, and re-upgrade in test environment
- **Backup before production migrations**: Always backup production DB before applying migrations

---

## 4. Structured Logging (JSON)

### 4.1 Decision: structlog for Structured JSON Logging

**Decision**: Use structlog with JSON processor for machine-parseable logs.

**Rationale**:
- **Structured Output**: Logs as JSON objects, not plain text strings
- **Context Preservation**: Automatically includes request IDs, user context, etc.
- **Machine-Parseable**: Easy integration with log aggregation tools (ELK, Datadog, CloudWatch)
- **Performance**: Efficient structured logging with minimal overhead
- **FastAPI Integration**: Works seamlessly with FastAPI middleware
- **Development Experience**: Pretty console output for local development, JSON for production

**Alternatives Considered**:

| Library | Pros | Cons | Decision |
|---------|------|------|----------|
| **structlog** | Feature-rich, context binding, processors, pretty dev output | Slightly more complex setup | **SELECTED** |
| **python-json-logger** | Simple, minimal setup | Less flexible, no context binding | Rejected - less powerful |
| **loguru** | Beautiful API, easy setup | Less structured, harder to parse | Rejected - not JSON-native |
| **Standard logging + JSON** | Built-in, no dependencies | Manual setup, no context binding | Rejected - more work |

### 4.2 Implementation Notes

**logging_config.py**:
```python
"""Structured JSON logging configuration."""

import logging
import sys
from typing import Any

import structlog
from structlog.types import EventDict, Processor

from .config import settings


def add_app_context(logger: Any, method_name: str, event_dict: EventDict) -> EventDict:
    """
    Add application context to log entries.

    Args:
        logger: Logger instance.
        method_name: Log method name (info, warning, error, etc.).
        event_dict: Event dictionary to modify.

    Returns:
        Modified event dictionary with app context.
    """
    event_dict["app"] = settings.PROJECT_NAME
    event_dict["environment"] = "development" if settings.DEBUG else "production"
    return event_dict


def setup_logging() -> None:
    """
    Configure structured logging for the application.

    Sets up structlog with JSON formatting for production and
    pretty console output for development.
    """
    # Determine processors based on environment
    processors: list[Processor] = [
        structlog.contextvars.merge_contextvars,
        structlog.stdlib.add_log_level,
        structlog.stdlib.add_logger_name,
        structlog.stdlib.PositionalArgumentsFormatter(),
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.processors.StackInfoRenderer(),
        add_app_context,
    ]

    if settings.DEBUG:
        # Development: Pretty console output with colors
        processors.append(structlog.dev.ConsoleRenderer())
    else:
        # Production: JSON format for log aggregation
        processors.append(structlog.processors.format_exc_info)
        processors.append(structlog.processors.JSONRenderer())

    # Configure structlog
    structlog.configure(
        processors=processors,
        wrapper_class=structlog.stdlib.BoundLogger,
        context_class=dict,
        logger_factory=structlog.stdlib.LoggerFactory(),
        cache_logger_on_first_use=True,
    )

    # Configure standard library logging
    logging.basicConfig(
        format="%(message)s",
        stream=sys.stdout,
        level=getattr(logging, settings.LOG_LEVEL),
    )


def get_logger(name: str = __name__) -> structlog.stdlib.BoundLogger:
    """
    Get a structured logger instance.

    Args:
        name: Logger name, typically __name__ of calling module.

    Returns:
        Structured logger instance with context binding.

    Example:
        >>> logger = get_logger(__name__)
        >>> logger.info("user_login", user_id=123, ip_address="192.168.1.1")
    """
    return structlog.get_logger(name)
```

### 4.3 Log Format Standards

**Standard Fields** (always included):
- `timestamp`: ISO 8601 format with timezone
- `level`: Log level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
- `event`: Log message/event name
- `logger`: Logger name (module path)

**Additional Context** (as applicable):
- `request_id`: Unique request identifier for tracing
- `user_id`: Authenticated user ID (future)
- `duration_ms`: Request/operation duration
- `status_code`: HTTP response status code
- `method`: HTTP method (GET, POST, etc.)
- `path`: Request path
- `error`: Error message for exceptions
- `traceback`: Stack trace for errors

**Example Production Log**:
```json
{
  "timestamp": "2026-02-06T14:30:45.123456Z",
  "level": "info",
  "event": "request_completed",
  "logger": "src.api.middleware",
  "app": "Stock Trading API",
  "environment": "production",
  "request_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "method": "GET",
  "path": "/api/v1/health",
  "status_code": 200,
  "duration_ms": 12.5
}
```

**Example Development Log**:
```
2026-02-06 14:30:45 [info     ] request_completed    app=Stock Trading API duration_ms=12.5 method=GET path=/api/v1/health status_code=200
```

### 4.4 FastAPI Middleware Integration

**middleware.py**:
```python
"""Custom middleware for logging and error handling."""

import time
import uuid
from typing import Callable

from fastapi import Request, Response
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware
import structlog

logger = structlog.get_logger(__name__)


class LoggingMiddleware(BaseHTTPMiddleware):
    """
    Middleware to log all HTTP requests with structured logging.

    Adds request_id to context and logs request/response details.
    """

    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        """
        Process request and response with logging.

        Args:
            request: Incoming HTTP request.
            call_next: Next middleware or route handler.

        Returns:
            HTTP response with timing information.
        """
        # Generate unique request ID
        request_id = str(uuid.uuid4())

        # Bind request context for this request
        structlog.contextvars.bind_contextvars(
            request_id=request_id,
            method=request.method,
            path=request.url.path,
        )

        # Log request start
        start_time = time.time()
        logger.info("request_started")

        try:
            # Process request
            response = await call_next(request)

            # Calculate duration
            duration_ms = (time.time() - start_time) * 1000

            # Log request completion
            logger.info(
                "request_completed",
                status_code=response.status_code,
                duration_ms=round(duration_ms, 2),
            )

            # Add request ID to response headers
            response.headers["X-Request-ID"] = request_id

            return response

        except Exception as exc:
            # Log exception
            duration_ms = (time.time() - start_time) * 1000
            logger.error(
                "request_failed",
                error=str(exc),
                duration_ms=round(duration_ms, 2),
                exc_info=True,
            )
            raise
        finally:
            # Clear context after request
            structlog.contextvars.clear_contextvars()


async def error_handling_middleware(request: Request, call_next: Callable) -> Response:
    """
    Global error handler middleware.

    Catches unhandled exceptions and returns consistent error responses.

    Args:
        request: Incoming HTTP request.
        call_next: Next middleware or route handler.

    Returns:
        HTTP response or error response.
    """
    try:
        return await call_next(request)
    except Exception as exc:
        logger.exception("unhandled_exception", error=str(exc))
        return JSONResponse(
            status_code=500,
            content={
                "detail": "Internal server error",
                "message": str(exc) if request.app.state.settings.DEBUG else "An error occurred",
            },
        )
```

---

## 5. Frontend Setup (React + Vite + TypeScript)

### 5.1 Decision: Vite as Build Tool

**Decision**: Use Vite 5.x with React 18+ and TypeScript 5.x for frontend build tooling.

**Rationale**:
- **Speed**: Near-instant HMR (<100ms typical), cold start in ~1s
- **Modern**: Native ES modules, no bundling in dev mode
- **TypeScript Native**: First-class TypeScript support, no extra config
- **Optimized Production**: Rollup-based bundling with tree-shaking and code splitting
- **Plugin Ecosystem**: Rich plugin ecosystem, official React plugin
- **Developer Experience**: Best-in-class DX with instant feedback

**Alternatives Considered**:

| Tool | Pros | Cons | Decision |
|------|------|------|----------|
| **Vite** | Fastest HMR, modern, simple config | Relatively new (stable now) | **SELECTED** |
| **Create React App (CRA)** | Mature, zero-config | Slow, deprecated by React team | Rejected - obsolete |
| **Next.js** | Full framework, SSR | Overkill for SPA, more complex | Rejected - not needed |
| **Webpack** | Mature, flexible | Slow, complex configuration | Rejected - DX inferior |
| **Parcel** | Zero-config, simple | Less control, smaller ecosystem | Rejected - less popular |

### 5.2 Vite Configuration for Optimal Dev Experience

**vite.config.ts**:
```typescript
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import path from 'path'

// https://vitejs.dev/config/
export default defineConfig({
  plugins: [
    react({
      // Enable Fast Refresh
      fastRefresh: true,
      // Automatic JSX runtime
      jsxRuntime: 'automatic',
    }),
  ],

  // Path aliases for cleaner imports
  resolve: {
    alias: {
      '@': path.resolve(__dirname, './src'),
      '@components': path.resolve(__dirname, './src/components'),
      '@pages': path.resolve(__dirname, './src/pages'),
      '@hooks': path.resolve(__dirname, './src/hooks'),
      '@lib': path.resolve(__dirname, './src/lib'),
      '@styles': path.resolve(__dirname, './src/styles'),
    },
  },

  // Development server configuration
  server: {
    port: 5173,
    host: true, // Listen on all addresses
    open: true, // Auto-open browser
    cors: true,
    // Proxy API requests to backend
    proxy: {
      '/api': {
        target: 'http://localhost:8000',
        changeOrigin: true,
      },
    },
  },

  // Build configuration
  build: {
    outDir: 'dist',
    sourcemap: true,
    // Optimize chunk size
    chunkSizeWarningLimit: 1000,
    rollupOptions: {
      output: {
        manualChunks: {
          // Separate vendor chunks for better caching
          'react-vendor': ['react', 'react-dom', 'react-router-dom'],
          'ui-vendor': ['@radix-ui/react-dialog', '@radix-ui/react-dropdown-menu'],
        },
      },
    },
  },

  // Optimize dependencies
  optimizeDeps: {
    include: ['react', 'react-dom', 'react-router-dom'],
  },
})
```

**Key Configuration Highlights**:
1. **Path Aliases**: Clean imports like `import { Button } from '@components/ui/button'`
2. **API Proxy**: Frontend can call `/api/*` without CORS issues during development
3. **Manual Chunks**: Separates vendor code for better caching and load performance
4. **Source Maps**: Enabled for debugging production issues
5. **Fast Refresh**: React Fast Refresh enabled for instant component updates

### 5.3 TypeScript Strict Mode Recommendations

**Decision**: Enable TypeScript strict mode with additional strict checks for type safety.

**Rationale**:
- **Type Safety**: Catches errors at compile time, not runtime
- **Refactoring Confidence**: Type system makes large refactors safer
- **IDE Support**: Better autocomplete and inline documentation
- **Team Collaboration**: Types serve as documentation and contracts
- **Trading Logic**: Financial calculations require strict type checking

**tsconfig.json**:
```json
{
  "compilerOptions": {
    // Language and environment
    "target": "ES2020",
    "lib": ["ES2020", "DOM", "DOM.Iterable"],
    "module": "ESNext",
    "jsx": "react-jsx",

    // Module resolution
    "moduleResolution": "bundler",
    "resolveJsonModule": true,
    "allowImportingTsExtensions": true,
    "isolatedModules": true,
    "moduleDetection": "force",

    // Emit
    "noEmit": true,
    "sourceMap": true,

    // Type checking - STRICT MODE
    "strict": true,
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "noFallthroughCasesInSwitch": true,
    "noUncheckedIndexedAccess": true,
    "noImplicitReturns": true,
    "noPropertyAccessFromIndexSignature": true,
    "allowUnusedLabels": false,
    "allowUnreachableCode": false,
    "exactOptionalPropertyTypes": true,
    "noImplicitOverride": true,

    // Interop
    "esModuleInterop": true,
    "allowSyntheticDefaultImports": true,
    "forceConsistentCasingInFileNames": true,

    // Skip lib check for faster builds
    "skipLibCheck": true,

    // Path mapping (must match vite.config.ts)
    "baseUrl": ".",
    "paths": {
      "@/*": ["./src/*"],
      "@components/*": ["./src/components/*"],
      "@pages/*": ["./src/pages/*"],
      "@hooks/*": ["./src/hooks/*"],
      "@lib/*": ["./src/lib/*"],
      "@styles/*": ["./src/styles/*"]
    }
  },
  "include": ["src"],
  "exclude": ["node_modules", "dist"]
}
```

**Strict Flags Explained**:
- `strict: true`: Enables all strict type-checking options
- `noUnusedLocals`: Error on unused local variables
- `noUnusedParameters`: Error on unused function parameters
- `noUncheckedIndexedAccess`: Array/object access returns `T | undefined` (safer)
- `noImplicitReturns`: Ensures all code paths return a value
- `exactOptionalPropertyTypes`: Distinguishes `undefined` from missing properties

### 5.4 Project Structure for Component-Based Architecture

**Recommended Structure**:
```
frontend/
├── src/
│   ├── main.tsx                 # Application entry point
│   ├── App.tsx                  # Root component
│   ├── vite-env.d.ts           # Vite type definitions
│   │
│   ├── components/              # Reusable components
│   │   ├── ui/                  # shadcn/ui components (auto-generated)
│   │   │   ├── button.tsx
│   │   │   ├── card.tsx
│   │   │   ├── dialog.tsx
│   │   │   └── ...
│   │   ├── layout/              # Layout components
│   │   │   ├── Header.tsx
│   │   │   ├── Sidebar.tsx
│   │   │   └── Layout.tsx
│   │   └── features/            # Feature-specific components
│   │       └── [future features]
│   │
│   ├── pages/                   # Page components (routes)
│   │   ├── Home.tsx
│   │   ├── Dashboard.tsx       # (future)
│   │   └── NotFound.tsx
│   │
│   ├── hooks/                   # Custom React hooks
│   │   ├── useDarkMode.ts
│   │   ├── useApi.ts           # API client hook
│   │   └── useWebSocket.ts     # (future)
│   │
│   ├── lib/                     # Utility functions and helpers
│   │   ├── utils.ts             # General utilities
│   │   ├── api.ts               # API client
│   │   └── types.ts             # Shared TypeScript types
│   │
│   ├── stores/                  # State management (Zustand)
│   │   └── themeStore.ts
│   │
│   ├── styles/                  # Global styles
│   │   └── globals.css          # Tailwind imports + custom CSS
│   │
│   └── config/                  # Configuration
│       └── constants.ts         # App constants
│
├── public/                      # Static assets
│   ├── favicon.ico
│   └── robots.txt
│
├── tests/                       # Tests
│   ├── setup.ts                 # Test setup
│   └── components/              # Component tests
│
├── index.html                   # HTML template
├── package.json
├── tsconfig.json
├── vite.config.ts
├── tailwind.config.js
├── components.json              # shadcn/ui config
└── .eslintrc.json
```

**Component Organization Principles**:
1. **Atomic Design**: `ui/` for atoms, `layout/` for organisms, `pages/` for templates
2. **Feature Folders**: Group related components in `components/features/[feature-name]/`
3. **Co-location**: Keep component tests, styles, and related files together
4. **Barrel Exports**: Use `index.ts` files for cleaner imports

**Example Component Pattern**:
```typescript
// src/components/layout/Header.tsx
import { Button } from '@/components/ui/button'
import { useDarkMode } from '@/hooks/useDarkMode'

interface HeaderProps {
  title: string
  onMenuClick?: () => void
}

/**
 * Application header with navigation and theme toggle.
 *
 * @param props - Header component props
 * @returns Header component
 */
export function Header({ title, onMenuClick }: HeaderProps) {
  const { isDark, toggle } = useDarkMode()

  return (
    <header className="border-b border-border bg-background">
      <div className="container mx-auto flex items-center justify-between px-4 py-3">
        <h1 className="text-xl font-bold">{title}</h1>
        <Button variant="ghost" onClick={toggle}>
          {isDark ? '☀️' : '🌙'}
        </Button>
      </div>
    </header>
  )
}
```

---

## 6. shadcn/ui Integration

### 6.1 Decision: shadcn/ui for Component Library

**Decision**: Use shadcn/ui as the primary component library with Radix UI primitives and Tailwind CSS styling.

**Rationale**:
- **Copy-Paste Model**: Components copied into your codebase, full control and customization
- **Accessibility**: Built on Radix UI with ARIA compliance and keyboard navigation
- **Modern Design**: Clean, professional aesthetic suitable for financial applications
- **TypeScript Native**: Fully typed with excellent TypeScript support
- **Dark Mode**: First-class dark mode support via CSS variables
- **No Lock-In**: Components are yours to modify, no dependency on external library versions
- **Tailwind Integration**: Uses Tailwind CSS, consistent with project styling approach

**Alternatives Considered**:

| Library | Pros | Cons | Decision |
|---------|------|------|----------|
| **shadcn/ui** | Full control, accessible, modern, dark mode | Manual component addition | **SELECTED** |
| **Material-UI (MUI)** | Comprehensive, mature | Large bundle, harder to customize | Rejected - bloated |
| **Ant Design** | Feature-rich, good for dashboards | Opinionated design, larger size | Rejected - less modern |
| **Chakra UI** | Easy to use, good DX | Less control, custom theming harder | Rejected - abstraction |
| **Headless UI** | Unstyled, flexible | Requires styling everything | Rejected - more work |
| **Mantine** | Feature-rich, TypeScript | Heavier, less customization | Rejected - complexity |

### 6.2 Installation and Setup Process

**Step 1: Initialize shadcn/ui**:
```bash
cd frontend
npx shadcn-ui@latest init
```

**Interactive Setup**:
```
✔ Which style would you like to use? › Default
✔ Which color would you like to use as base color? › Slate
✔ Would you like to use CSS variables for colors? › yes (recommended)
✔ Where is your global CSS file? › src/styles/globals.css
✔ Would you like to use CSS variables for colors? › yes
✔ Are you using a custom tailwind prefix? › no
✔ Where is your tailwind.config.js located? › tailwind.config.js
✔ Configure the import alias for components: › @/components
✔ Configure the import alias for utils: › @/lib/utils
✔ Are you using React Server Components? › no
```

**Generated components.json**:
```json
{
  "$schema": "https://ui.shadcn.com/schema.json",
  "style": "default",
  "rsc": false,
  "tsx": true,
  "tailwind": {
    "config": "tailwind.config.js",
    "css": "src/styles/globals.css",
    "baseColor": "slate",
    "cssVariables": true,
    "prefix": ""
  },
  "aliases": {
    "components": "@/components",
    "utils": "@/lib/utils"
  }
}
```

**Step 2: Install Initial Components**:
```bash
# Core components for initial UI
npx shadcn-ui@latest add button
npx shadcn-ui@latest add card
npx shadcn-ui@latest add dropdown-menu
npx shadcn-ui@latest add dialog
npx shadcn-ui@latest add switch
npx shadcn-ui@latest add toast
npx shadcn-ui@latest add tabs
```

**Step 3: Configure Tailwind**:

**tailwind.config.js**:
```javascript
/** @type {import('tailwindcss').Config} */
export default {
  // Enable dark mode via class strategy
  darkMode: ["class"],

  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],

  theme: {
    container: {
      center: true,
      padding: "2rem",
      screens: {
        "2xl": "1400px",
      },
    },
    extend: {
      colors: {
        border: "hsl(var(--border))",
        input: "hsl(var(--input))",
        ring: "hsl(var(--ring))",
        background: "hsl(var(--background))",
        foreground: "hsl(var(--foreground))",
        primary: {
          DEFAULT: "hsl(var(--primary))",
          foreground: "hsl(var(--primary-foreground))",
        },
        secondary: {
          DEFAULT: "hsl(var(--secondary))",
          foreground: "hsl(var(--secondary-foreground))",
        },
        destructive: {
          DEFAULT: "hsl(var(--destructive))",
          foreground: "hsl(var(--destructive-foreground))",
        },
        muted: {
          DEFAULT: "hsl(var(--muted))",
          foreground: "hsl(var(--muted-foreground))",
        },
        accent: {
          DEFAULT: "hsl(var(--accent))",
          foreground: "hsl(var(--accent-foreground))",
        },
        popover: {
          DEFAULT: "hsl(var(--popover))",
          foreground: "hsl(var(--popover-foreground))",
        },
        card: {
          DEFAULT: "hsl(var(--card))",
          foreground: "hsl(var(--card-foreground))",
        },
      },
      borderRadius: {
        lg: "var(--radius)",
        md: "calc(var(--radius) - 2px)",
        sm: "calc(var(--radius) - 4px)",
      },
      keyframes: {
        "accordion-down": {
          from: { height: "0" },
          to: { height: "var(--radix-accordion-content-height)" },
        },
        "accordion-up": {
          from: { height: "var(--radix-accordion-content-height)" },
          to: { height: "0" },
        },
      },
      animation: {
        "accordion-down": "accordion-down 0.2s ease-out",
        "accordion-up": "accordion-up 0.2s ease-out",
      },
    },
  },
  plugins: [require("tailwindcss-animate")],
}
```

**src/styles/globals.css**:
```css
@tailwind base;
@tailwind components;
@tailwind utilities;

@layer base {
  :root {
    --background: 0 0% 100%;
    --foreground: 222.2 84% 4.9%;

    --card: 0 0% 100%;
    --card-foreground: 222.2 84% 4.9%;

    --popover: 0 0% 100%;
    --popover-foreground: 222.2 84% 4.9%;

    --primary: 222.2 47.4% 11.2%;
    --primary-foreground: 210 40% 98%;

    --secondary: 210 40% 96.1%;
    --secondary-foreground: 222.2 47.4% 11.2%;

    --muted: 210 40% 96.1%;
    --muted-foreground: 215.4 16.3% 46.9%;

    --accent: 210 40% 96.1%;
    --accent-foreground: 222.2 47.4% 11.2%;

    --destructive: 0 84.2% 60.2%;
    --destructive-foreground: 210 40% 98%;

    --border: 214.3 31.8% 91.4%;
    --input: 214.3 31.8% 91.4%;
    --ring: 222.2 84% 4.9%;

    --radius: 0.5rem;
  }

  .dark {
    --background: 222.2 84% 4.9%;
    --foreground: 210 40% 98%;

    --card: 222.2 84% 4.9%;
    --card-foreground: 210 40% 98%;

    --popover: 222.2 84% 4.9%;
    --popover-foreground: 210 40% 98%;

    --primary: 210 40% 98%;
    --primary-foreground: 222.2 47.4% 11.2%;

    --secondary: 217.2 32.6% 17.5%;
    --secondary-foreground: 210 40% 98%;

    --muted: 217.2 32.6% 17.5%;
    --muted-foreground: 215 20.2% 65.1%;

    --accent: 217.2 32.6% 17.5%;
    --accent-foreground: 210 40% 98%;

    --destructive: 0 62.8% 30.6%;
    --destructive-foreground: 210 40% 98%;

    --border: 217.2 32.6% 17.5%;
    --input: 217.2 32.6% 17.5%;
    --ring: 212.7 26.8% 83.9%;
  }
}

@layer base {
  * {
    @apply border-border;
  }
  body {
    @apply bg-background text-foreground;
  }
}
```

### 6.3 Dark Mode Implementation Patterns

**Decision**: CSS variables approach with class-based dark mode toggle.

**Rationale**:
- **CSS Variables**: All colors defined as HSL CSS variables, easy theme switching
- **Class Toggle**: Add/remove `dark` class on root element
- **Persistent**: Save preference to localStorage
- **System Preference**: Respect user's OS dark mode setting initially
- **Instant Switching**: No page reload, smooth transition

**Implementation**:

**src/hooks/useDarkMode.ts**:
```typescript
import { useEffect, useState } from 'react'

type Theme = 'light' | 'dark'

interface UseDarkModeReturn {
  /** Current theme */
  theme: Theme
  /** Is dark mode active */
  isDark: boolean
  /** Toggle between light and dark */
  toggle: () => void
  /** Set specific theme */
  setTheme: (theme: Theme) => void
}

/**
 * Hook for managing dark mode state.
 *
 * Syncs with localStorage and applies 'dark' class to document element.
 * Respects system preference on first visit.
 *
 * @returns Dark mode state and controls
 *
 * @example
 * ```tsx
 * function Header() {
 *   const { isDark, toggle } = useDarkMode()
 *   return <button onClick={toggle}>{isDark ? '☀️' : '🌙'}</button>
 * }
 * ```
 */
export function useDarkMode(): UseDarkModeReturn {
  // Initialize from localStorage or system preference
  const [theme, setThemeState] = useState<Theme>(() => {
    const stored = localStorage.getItem('theme') as Theme | null
    if (stored) return stored

    // Check system preference
    if (window.matchMedia('(prefers-color-scheme: dark)').matches) {
      return 'dark'
    }
    return 'light'
  })

  // Apply theme class to document root
  useEffect(() => {
    const root = document.documentElement
    root.classList.remove('light', 'dark')
    root.classList.add(theme)
    localStorage.setItem('theme', theme)
  }, [theme])

  const toggle = () => {
    setThemeState(prev => prev === 'dark' ? 'light' : 'dark')
  }

  return {
    theme,
    isDark: theme === 'dark',
    toggle,
    setTheme: setThemeState,
  }
}
```

**src/App.tsx - Theme Provider**:
```typescript
import { useDarkMode } from '@/hooks/useDarkMode'
import { Header } from '@/components/layout/Header'
import { Home } from '@/pages/Home'

export function App() {
  const { isDark, toggle } = useDarkMode()

  return (
    <div className="min-h-screen bg-background text-foreground">
      <Header title="Stock Trading Platform" onThemeToggle={toggle} isDark={isDark} />
      <main className="container mx-auto px-4 py-8">
        <Home />
      </main>
    </div>
  )
}
```

### 6.4 Component Customization Best Practices

**Principles**:
1. **Don't Modify Generated Components**: shadcn/ui components are copied into your codebase; create wrappers for customizations
2. **Composition Over Props**: Extend components through composition, not complex prop APIs
3. **Variants**: Use Tailwind variants for common style changes
4. **Custom Components**: Build domain-specific components that use shadcn/ui primitives

**Example: Custom Trading Card Component**:
```typescript
// src/components/features/TradingCard.tsx
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Badge } from '@/components/ui/badge'
import { cn } from '@/lib/utils'

interface TradingCardProps {
  symbol: string
  price: number
  change: number
  volume: number
  className?: string
}

/**
 * Trading card displaying stock information.
 *
 * Wraps shadcn/ui Card with domain-specific layout and styling.
 */
export function TradingCard({ symbol, price, change, volume, className }: TradingCardProps) {
  const isPositive = change >= 0

  return (
    <Card className={cn('hover:shadow-lg transition-shadow', className)}>
      <CardHeader>
        <div className="flex items-center justify-between">
          <CardTitle className="text-2xl font-bold">{symbol}</CardTitle>
          <Badge variant={isPositive ? 'default' : 'destructive'}>
            {isPositive ? '+' : ''}{change.toFixed(2)}%
          </Badge>
        </div>
        <CardDescription>Current Price</CardDescription>
      </CardHeader>
      <CardContent>
        <p className="text-3xl font-semibold">${price.toFixed(2)}</p>
        <p className="text-sm text-muted-foreground mt-2">
          Volume: {volume.toLocaleString()}
        </p>
      </CardContent>
    </Card>
  )
}
```

**Key Points**:
- Use `cn()` utility for conditional class merging
- Extend existing components, don't modify source
- Apply domain logic (positive/negative colors) in custom components
- Keep shadcn/ui components as primitives

---

## 7. Linting & Type Checking Configuration

### 7.1 Python: pylint Configuration for 9.0/10 Target

**Decision**: Configure pylint with reasonable strictness targeting ≥9.0/10 score.

**Rationale**:
- **Code Quality**: Enforces consistent style and catches potential bugs
- **Team Standards**: Prevents style debates with automated enforcement
- **Constitution Requirement**: Spec mandates ≥9.0/10 pylint score
- **Incremental Adoption**: Can adjust rules as team grows

**.pylintrc**:
```ini
[MAIN]
# Python version
py-version=3.10

# Source code encoding
source-encoding=utf-8

# Ignore paths (comma-separated)
ignore=migrations,alembic/versions,tests

# Use multiple processes for faster checking
jobs=0

# Allow loading plugins
load-plugins=

[MESSAGES CONTROL]
# Disable specific messages that are too strict or subjective
disable=
    # Documentation not always needed for simple code
    missing-module-docstring,
    missing-class-docstring,
    # Allow short variable names in comprehensions
    invalid-name,
    # Type hints enforce this
    missing-type-doc,
    missing-return-type-doc,
    # Pydantic models have many attributes
    too-few-public-methods,
    too-many-instance-attributes,
    # FastAPI uses dependencies that look like unused
    unused-argument,
    # Allow TODO comments during development
    fixme,

[REPORTS]
# Output format: text, parseable, colorized, json
output-format=colorized

# Activate score reporting
score=yes

[REFACTORING]
# Maximum number of nested blocks
max-nested-blocks=5

# Maximum number of arguments for function
max-args=7

# Maximum number of locals for function
max-locals=15

# Maximum number of return statements
max-returns=6

# Maximum number of branches
max-branches=12

[BASIC]
# Good variable names (comma separated)
good-names=i,j,k,ex,_,id,pk,db

# Bad variable names (comma separated)
bad-names=foo,bar,baz,toto,tutu,tata

# Regular expression for valid constant names
const-rgx=(([A-Z_][A-Z0-9_]*)|(__.*__))$

# Regular expression for valid variable names
variable-rgx=[a-z_][a-z0-9_]{0,30}$

# Regular expression for valid function names
function-rgx=[a-z_][a-z0-9_]{1,40}$

# Regular expression for valid method names
method-rgx=[a-z_][a-z0-9_]{1,40}$

# Regular expression for valid class names
class-rgx=[A-Z_][a-zA-Z0-9]+$

# Minimum line length for docstring
docstring-min-length=10

[FORMAT]
# Maximum line length
max-line-length=100

# Maximum lines per module
max-module-lines=1000

# String used for indentation
indent-string='    '

# Expected format of line ending
expected-line-ending-format=LF

[LOGGING]
# Format style used to check logging format string
logging-format-style=new

[SIMILARITIES]
# Minimum lines number for similar code detection
min-similarity-lines=4

# Ignore imports for similarity check
ignore-imports=yes

[DESIGN]
# Maximum number of parents for a class
max-parents=7

# Maximum number of attributes for a class
max-attributes=15

# Minimum number of public methods for a class
min-public-methods=1

# Maximum number of public methods for a class
max-public-methods=25

[CLASSES]
# List of valid names for first argument in class methods
valid-classmethod-first-arg=cls

# List of valid names for first argument in metaclass methods
valid-metaclass-classmethod-first-arg=mcs

[IMPORTS]
# Allow wildcard imports
allow-wildcard-with-all=no

[EXCEPTIONS]
# Exceptions that trigger warnings
overgeneral-exceptions=builtins.Exception
```

**Running pylint**:
```bash
# Check entire src directory
poetry run pylint src

# Check specific file
poetry run pylint src/main.py

# Output JSON for CI integration
poetry run pylint --output-format=json src > pylint-report.json

# Fail if score below threshold
poetry run pylint --fail-under=9.0 src
```

**Tips for Achieving 9.0+**:
1. **Docstrings**: Add module, class, and function docstrings (Google style)
2. **Type Hints**: All function signatures should have types
3. **Line Length**: Keep lines under 100 characters
4. **Complexity**: Refactor functions with cyclomatic complexity >10
5. **Magic Numbers**: Use named constants instead of literals
6. **Imports**: Organize imports (stdlib, third-party, local)

### 7.2 Python: mypy Strict Settings

**Decision**: Enable mypy strict mode with disallow_untyped_defs and disallow_any_generics.

**Rationale**:
- **Type Safety**: Catches type errors before runtime
- **Refactoring**: Types make large refactors safer
- **Documentation**: Type hints serve as inline documentation
- **IDE Support**: Better autocomplete and error detection
- **Async Safety**: Catches incorrect async/await usage

**mypy.ini**:
```ini
[mypy]
# Python version
python_version = 3.10

# Strict mode - enable all optional checks
strict = True

# Additional strict checks
warn_return_any = True
warn_unused_configs = True
disallow_untyped_defs = True
disallow_any_generics = True
disallow_subclassing_any = True
disallow_untyped_calls = True
disallow_incomplete_defs = True
disallow_untyped_decorators = True
check_untyped_defs = True
no_implicit_optional = True
warn_redundant_casts = True
warn_unused_ignores = True
warn_no_return = True
warn_unreachable = True

# Output
show_error_codes = True
show_error_context = True
pretty = True

# Cache for faster subsequent runs
cache_dir = .mypy_cache
sqlite_cache = True

# Per-module options
[mypy-alembic.*]
ignore_missing_imports = True

[mypy-pytest.*]
ignore_missing_imports = True

[mypy-faker.*]
ignore_missing_imports = True

[mypy-uvicorn.*]
ignore_missing_imports = True
```

**Running mypy**:
```bash
# Check entire src directory
poetry run mypy src

# Check specific file
poetry run mypy src/main.py

# Show all errors without stopping
poetry run mypy --show-error-codes src
```

**Common Type Patterns for FastAPI**:

```python
from typing import AsyncGenerator, Optional
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

# Async dependency with type hints
async def get_db() -> AsyncGenerator[AsyncSession, None]:
    async with AsyncSessionLocal() as session:
        yield session

# Endpoint with full type safety
from pydantic import BaseModel

class UserCreate(BaseModel):
    email: str
    password: str

class UserResponse(BaseModel):
    id: int
    email: str

    class Config:
        from_attributes = True

@router.post("/users", response_model=UserResponse)
async def create_user(
    user: UserCreate,
    db: AsyncSession = Depends(get_db),
) -> UserResponse:
    # Function body with typed variables
    pass
```

### 7.3 Frontend: ESLint + TypeScript Compiler Integration

**Decision**: Use ESLint with TypeScript parser and React plugin, plus strict TypeScript compiler checks.

**Rationale**:
- **ESLint**: Catches code quality issues, style problems, React-specific issues
- **TypeScript Compiler**: Catches type errors, unused code
- **Integration**: ESLint uses TypeScript parser for type-aware linting
- **React Rules**: Catches React antipatterns (missing keys, unused state, etc.)
- **Accessibility**: Integrates a11y checks via eslint-plugin-jsx-a11y

**.eslintrc.json**:
```json
{
  "root": true,
  "env": {
    "browser": true,
    "es2021": true
  },
  "extends": [
    "eslint:recommended",
    "plugin:@typescript-eslint/recommended",
    "plugin:@typescript-eslint/recommended-requiring-type-checking",
    "plugin:react/recommended",
    "plugin:react/jsx-runtime",
    "plugin:react-hooks/recommended",
    "plugin:jsx-a11y/recommended"
  ],
  "parser": "@typescript-eslint/parser",
  "parserOptions": {
    "ecmaVersion": "latest",
    "sourceType": "module",
    "project": "./tsconfig.json",
    "ecmaFeatures": {
      "jsx": true
    }
  },
  "plugins": [
    "@typescript-eslint",
    "react",
    "react-hooks",
    "react-refresh",
    "jsx-a11y"
  ],
  "rules": {
    // TypeScript
    "@typescript-eslint/no-unused-vars": ["error", {
      "argsIgnorePattern": "^_",
      "varsIgnorePattern": "^_"
    }],
    "@typescript-eslint/explicit-function-return-type": "off",
    "@typescript-eslint/explicit-module-boundary-types": "off",
    "@typescript-eslint/no-explicit-any": "error",
    "@typescript-eslint/no-floating-promises": "error",
    "@typescript-eslint/await-thenable": "error",

    // React
    "react/prop-types": "off",
    "react/react-in-jsx-scope": "off",
    "react-hooks/rules-of-hooks": "error",
    "react-hooks/exhaustive-deps": "warn",
    "react-refresh/only-export-components": "warn",

    // Accessibility
    "jsx-a11y/anchor-is-valid": "error",
    "jsx-a11y/alt-text": "error",

    // General
    "no-console": ["warn", { "allow": ["warn", "error"] }],
    "prefer-const": "error",
    "no-var": "error"
  },
  "settings": {
    "react": {
      "version": "detect"
    }
  },
  "ignorePatterns": ["dist", "node_modules", "*.config.js", "*.config.ts"]
}
```

**package.json scripts**:
```json
{
  "scripts": {
    "dev": "vite",
    "build": "tsc && vite build",
    "preview": "vite preview",
    "lint": "eslint . --ext ts,tsx --report-unused-disable-directives --max-warnings 0",
    "lint:fix": "eslint . --ext ts,tsx --fix",
    "type-check": "tsc --noEmit",
    "check": "npm run lint && npm run type-check"
  }
}
```

**CI/CD Integration**:
```bash
# Run all checks before commit
npm run check

# Auto-fix linting issues
npm run lint:fix

# Type check without emitting files
npm run type-check
```

---

## 8. Testing Infrastructure

### 8.1 Backend: pytest Fixture Patterns for FastAPI

**Decision**: Use pytest with async support, fixtures for test client and database, and contract testing patterns.

**Rationale**:
- **pytest**: Most popular Python testing framework, excellent plugin ecosystem
- **pytest-asyncio**: Native async/await test support
- **FastAPI TestClient**: Built-in test client using HTTPX
- **Fixtures**: Reusable test dependencies (DB, client, mock data)
- **Contract Testing**: Ensures API matches documented contracts

**Installation**:
```toml
[tool.poetry.group.test.dependencies]
pytest = "^7.4.4"
pytest-asyncio = "^0.23.3"
pytest-cov = "^4.1.0"
httpx = "^0.26.0"
faker = "^22.0.0"
```

**tests/conftest.py - Shared Fixtures**:
```python
"""Pytest configuration and shared fixtures."""

import asyncio
from typing import AsyncGenerator, Generator

import pytest
from fastapi.testclient import TestClient
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker

from src.database import Base, get_db
from src.main import create_app


# Test database URL
TEST_DATABASE_URL = "sqlite+aiosqlite:///:memory:"

# Async engine for test database
test_engine = create_async_engine(TEST_DATABASE_URL, echo=False)
TestSessionLocal = async_sessionmaker(
    test_engine,
    class_=AsyncSession,
    expire_on_commit=False
)


@pytest.fixture(scope="session")
def event_loop() -> Generator[asyncio.AbstractEventLoop, None, None]:
    """
    Create event loop for session-scoped async fixtures.

    Yields:
        Event loop for async tests.
    """
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest.fixture(scope="function")
async def test_db() -> AsyncGenerator[AsyncSession, None]:
    """
    Create test database session with automatic cleanup.

    Creates all tables before test, drops all tables after test.

    Yields:
        Database session for test.
    """
    # Create tables
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    # Provide session
    async with TestSessionLocal() as session:
        yield session

    # Drop tables
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


@pytest.fixture(scope="function")
def app_test_client(test_db: AsyncSession) -> TestClient:
    """
    Create FastAPI test client with test database.

    Args:
        test_db: Test database session fixture.

    Returns:
        TestClient for making HTTP requests to app.
    """
    app = create_app()

    # Override database dependency
    async def override_get_db() -> AsyncGenerator[AsyncSession, None]:
        yield test_db

    app.dependency_overrides[get_db] = override_get_db

    return TestClient(app)


@pytest.fixture(scope="function")
async def async_test_client(test_db: AsyncSession) -> AsyncGenerator[AsyncClient, None]:
    """
    Create async HTTP client for testing async endpoints.

    Args:
        test_db: Test database session fixture.

    Yields:
        AsyncClient for making async HTTP requests.
    """
    app = create_app()

    # Override database dependency
    async def override_get_db() -> AsyncGenerator[AsyncSession, None]:
        yield test_db

    app.dependency_overrides[get_db] = override_get_db

    async with AsyncClient(app=app, base_url="http://testserver") as client:
        yield client
```

**pytest.ini Configuration**:
```ini
[pytest]
# Test discovery patterns
python_files = test_*.py
python_classes = Test*
python_functions = test_*

# Async tests configuration
asyncio_mode = auto

# Output options
addopts =
    -v
    --strict-markers
    --tb=short
    --cov=src
    --cov-report=html
    --cov-report=term-missing
    --cov-fail-under=80

# Test paths
testpaths = tests

# Markers for categorizing tests
markers =
    unit: Unit tests for isolated components
    integration: Integration tests across multiple components
    contract: Contract tests for API endpoints
    slow: Tests that take more than 1 second
```

### 8.2 Contract Testing with FastAPI TestClient

**Decision**: Use contract testing to ensure API implementation matches OpenAPI specification.

**Rationale**:
- **API Consistency**: Ensures endpoints behave as documented
- **Breaking Change Detection**: Tests fail if API contract changes
- **Frontend Confidence**: Frontend can trust API behavior
- **Documentation Accuracy**: Keeps OpenAPI spec in sync with implementation

**tests/contract/test_health.py**:
```python
"""
Contract tests for health check endpoint.

Ensures API matches OpenAPI specification.
"""

import pytest
from fastapi.testclient import TestClient


class TestHealthEndpoint:
    """Contract tests for /api/v1/health endpoint."""

    def test_health_check_returns_200(self, app_test_client: TestClient) -> None:
        """
        Test health check returns 200 OK.

        Contract:
            GET /api/v1/health
            Response: 200 OK
        """
        response = app_test_client.get("/api/v1/health")
        assert response.status_code == 200

    def test_health_check_response_schema(self, app_test_client: TestClient) -> None:
        """
        Test health check response matches schema.

        Contract:
            Response body must include:
            - status: str ("healthy" | "unhealthy")
            - timestamp: str (ISO 8601)
            - version: str
        """
        response = app_test_client.get("/api/v1/health")
        data = response.json()

        # Validate required fields
        assert "status" in data
        assert "timestamp" in data
        assert "version" in data

        # Validate types
        assert isinstance(data["status"], str)
        assert isinstance(data["timestamp"], str)
        assert isinstance(data["version"], str)

        # Validate values
        assert data["status"] in ["healthy", "unhealthy"]

    def test_health_check_content_type(self, app_test_client: TestClient) -> None:
        """
        Test health check returns JSON content type.

        Contract:
            Content-Type: application/json
        """
        response = app_test_client.get("/api/v1/health")
        assert "application/json" in response.headers["content-type"]

    def test_health_check_response_time(self, app_test_client: TestClient) -> None:
        """
        Test health check responds within performance requirement.

        Contract:
            Response time < 100ms (health checks should be fast)
        """
        import time

        start = time.time()
        response = app_test_client.get("/api/v1/health")
        duration_ms = (time.time() - start) * 1000

        assert response.status_code == 200
        assert duration_ms < 100, f"Health check took {duration_ms:.2f}ms"
```

**Key Contract Testing Patterns**:
1. **Status Codes**: Verify correct HTTP status for success/error cases
2. **Response Schema**: Validate JSON structure and types
3. **Headers**: Check Content-Type, CORS headers, custom headers
4. **Performance**: Ensure responses meet latency requirements
5. **Error Handling**: Test error responses match documented format

### 8.3 Frontend: Vitest Configuration for React Components

**Decision**: Use Vitest with React Testing Library for component testing.

**Rationale**:
- **Speed**: 10-20x faster than Jest due to Vite integration
- **ESM Native**: No transpilation needed, tests modern JS/TS
- **Jest Compatible**: Same API as Jest, easy migration
- **Vite Integration**: Uses same config as dev/build, no discrepancies
- **React Testing Library**: Best practices for component testing (user behavior, not implementation)

**Installation**:
```bash
npm install -D vitest @testing-library/react @testing-library/jest-dom @testing-library/user-event jsdom
```

**vitest.config.ts**:
```typescript
import { defineConfig } from 'vitest/config'
import react from '@vitejs/plugin-react'
import path from 'path'

export default defineConfig({
  plugins: [react()],
  test: {
    // Use jsdom for browser-like environment
    environment: 'jsdom',

    // Setup files run before each test file
    setupFiles: ['./tests/setup.ts'],

    // Coverage configuration
    coverage: {
      provider: 'v8',
      reporter: ['text', 'html', 'lcov'],
      exclude: [
        'node_modules/',
        'tests/',
        '**/*.d.ts',
        '**/*.config.*',
        '**/mockData',
      ],
      thresholds: {
        lines: 80,
        functions: 80,
        branches: 80,
        statements: 80,
      },
    },

    // Global test utilities
    globals: true,

    // CSS/Asset handling
    css: true,
  },
  resolve: {
    alias: {
      '@': path.resolve(__dirname, './src'),
      '@components': path.resolve(__dirname, './src/components'),
      '@pages': path.resolve(__dirname, './src/pages'),
      '@hooks': path.resolve(__dirname, './src/hooks'),
      '@lib': path.resolve(__dirname, './src/lib'),
    },
  },
})
```

**tests/setup.ts**:
```typescript
import '@testing-library/jest-dom'
import { cleanup } from '@testing-library/react'
import { afterEach } from 'vitest'

// Cleanup after each test
afterEach(() => {
  cleanup()
})

// Mock window.matchMedia (used by dark mode)
Object.defineProperty(window, 'matchMedia', {
  writable: true,
  value: (query: string) => ({
    matches: false,
    media: query,
    onchange: null,
    addListener: () => {}, // Deprecated
    removeListener: () => {}, // Deprecated
    addEventListener: () => {},
    removeEventListener: () => {},
    dispatchEvent: () => false,
  }),
})

// Mock localStorage
const localStorageMock = (() => {
  let store: Record<string, string> = {}

  return {
    getItem: (key: string) => store[key] || null,
    setItem: (key: string, value: string) => {
      store[key] = value.toString()
    },
    removeItem: (key: string) => {
      delete store[key]
    },
    clear: () => {
      store = {}
    },
  }
})()

Object.defineProperty(window, 'localStorage', {
  value: localStorageMock,
})
```

**Example Component Test**:
```typescript
// tests/components/Header.test.tsx
import { describe, it, expect, vi } from 'vitest'
import { render, screen } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { Header } from '@/components/layout/Header'

describe('Header Component', () => {
  it('renders header with title', () => {
    render(<Header title="Test App" onThemeToggle={() => {}} isDark={false} />)

    expect(screen.getByText('Test App')).toBeInTheDocument()
  })

  it('calls onThemeToggle when button clicked', async () => {
    const user = userEvent.setup()
    const handleToggle = vi.fn()

    render(<Header title="Test App" onThemeToggle={handleToggle} isDark={false} />)

    const button = screen.getByRole('button')
    await user.click(button)

    expect(handleToggle).toHaveBeenCalledTimes(1)
  })

  it('displays correct icon based on isDark prop', () => {
    const { rerender } = render(
      <Header title="Test App" onThemeToggle={() => {}} isDark={false} />
    )

    expect(screen.getByText('🌙')).toBeInTheDocument()

    rerender(<Header title="Test App" onThemeToggle={() => {}} isDark={true} />)

    expect(screen.getByText('☀️')).toBeInTheDocument()
  })
})
```

**package.json Scripts**:
```json
{
  "scripts": {
    "test": "vitest",
    "test:ui": "vitest --ui",
    "test:coverage": "vitest --coverage",
    "test:run": "vitest run"
  }
}
```

**React Testing Library Best Practices**:
1. **Query Priority**: Use `getByRole` > `getByLabelText` > `getByText` > `getByTestId`
2. **User Interactions**: Use `@testing-library/user-event` instead of `fireEvent`
3. **Async Queries**: Use `findBy*` for elements that appear asynchronously
4. **Accessibility**: Test that components are accessible (roles, labels, keyboard nav)
5. **Avoid Implementation Details**: Test behavior, not internal state or props

---

## Conclusion

This research document provides comprehensive best practices and implementation guidance for initializing the stock trading web application. Key decisions prioritize:

- **Modern Tooling**: Poetry, Vite, TypeScript for best developer experience
- **Type Safety**: Strict type checking across Python (mypy) and TypeScript
- **Code Quality**: Rigorous linting (pylint 9.0+, ESLint) and testing (pytest, Vitest)
- **Performance**: Async-first architecture, optimized builds, fast hot-reload
- **Scalability**: Clean architecture patterns, component-driven UI, structured logging
- **Maintainability**: Comprehensive documentation, contract testing, migration framework

All technology choices align with project constitution requirements and position the codebase for long-term success as a scalable quantitative trading platform.

**Next Steps**: Proceed to Phase 1 (data-model.md, quickstart.md, contracts/) with these research findings as the foundation for implementation decisions.
