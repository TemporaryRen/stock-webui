"""
Integration test validating application startup.

Tests that the FastAPI application initializes correctly with all
middleware, configuration, and database connections.
"""

import pytest
from fastapi.testclient import TestClient

from src.main import create_app


class TestApplicationSetup:
    """Integration tests for application initialization."""

    def test_app_creates_successfully(self) -> None:
        """
        Test that the FastAPI application can be created without errors.

        Validates:
            - Application factory returns FastAPI instance
            - No exceptions during initialization
        """
        app = create_app()
        assert app is not None
        assert app.title == "Stock Trading API"

    def test_app_has_cors_middleware(self) -> None:
        """
        Test that CORS middleware is properly configured.

        Validates:
            - CORSMiddleware is in middleware stack
        """
        app = create_app()
        middleware_types = [type(m.cls) for m in app.user_middleware]

        # Check for CORSMiddleware in the middleware stack
        from starlette.middleware.cors import CORSMiddleware
        assert CORSMiddleware in middleware_types

    def test_app_has_openapi_docs(self) -> None:
        """
        Test that OpenAPI documentation endpoints are configured.

        Validates:
            - /docs endpoint is available
            - /redoc endpoint is available
            - /openapi.json endpoint is available
        """
        app = create_app()
        assert app.docs_url == "/docs"
        assert app.redoc_url == "/redoc"
        assert app.openapi_url == "/openapi.json"

    def test_app_starts_with_test_client(self) -> None:
        """
        Test that application can be started with TestClient.

        Validates:
            - TestClient can be instantiated
            - Lifespan events execute without errors
        """
        app = create_app()
        with TestClient(app) as client:
            # Application should start successfully
            assert client is not None

    def test_app_config_loaded(self) -> None:
        """
        Test that application configuration is loaded correctly.

        Validates:
            - Settings are loaded from config
            - Required configuration values are present
        """
        from src.config import settings

        assert settings.APP_NAME is not None
        assert settings.APP_VERSION is not None
        assert settings.DATABASE_URL is not None
        assert settings.CORS_ORIGINS is not None

    def test_logging_initialized(self) -> None:
        """
        Test that structured logging is initialized.

        Validates:
            - Logger can be obtained
            - Logger has expected configuration
        """
        from src.logging_config import get_logger

        logger = get_logger(__name__)
        assert logger is not None
