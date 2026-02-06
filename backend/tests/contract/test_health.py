"""
Contract tests for health check endpoint.

Ensures API implementation matches OpenAPI specification in contracts/health.yaml.
"""

import pytest
from fastapi.testclient import TestClient


class TestHealthEndpoint:
    """Contract tests for /api/v1/health endpoint."""

    def test_health_check_returns_200(self, app_test_client: TestClient) -> None:
        """
        Test health check returns 200 OK when system is healthy.

        Contract:
            GET /api/v1/health
            Response: 200 OK
        """
        response = app_test_client.get("/api/v1/health")
        assert response.status_code == 200

    def test_health_check_response_schema(self, app_test_client: TestClient) -> None:
        """
        Test health check response matches documented schema.

        Contract:
            Response body must include all required fields with correct types:
            - status: str ("healthy" | "degraded" | "unhealthy")
            - timestamp: str (ISO 8601)
            - version: str (semantic version)
            - database: object with required fields
            - environment: str
        """
        response = app_test_client.get("/api/v1/health")
        data = response.json()

        # Validate required top-level fields exist
        assert "status" in data, "Response missing 'status' field"
        assert "timestamp" in data, "Response missing 'timestamp' field"
        assert "version" in data, "Response missing 'version' field"
        assert "database" in data, "Response missing 'database' field"
        assert "environment" in data, "Response missing 'environment' field"

        # Validate types
        assert isinstance(data["status"], str), "status must be string"
        assert isinstance(data["timestamp"], str), "timestamp must be string"
        assert isinstance(data["version"], str), "version must be string"
        assert isinstance(data["database"], dict), "database must be object"
        assert isinstance(data["environment"], str), "environment must be string"

        # Validate status enum values
        assert data["status"] in [
            "healthy",
            "degraded",
            "unhealthy",
        ], f"status must be one of healthy/degraded/unhealthy, got {data['status']}"

        # Validate database object structure
        db = data["database"]
        assert "connected" in db, "database missing 'connected' field"
        assert "dialect" in db, "database missing 'dialect' field"
        assert "pool_size" in db, "database missing 'pool_size' field"
        assert "checked_at" in db, "database missing 'checked_at' field"

        # Validate database field types
        assert isinstance(db["connected"], bool), "database.connected must be boolean"
        assert isinstance(db["dialect"], str), "database.dialect must be string"
        assert isinstance(db["pool_size"], int), "database.pool_size must be integer"
        assert isinstance(db["checked_at"], str), "database.checked_at must be string"

    def test_health_check_content_type(self, app_test_client: TestClient) -> None:
        """
        Test health check returns JSON content type.

        Contract:
            Content-Type: application/json
        """
        response = app_test_client.get("/api/v1/health")
        content_type = response.headers.get("content-type", "")
        assert (
            "application/json" in content_type
        ), f"Expected application/json content type, got {content_type}"

    def test_health_check_includes_required_fields(
        self, app_test_client: TestClient
    ) -> None:
        """
        Test health check response includes all required fields from contract.

        Contract:
            Response must include: status, timestamp, version, database, environment
            Database must include: connected, dialect, pool_size, checked_at
        """
        response = app_test_client.get("/api/v1/health")
        data = response.json()

        # Required top-level fields
        required_fields = ["status", "timestamp", "version", "database", "environment"]
        for field in required_fields:
            assert field in data, f"Response missing required field: {field}"

        # Required database fields
        required_db_fields = ["connected", "dialect", "pool_size", "checked_at"]
        for field in required_db_fields:
            assert (
                field in data["database"]
            ), f"Database object missing required field: {field}"

    def test_health_check_version_format(self, app_test_client: TestClient) -> None:
        """
        Test version follows semantic versioning format.

        Contract:
            version: string matching MAJOR.MINOR.PATCH pattern
        """
        response = app_test_client.get("/api/v1/health")
        data = response.json()

        version = data["version"]
        # Basic semantic version check (e.g., "0.1.0")
        parts = version.split(".")
        assert (
            len(parts) == 3
        ), f"Version must be in MAJOR.MINOR.PATCH format, got {version}"
        for part in parts:
            assert part.isdigit(), f"Version parts must be numeric, got {version}"

    def test_health_check_timestamp_format(self, app_test_client: TestClient) -> None:
        """
        Test timestamp is in ISO 8601 format.

        Contract:
            timestamp: ISO 8601 datetime string
        """
        from datetime import datetime

        response = app_test_client.get("/api/v1/health")
        data = response.json()

        timestamp = data["timestamp"]
        # Verify it can be parsed as ISO 8601
        try:
            parsed = datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
            assert parsed is not None, "Timestamp should be parseable"
        except ValueError as exc:
            pytest.fail(f"Timestamp not in valid ISO 8601 format: {timestamp} - {exc}")

    def test_health_check_database_connected(
        self, app_test_client: TestClient
    ) -> None:
        """
        Test database connection status is properly checked.

        Contract:
            In test environment with valid database, connected should be True
        """
        response = app_test_client.get("/api/v1/health")
        data = response.json()

        # In test environment with properly configured database, should be connected
        assert (
            data["database"]["connected"] is True
        ), "Database should be connected in test environment"

    def test_health_check_environment_value(self, app_test_client: TestClient) -> None:
        """
        Test environment field contains valid value.

        Contract:
            environment: one of "development", "testing", "production"
        """
        response = app_test_client.get("/api/v1/health")
        data = response.json()

        environment = data["environment"]
        assert environment in [
            "development",
            "testing",
            "production",
        ], f"environment must be development/testing/production, got {environment}"
