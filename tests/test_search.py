"""Tests for Search API."""

import pytest
import respx
from httpx import Response

from metabase_py import AsyncMetabaseClient, MetabaseClient


class TestSearchAPI:
    """Tests for synchronous Search API."""

    def test_search_basic(self, respx_mock, host: str, api_key: str) -> None:
        """Test basic search."""
        route = respx.get(f"{host}/api/search").mock(
            return_value=Response(
                200,
                json=[
                    {"id": 1, "name": "Test Card", "model": "card"},
                    {"id": 2, "name": "Test Dashboard", "model": "dashboard"},
                ],
            )
        )

        client = MetabaseClient(host=host, api_key=api_key)
        results = client.search.search(q="test")

        assert len(results) == 2
        assert results[0]["name"] == "Test Card"
        assert results[1]["name"] == "Test Dashboard"
        assert route.call_count == 1

    def test_search_with_models(self, respx_mock, host: str, api_key: str) -> None:
        """Test search with model filter."""
        route = respx.get(f"{host}/api/search").mock(
            return_value=Response(
                200,
                json=[
                    {"id": 1, "name": "Orders", "model": "card"},
                ],
            )
        )

        client = MetabaseClient(host=host, api_key=api_key)
        results = client.search.search(q="orders", models=["card", "dashboard"])

        assert len(results) == 1
        assert results[0]["model"] == "card"

    def test_search_empty(self, respx_mock, host: str, api_key: str) -> None:
        """Test search with no results."""
        route = respx.get(f"{host}/api/search").mock(return_value=Response(200, json=[]))

        client = MetabaseClient(host=host, api_key=api_key)
        results = client.search.search(q="nonexistent")

        assert len(results) == 0

    def test_get_item(self, respx_mock, host: str, api_key: str) -> None:
        """Test getting a single search item."""
        route = respx.get(f"{host}/api/search/card/1").mock(
            return_value=Response(200, json={"id": 1, "name": "Test Card", "model": "card"})
        )

        client = MetabaseClient(host=host, api_key=api_key)
        result = client.search.get_item("card", 1)

        assert result["id"] == 1
        assert result["name"] == "Test Card"


class TestAsyncSearchAPI:
    """Tests for asynchronous Search API."""

    @pytest.mark.asyncio
    async def test_search_basic(self, respx_mock, host: str, api_key: str) -> None:
        """Test basic async search."""
        route = respx.get(f"{host}/api/search").mock(
            return_value=Response(
                200,
                json=[
                    {"id": 1, "name": "Test Card", "model": "card"},
                ],
            )
        )

        client = AsyncMetabaseClient(host=host, api_key=api_key)
        results = await client.search.search(q="test")

        assert len(results) == 1
        assert results[0]["name"] == "Test Card"
        assert route.call_count == 1
