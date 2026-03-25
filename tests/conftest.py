"""Pytest configuration and fixtures for metabase-py tests."""

from __future__ import annotations

import pytest
import respx

from metabase_py import AsyncMetabaseClient, MetabaseClient


@pytest.fixture
def host() -> str:
    """Base URL for Metabase instance."""
    return "http://localhost:3000"


@pytest.fixture
def api_key() -> str:
    """Test API key."""
    return "test-api-key-12345"


@pytest.fixture
def client(host: str, api_key: str) -> MetabaseClient:
    """Synchronous client with API key auth."""
    return MetabaseClient(host=host, api_key=api_key)


@pytest.fixture
def async_client(host: str, api_key: str) -> AsyncMetabaseClient:
    """Asynchronous client with API key auth."""
    return AsyncMetabaseClient(host=host, api_key=api_key)


@pytest.fixture
def session_client(host: str) -> MetabaseClient:
    """Synchronous client with session auth."""
    return MetabaseClient(host=host, username="admin@metabase.com", password="password")


@pytest.fixture
def mock_dashboard() -> dict:
    """Sample dashboard data."""
    return {
        "id": 1,
        "name": "Test Dashboard",
        "description": "A test dashboard",
        "collection_id": None,
        "parameters": [],
        "cache_ttl": None,
        "created_at": "2024-01-01T00:00:00Z",
        "updated_at": "2024-01-01T00:00:00Z",
    }


@pytest.fixture
def mock_dashboards(mock_dashboard: dict) -> list[dict]:
    """Sample dashboards list."""
    return [
        mock_dashboard,
        {**mock_dashboard, "id": 2, "name": "Dashboard 2"},
        {**mock_dashboard, "id": 3, "name": "Dashboard 3"},
    ]


@pytest.fixture
def mock_card() -> dict:
    """Sample card data."""
    return {
        "id": 1,
        "name": "Test Card",
        "description": "A test card",
        "display": "table",
        "dataset_query": {
            "type": "query",
            "query": {"source-table": 1},
        },
        "visualization_settings": {},
        "collection_id": None,
        "cache_ttl": None,
        "created_at": "2024-01-01T00:00:00Z",
        "updated_at": "2024-01-01T00:00:00Z",
    }


@pytest.fixture
def mock_collection() -> dict:
    """Sample collection data."""
    return {
        "id": 1,
        "name": "Test Collection",
        "description": "A test collection",
        "color": "#509EE3",
        "parent_id": None,
        "authority_level": None,
    }


@pytest.fixture
def mock_database() -> dict:
    """Sample database data."""
    return {
        "id": 1,
        "name": "Test Database",
        "description": "A test database",
        "db_engine": "postgres",
        "is_sample": False,
    }


@pytest.fixture
def mock_table() -> dict:
    """Sample table data."""
    return {
        "id": 1,
        "name": "orders",
        "display_name": "Orders",
        "schema": "public",
        "database_id": 1,
        "is_active": True,
    }


@pytest.fixture
def mock_user() -> dict:
    """Sample user data."""
    return {
        "id": 1,
        "first_name": "Test",
        "last_name": "User",
        "email": "test@example.com",
        "common_name": "Test User",
        "is_superuser": False,
    }


@pytest.fixture
def mock_query_result() -> dict:
    """Sample query result."""
    return {
        "status": "completed",
        "data": {
            "rows": [["order 1"], ["order 2"]],
            "cols": [{"name": "id"}, {"name": "total"}],
        },
    }


@pytest.fixture
def respx_mock():
    """Enable respx mocking."""
    with respx.mock:
        yield
