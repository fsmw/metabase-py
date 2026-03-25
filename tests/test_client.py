"""Tests for metabase_py.client module."""

import pytest
import respx
from httpx import Response

from metabase_py import AsyncMetabaseClient, MetabaseClient
from metabase_py.exceptions import (
    AuthenticationError,
    NotFoundError,
    PermissionError,
    RateLimitError,
    ServerError,
    ValidationError,
)


class TestMetabaseClient:
    """Tests for MetabaseClient class."""

    def test_create_with_api_key(self, host: str, api_key: str) -> None:
        """Test creating client with API key."""
        client = MetabaseClient(host=host, api_key=api_key)
        assert client.config.host == host
        assert client.config.api_key == api_key

    def test_host_trailing_slash_stripped(self) -> None:
        """Test that trailing slash is stripped from host."""
        client = MetabaseClient(host="http://localhost:3000/", api_key="key")
        assert client.config.host == "http://localhost:3000"

    def test_context_manager(self, host: str, api_key: str) -> None:
        """Test client as context manager."""
        with MetabaseClient(host=host, api_key=api_key) as client:
            assert client.config.api_key == api_key

    def test_close(self, host: str, api_key: str) -> None:
        """Test closing client."""
        client = MetabaseClient(host=host, api_key=api_key)
        client.close()

    def test_api_modules_attached(self, client: MetabaseClient) -> None:
        """Test that all API modules are attached."""
        assert hasattr(client, "dashboards")
        assert hasattr(client, "cards")
        assert hasattr(client, "collections")
        assert hasattr(client, "databases")
        assert hasattr(client, "tables")
        assert hasattr(client, "fields")
        assert hasattr(client, "users")
        assert hasattr(client, "queries")


class TestClientResponseHandling:
    """Tests for client response handling."""

    def test_successful_response(self, host: str, api_key: str, respx_mock) -> None:
        """Test handling successful response."""
        route = respx.get(f"{host}/api/dashboard").mock(
            return_value=Response(200, json=[{"id": 1, "name": "Test"}])
        )
        client = MetabaseClient(host=host, api_key=api_key)
        result = client.get("/api/dashboard")
        assert result == [{"id": 1, "name": "Test"}]

    def test_empty_response(self, host: str, api_key: str, respx_mock) -> None:
        """Test handling empty response."""
        route = respx.delete(f"{host}/api/dashboard/1").mock(
            return_value=Response(204, content=b"")
        )
        client = MetabaseClient(host=host, api_key=api_key)
        result = client.delete("/api/dashboard/1")
        assert result is None

    def test_404_not_found(self, host: str, api_key: str, respx_mock) -> None:
        """Test 404 error handling."""
        route = respx.get(f"{host}/api/dashboard/999").mock(
            return_value=Response(404, json={"message": "Not found"})
        )
        client = MetabaseClient(host=host, api_key=api_key)
        with pytest.raises(NotFoundError):
            client.get("/api/dashboard/999")

    def test_401_authentication_error(self, host: str, api_key: str, respx_mock) -> None:
        """Test 401 error handling."""
        route = respx.get(f"{host}/api/dashboard").mock(
            return_value=Response(401, json={"message": "Unauthorized"})
        )
        client = MetabaseClient(host=host, api_key=api_key)
        with pytest.raises(AuthenticationError):
            client.get("/api/dashboard")

    def test_403_permission_error(self, host: str, api_key: str, respx_mock) -> None:
        """Test 403 error handling."""
        route = respx.get(f"{host}/api/dashboard").mock(
            return_value=Response(403, json={"message": "Permission denied"})
        )
        client = MetabaseClient(host=host, api_key=api_key)
        with pytest.raises(PermissionError):
            client.get("/api/dashboard")

    def test_400_validation_error(self, host: str, api_key: str, respx_mock) -> None:
        """Test 400 error handling."""
        route = respx.post(f"{host}/api/dashboard").mock(
            return_value=Response(400, json={"message": "Name is required"})
        )
        client = MetabaseClient(host=host, api_key=api_key)
        with pytest.raises(ValidationError):
            client.post("/api/dashboard", json={"name": ""})

    def test_429_rate_limit_error(self, host: str, api_key: str, respx_mock) -> None:
        """Test 429 error handling."""
        route = respx.get(f"{host}/api/dashboard").mock(
            return_value=Response(429, json={"message": "Rate limit"})
        )
        client = MetabaseClient(host=host, api_key=api_key)
        with pytest.raises(RateLimitError):
            client.get("/api/dashboard")

    def test_500_server_error(self, host: str, api_key: str, respx_mock) -> None:
        """Test 500 error handling."""
        route = respx.get(f"{host}/api/dashboard").mock(
            return_value=Response(500, json={"message": "Internal error"})
        )
        client = MetabaseClient(host=host, api_key=api_key)
        with pytest.raises(ServerError):
            client.get("/api/dashboard")


class TestAsyncMetabaseClient:
    """Tests for AsyncMetabaseClient class."""

    def test_create_with_api_key(self, host: str, api_key: str) -> None:
        """Test creating async client with API key."""
        client = AsyncMetabaseClient(host=host, api_key=api_key)
        assert client.config.host == host
        assert client.config.api_key == api_key

    def test_api_modules_attached(self, async_client: AsyncMetabaseClient) -> None:
        """Test that all API modules are attached."""
        assert hasattr(async_client, "dashboards")
        assert hasattr(async_client, "cards")
        assert hasattr(async_client, "collections")
        assert hasattr(async_client, "databases")
        assert hasattr(async_client, "tables")
        assert hasattr(async_client, "fields")
        assert hasattr(async_client, "users")
        assert hasattr(async_client, "queries")
