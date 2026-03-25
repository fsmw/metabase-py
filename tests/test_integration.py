"""Integration tests for metabase-py.

These tests require a running Metabase instance and are skipped by default.
To run integration tests:

1. Start a Metabase instance:
   docker run -d -p 3000:3000 -e MB_DB_TYPE=h2 -e MB_DB_H2_DBFILE=/tmp/metabase.db metabase/metabase

2. Create a .env file with your credentials:
   cp .env.example .env
   # Edit .env with your METABASE_API_KEY

3. Run tests:
   pytest tests/test_integration.py -v

Environment variables can also be set directly:
   METABASE_HOST=http://localhost:3000
   METABASE_API_KEY=your_key
"""

from __future__ import annotations

import os
from pathlib import Path

import pytest
from dotenv import load_dotenv

from metabase_py import AsyncMetabaseClient, MetabaseClient
from metabase_py.exceptions import NotFoundError, PermissionError


pytestmark = pytest.mark.integration


def get_integration_config() -> tuple[str, str]:
    """Get integration test configuration from .env file or environment."""
    env_path = Path(__file__).parent.parent / ".env"
    if env_path.exists():
        load_dotenv(env_path)

    host = os.environ.get("METABASE_HOST", "http://localhost:3000")
    api_key = os.environ.get("METABASE_API_KEY", "")
    return host, api_key


def unwrap_paginated_response(response):
    """Unwrap paginated API responses to return the data list."""
    if isinstance(response, dict) and "data" in response:
        return response["data"]
    return response


class TestDashboardsIntegration:
    """Integration tests for Dashboard API."""

    @pytest.fixture
    def client(self) -> MetabaseClient:
        """Create client for integration tests."""
        host, api_key = get_integration_config()
        if not api_key:
            pytest.skip("No API key provided for integration tests")
        return MetabaseClient(host=host, api_key=api_key)

    def test_list_dashboards(self, client: MetabaseClient) -> None:
        """Test listing dashboards."""
        dashboards = client.dashboards.list()
        assert isinstance(dashboards, list)

    def test_create_and_delete_dashboard(self, client: MetabaseClient) -> None:
        """Test creating and deleting a dashboard."""
        dashboard = client.dashboards.create(name="Test Dashboard")
        assert dashboard["name"] == "Test Dashboard"
        assert "id" in dashboard

        result = client.dashboards.delete(dashboard["id"])
        assert result is None

    def test_get_nonexistent_dashboard(self, client: MetabaseClient) -> None:
        """Test getting a nonexistent dashboard raises NotFoundError."""
        with pytest.raises(NotFoundError):
            client.dashboards.get(999999999)


class TestCardsIntegration:
    """Integration tests for Card API."""

    @pytest.fixture
    def client(self) -> MetabaseClient:
        """Create client for integration tests."""
        host, api_key = get_integration_config()
        if not api_key:
            pytest.skip("No API key provided for integration tests")
        return MetabaseClient(host=host, api_key=api_key)

    def test_list_cards(self, client: MetabaseClient) -> None:
        """Test listing cards."""
        cards = client.cards.list()
        assert isinstance(cards, list)


class TestCollectionsIntegration:
    """Integration tests for Collection API."""

    @pytest.fixture
    def client(self) -> MetabaseClient:
        """Create client for integration tests."""
        host, api_key = get_integration_config()
        if not api_key:
            pytest.skip("No API key provided for integration tests")
        return MetabaseClient(host=host, api_key=api_key)

    def test_list_collections(self, client: MetabaseClient) -> None:
        """Test listing collections."""
        collections = client.collections.list()
        collections_data = unwrap_paginated_response(collections)
        assert isinstance(collections_data, list)
        assert len(collections_data) > 0

    def test_get_root_collection(self, client: MetabaseClient) -> None:
        """Test getting root collection."""
        root = client.collections.get(1)
        assert "id" in root or "name" in root


class TestDatabasesIntegration:
    """Integration tests for Database API."""

    @pytest.fixture
    def client(self) -> MetabaseClient:
        """Create client for integration tests."""
        host, api_key = get_integration_config()
        if not api_key:
            pytest.skip("No API key provided for integration tests")
        return MetabaseClient(host=host, api_key=api_key)

    def test_list_databases(self, client: MetabaseClient) -> None:
        """Test listing databases."""
        result = client.databases.list()
        databases = unwrap_paginated_response(result)
        assert isinstance(databases, list)


