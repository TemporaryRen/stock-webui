# Data Model: Project Initialization

**Feature**: 001-project-initialization
**Created**: 2026-02-06
**Status**: Design Phase

## Overview

This feature establishes the project infrastructure and configuration management. Since this is an initialization phase, **no business domain entities** (users, strategies, trades) are created. The data model focuses on configuration structures and system state.

## Configuration Entities

### Environment Configuration

**Purpose**: Manage application settings across development, testing, and production environments.

**Structure**:
```python
class Settings(BaseSettings):
    """Application configuration loaded from environment variables."""

    # Application
    app_name: str = "Stock Trading WebUI"
    app_version: str = "0.1.0"
    debug: bool = False

    # Server
    host: str = "0.0.0.0"
    port: int = 8000
    reload: bool = False  # Auto-reload on code changes

    # Database
    database_url: str = "sqlite+aiosqlite:///./data/trading.db"
    database_pool_size: int = 5
    database_echo: bool = False  # Log SQL queries

    # CORS
    cors_origins: list[str] = ["http://localhost:5173"]  # Vite dev server

    # Logging
    log_level: str = "INFO"
    log_format: str = "json"  # json or pretty

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
```

**Validation Rules**:
- `port` must be between 1024-65535
- `database_url` must be a valid SQLAlchemy connection string
- `log_level` must be one of: DEBUG, INFO, WARNING, ERROR, CRITICAL
- `log_format` must be one of: json, pretty

**Relationships**: None (standalone configuration)

**State Transitions**: Loaded once at application startup, immutable during runtime

**Example**:
```env
# .env file
APP_NAME="Stock Trading WebUI"
DEBUG=true
PORT=8000
DATABASE_URL="sqlite+aiosqlite:///./data/trading.db"
LOG_LEVEL=DEBUG
LOG_FORMAT=pretty
CORS_ORIGINS=["http://localhost:5173", "http://localhost:3000"]
```

---

### Health Check Response

**Purpose**: Provide system status information for monitoring and debugging.

**Structure**:
```python
class HealthResponse(BaseModel):
    """Health check endpoint response model."""

    status: Literal["healthy", "degraded", "unhealthy"]
    timestamp: datetime
    version: str
    database: DatabaseStatus
    environment: str

class DatabaseStatus(BaseModel):
    """Database connection health status."""

    connected: bool
    dialect: str  # "sqlite", "postgresql", etc.
    pool_size: int
    checked_at: datetime
```

**Validation Rules**:
- `status` must be one of the three literal values
- `timestamp` must be ISO 8601 format
- `version` follows semantic versioning (MAJOR.MINOR.PATCH)
- `environment` is one of: development, testing, production

**Relationships**: References Settings for version and environment

**State Transitions**: Generated fresh on each request

**Example**:
```json
{
  "status": "healthy",
  "timestamp": "2026-02-06T14:30:00Z",
  "version": "0.1.0",
  "database": {
    "connected": true,
    "dialect": "sqlite",
    "pool_size": 5,
    "checked_at": "2026-02-06T14:30:00Z"
  },
  "environment": "development"
}
```

---

### Error Response

**Purpose**: Standardized error format for API responses.

**Structure**:
```python
class ErrorResponse(BaseModel):
    """Standardized error response model."""

    error: ErrorDetail
    timestamp: datetime
    request_id: str  # For tracing in logs

class ErrorDetail(BaseModel):
    """Error details."""

    code: str  # Machine-readable error code (e.g., "DATABASE_CONNECTION_FAILED")
    message: str  # User-friendly error message
    details: dict[str, Any] | None = None  # Additional context
```

**Validation Rules**:
- `code` must be UPPER_SNAKE_CASE
- `message` must be user-friendly (no stack traces or technical jargon)
- `request_id` must be UUID v4 format
- `details` is optional and contains structured additional information

**Relationships**: None (standalone error container)

**State Transitions**: Created when errors occur, logged immediately

**Example**:
```json
{
  "error": {
    "code": "DATABASE_CONNECTION_FAILED",
    "message": "Unable to connect to the database. Please contact support if this persists.",
    "details": {
      "database_url": "sqlite:///./data/trading.db",
      "error_type": "OperationalError"
    }
  },
  "timestamp": "2026-02-06T14:30:00Z",
  "request_id": "550e8400-e29b-41d4-a716-446655440000"
}
```

