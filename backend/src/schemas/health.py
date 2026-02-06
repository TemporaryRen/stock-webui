"""Pydantic models for health check endpoint."""

from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field


class DatabaseStatus(BaseModel):
    """
    Database connection health status.

    Attributes:
        connected: Whether the database connection is active.
        dialect: Database dialect/engine type (sqlite, postgresql, etc.).
        pool_size: Number of connections in the database pool.
        checked_at: ISO 8601 timestamp of when the database was checked.
    """

    connected: bool = Field(..., description="Whether the database connection is active")
    dialect: str = Field(..., description="Database dialect/engine type")
    pool_size: int = Field(..., description="Number of connections in the database pool")
    checked_at: datetime = Field(
        ..., description="ISO 8601 timestamp of when the database was checked"
    )


class HealthResponse(BaseModel):
    """
    Health check endpoint response model.

    Attributes:
        status: Overall system health status (healthy, degraded, or unhealthy).
        timestamp: ISO 8601 timestamp of when the health check was performed.
        version: Application semantic version (MAJOR.MINOR.PATCH).
        database: Database connection health status.
        environment: Current deployment environment.
    """

    status: Literal["healthy", "degraded", "unhealthy"] = Field(
        ...,
        description="Overall system health status: healthy (all systems operational), "
        "degraded (system operational but with performance issues), "
        "unhealthy (critical system failure)",
    )
    timestamp: datetime = Field(
        ..., description="ISO 8601 timestamp of when the health check was performed"
    )
    version: str = Field(
        ..., description="Application semantic version (MAJOR.MINOR.PATCH)"
    )
    database: DatabaseStatus = Field(..., description="Database connection health status")
    environment: str = Field(..., description="Current deployment environment")
