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
    event_dict["app"] = settings.APP_NAME
    event_dict["environment"] = "development" if settings.DEBUG else "production"
    event_dict["version"] = settings.APP_VERSION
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

    if settings.LOG_FORMAT == "pretty":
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
        level=getattr(logging, settings.LOG_LEVEL.upper()),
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
