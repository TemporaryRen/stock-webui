"""Custom middleware for logging and error handling."""

import time
import uuid
from typing import Callable

from fastapi import Request, Response
from fastapi.responses import JSONResponse
import structlog

from ..config import settings

logger = structlog.get_logger(__name__)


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

        # Return error response
        return JSONResponse(
            status_code=500,
            content={
                "detail": "Internal server error",
                "message": str(exc) if settings.DEBUG else "An error occurred",
                "request_id": request_id,
            },
        )
    finally:
        # Clear context after request
        structlog.contextvars.clear_contextvars()
