"""API v1 router aggregation."""

from fastapi import APIRouter

from . import health

# Create main v1 router
api_router = APIRouter()

# Include health check routes
api_router.include_router(health.router, tags=["System"])