class TestUsersIntegration:
    """Integration tests for User API."""

    @pytest.fixture
    def client(self) -> MetabaseClient:
        """Create client for integration tests."""
        host, api_key = get_integration_config()
        if not api_key:
            pytest.skip("No API key provided for integration tests")
        return MetabaseClient(host=host, api_key=api_key)

    def test_list_users(self, client: MetabaseClient) -> None:
        """Test listing users.

        Note: This may fail if API key lacks user management permissions.
        """
        try:
            result = client.users.list()
            users = unwrap_paginated_response(result)
            assert isinstance(users, list)
            assert len(users) > 0
        except PermissionError:
            pytest.skip("API key lacks user management permissions")

    def test_get_current_user(self, client: MetabaseClient) -> None:
        """Test getting current user."""
        user = client.users.me()
        assert "id" in user
        assert "email" in user

    def test_get_user_by_id(self, client: MetabaseClient) -> None:
        """Test getting user by ID.

        Note: This may fail if API key lacks user management permissions.
        """
        try:
            user = client.users.get(1)
            assert "id" in user
            assert "email" in user
        except PermissionError:
            pytest.skip("API key lacks user management permissions")


class TestSearchIntegration:
    """Integration tests for Search API."""

    @pytest.fixture
    def client(self) -> MetabaseClient:
        """Create client for integration tests."""
        host, api_key = get_integration_config()
        if not api_key:
            pytest.skip("No API key provided for integration tests")
        return MetabaseClient(host=host, api_key=api_key)

    def test_search_all(self, client: MetabaseClient) -> None:
        """Test basic search."""
        result = client.search.search()
        data = unwrap_paginated_response(result)
        assert isinstance(data, list)

    def test_search_with_query(self, client: MetabaseClient) -> None:
        """Test search with query."""
        result = client.search.search(q="test")
        data = unwrap_paginated_response(result)
        assert isinstance(data, list)


class TestPermissionsIntegration:
    """Integration tests for Permissions API."""

    @pytest.fixture
    def client(self) -> MetabaseClient:
        """Create client for integration tests."""
        host, api_key = get_integration_config()
        if not api_key:
            pytest.skip("No API key provided for integration tests")
        return MetabaseClient(host=host, api_key=api_key)

    def test_list_groups(self, client: MetabaseClient) -> None:
        """Test listing user groups.

        Note: This may fail if API key lacks permissions management permissions.
        """
        try:
            groups = client.permissions.list_groups()
            assert isinstance(groups, list)
            assert len(groups) >= 1
        except PermissionError:
            pytest.skip("API key lacks permissions management permissions")

    def test_get_graph(self, client: MetabaseClient) -> None:
        """Test getting permissions graph.

        Note: This may fail if API key lacks permissions management permissions.
        """
        try:
            graph = client.permissions.get_graph()
            assert "groups" in graph
            assert "revision" in graph
        except PermissionError:
            pytest.skip("API key lacks permissions management permissions")


class TestAsyncIntegration:
    """Integration tests for async client."""

    @pytest.fixture
    def async_client(self) -> AsyncMetabaseClient:
        """Create async client for integration tests."""
        host, api_key = get_integration_config()
        if not api_key:
            pytest.skip("No API key provided for integration tests")
        return AsyncMetabaseClient(host=host, api_key=api_key)

    @pytest.mark.asyncio
    async def test_async_list_dashboards(self, async_client: AsyncMetabaseClient) -> None:
        """Test async listing dashboards."""
        dashboards = await async_client.dashboards.list()
        assert isinstance(dashboards, list)

    @pytest.mark.asyncio
    async def test_async_list_users(self, async_client: AsyncMetabaseClient) -> None:
        """Test async listing users.

        Note: This may fail if API key lacks user management permissions.
        """
        try:
            result = await async_client.users.list()
            users = unwrap_paginated_response(result)
            assert isinstance(users, list)
        except PermissionError:
            pytest.skip("API key lacks user management permissions")