---

## Database Schema

### Initial State

**Empty Schema**: No tables are created during initialization. The database file is created with only Alembic's migration tracking table.

**Alembic Version Table**:
```sql
CREATE TABLE alembic_version (
    version_num VARCHAR(32) NOT NULL,
    CONSTRAINT alembic_version_pkc PRIMARY KEY (version_num)
);
```

**Purpose**: Track which migrations have been applied.

**Future Migrations**: All business domain tables (users, strategies, trades, market_data) will be added by future features through proper migration workflows.

---

## Frontend State Management

### Theme State (Zustand)

**Purpose**: Manage dark mode toggle across the application.

**Structure**:
```typescript
interface ThemeState {
  theme: 'light' | 'dark';
  setTheme: (theme: 'light' | 'dark') => void;
  toggleTheme: () => void;
}
```

**Persistence**: Stored in localStorage as `theme` key

**Default**: System preference detection via `window.matchMedia('(prefers-color-scheme: dark)')`

---

### API Client Configuration

**Purpose**: Centralized API base URL and default settings for TanStack Query.

**Structure**:
```typescript
const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';

const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      refetchOnWindowFocus: false,
      retry: 1,
      staleTime: 5000, // 5 seconds
    },
  },
});
```

**Environment Variables**:
- `VITE_API_BASE_URL`: Backend API URL (defaults to localhost:8000)

---

## Validation Rules Summary

| Entity | Field | Rule | Enforcement |
|--------|-------|------|-------------|
| Settings | port | 1024-65535 | Pydantic validator |
| Settings | log_level | Enum: DEBUG, INFO, WARNING, ERROR, CRITICAL | Pydantic Literal type |
| Settings | log_format | Enum: json, pretty | Pydantic Literal type |
| HealthResponse | status | Enum: healthy, degraded, unhealthy | Pydantic Literal type |
| HealthResponse | timestamp | ISO 8601 datetime | Pydantic datetime parsing |
| ErrorResponse | code | UPPER_SNAKE_CASE | Custom validator |
| ErrorResponse | request_id | UUID v4 format | Pydantic UUID type |

---

## Identity & Uniqueness

Since there are no persistent business entities in this initialization phase:

- **Configuration**: Singleton pattern (one Settings instance per application lifecycle)
- **Health Check Responses**: Ephemeral, generated per request
- **Error Responses**: Identified by `request_id` for log correlation

---

## Lifecycle & State Transitions

```
Application Startup:
├─ Load Settings from .env → Validate → Immutable runtime config
├─ Initialize Database Connection → Connect to SQLite → Ready for migrations
├─ Start FastAPI Server → Listen on configured port
└─ Frontend loads → Detect theme preference → Initialize API client

Health Check Request:
├─ Receive GET /health → Check database connection
└─ Return HealthResponse with current status

Error Occurrence:
├─ Exception raised → Middleware catches
├─ Generate ErrorResponse with request_id
├─ Log error (JSON structured) → Return 4xx/5xx response
└─ Frontend displays user-friendly message

Application Shutdown:
├─ Graceful shutdown signal → Close database connections
└─ Cleanup resources → Exit
```

---

## Future Extensions

When future features are added, the following entities will be introduced through dedicated migrations:

1. **User Entity**: Authentication, profiles, preferences
2. **Strategy Entity**: Backtesting strategies, parameters, results
3. **Trade Entity**: Order history, execution details, P&L
4. **MarketData Entity**: OHLCV data, indicators, real-time feeds

Each will have its own data-model.md section in the respective feature specification.

---

## Notes

- **No ORM Models Yet**: Since the schema is empty, no SQLAlchemy model classes are defined in this phase
- **Pydantic for Validation**: All configuration and API models use Pydantic for runtime validation
- **Type Safety**: Python type hints and TypeScript ensure compile-time type checking
- **Decimal Precision**: When financial entities are added, `DECIMAL` SQL type and Python `Decimal` class will be mandatory (per constitution)
