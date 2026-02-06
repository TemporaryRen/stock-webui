"""Health check endpoint."""

from datetime import datetime, timezone
from typing import Literal

from fastapi import APIRouter, Depends, Response, status
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from ...config import settings
from ...database import get_db, engine
from ...schemas.health import DatabaseStatus, HealthResponse

router = APIRouter()


async def check_database_connection(
    db: AsyncSession,
) -> tuple[bool, str]:
    """
    Check database connection health.

    Args:
        db: Database session for health check.

    Returns:
        Tuple of (connected, dialect) where connected is True if database is accessible.
    """
    try:
        # Execute simple query to verify connection
        await db.execute(text("SELECT 1"))
        # Get dialect from engine
        dialect = engine.dialect.name
        return True, dialect
    except Exception:
        # If any exception occurs, database is not connected
        return False, "unknown"


@router.get(
    "/health",
    response_model=HealthResponse,
    responses={
        200: {
            "description": "Application is healthy or degraded but operational",
            "content": {
                "application/json": {
                    "example": {
                        "status": "healthy",
                        "timestamp": "2026-02-06T14:30:00Z",
                        "version": "0.1.0",
                        "database": {
                            "connected": True,
                            "dialect": "sqlite",
                            "pool_size": 5,
                            "checked_at": "2026-02-06T14:30:00Z",
                        },
                        "environment": "development",
                    }
                }
            },
        },
        503: {
            "description": "Application is unhealthy (critical failure)",
            "content": {
                "application/json": {
                    "example": {
                        "status": "unhealthy",
                        "timestamp": "2026-02-06T14:30:00Z",
                        "version": "0.1.0",
                        "database": {
                            "connected": False,
                            "dialect": "sqlite",
                            "pool_size": 5,
                            "checked_at": "2026-02-06T14:30:00Z",
                        },
                        "environment": "development",
                    }
                }
            },
        },
    },
    tags=["System"],
)
async def get_health(
    response: Response,
    db: AsyncSession = Depends(get_db),
) -> HealthResponse:
    """
    Health check endpoint.

    Returns the current health status of the application including database connectivity,
    version information, and environment details. Used for monitoring and debugging.

    Args:
        response: FastAPI response object for setting status code.
        db: Database session dependency.

    Returns:
        HealthResponse with current system status.
    """
    # Get current timestamp
    now = datetime.now(timezone.utc)

    # Check database connection
    db_connected, db_dialect = await check_database_connection(db)
    checked_at = datetime.now(timezone.utc)

    # Create database status
    database_status = DatabaseStatus(
        connected=db_connected,
        dialect=db_dialect,
        pool_size=settings.DATABASE_POOL_SIZE,
        checked_at=checked_at,
    )

    # Determine overall health status
    health_status: Literal["healthy", "degraded", "unhealthy"]
    if db_connected:
        health_status = "healthy"
        response.status_code = status.HTTP_200_OK
    else:
        health_status = "unhealthy"
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE

    # Determine environment
    environment = "development" if settings.DEBUG else "production"

    # Create health response
    return HealthResponse(
        status=health_status,
        timestamp=now,
        version=settings.APP_VERSION,
        database=database_status,
        environment=environment,
    )
