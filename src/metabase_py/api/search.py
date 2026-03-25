"""Search API for Metabase."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from metabase_py.client import AsyncMetabaseClient, MetabaseClient

API_ENDPOINT = "/api/search"


class SearchAPI:
    """Synchronous Search API.

    Search for cards, dashboards, collections, databases, tables, segments, and metrics.

    Example:
        >>> client = MetabaseClient(host="...", api_key="...")
        >>> results = client.search.search(q="orders")
        >>> results = client.search.search(models=["card", "dashboard"])
    """

    def __init__(self, client: MetabaseClient) -> None:
        self._client = client

    def search(
        self,
        q: str | None = None,
        models: list[str] | None = None,
        filter_items_in_personal_subcollection: bool | None = None,
        sort_column: str | None = None,
        sort_direction: str | None = None,
        search_official_collections: str | None = None,
    ) -> list[dict[str, Any]]:
        """Search for items.

        Args:
            q: Search query string
            models: List of model types to search
                (card, dashboard, collection, database, table, segment, metric)
            filter_items_in_personal_subcollection: Include items in personal subcollections
            sort_column: Column to sort by (relevance, name, created_at, updated_at)
            sort_direction: Sort direction (asc, desc)
            search_official_collections: Include official collections (true, false, only)

        Returns:
            List of search result dictionaries
        """
        params: dict[str, Any] = {}
        if q is not None:
            params["q"] = q
        if models is not None:
            params["models"] = ",".join(models) if models else None
        if filter_items_in_personal_subcollection is not None:
            params["filter_items_in_personal_subcollection"] = (
                filter_items_in_personal_subcollection
            )
        if sort_column is not None:
            params["sort_column"] = sort_column
        if sort_direction is not None:
            params["sort_direction"] = sort_direction
        if search_official_collections is not None:
            params["search_official_collections"] = search_official_collections

        return self._client.get(API_ENDPOINT, params=params)

    def get_item(self, model: str, model_id: int) -> dict[str, Any]:
        """Get a single search item.

        Args:
            model: Model type (card, dashboard, collection, etc.)
            model_id: ID of the item

        Returns:
            Item dictionary
        """
        return self._client.get(f"{API_ENDPOINT}/{model}/{model_id}")


class AsyncSearchAPI:
    """Asynchronous Search API."""

    def __init__(self, client: AsyncMetabaseClient) -> None:
        self._client = client

    async def search(
        self,
        q: str | None = None,
        models: list[str] | None = None,
        filter_items_in_personal_subcollection: bool | None = None,
        sort_column: str | None = None,
        sort_direction: str | None = None,
        search_official_collections: str | None = None,
    ) -> list[dict[str, Any]]:
        """Search for items."""
        params: dict[str, Any] = {}
        if q is not None:
            params["q"] = q
        if models is not None:
            params["models"] = ",".join(models) if models else None
        if filter_items_in_personal_subcollection is not None:
            params["filter_items_in_personal_subcollection"] = (
                filter_items_in_personal_subcollection
            )
        if sort_column is not None:
            params["sort_column"] = sort_column
        if sort_direction is not None:
            params["sort_direction"] = sort_direction
        if search_official_collections is not None:
            params["search_official_collections"] = search_official_collections

        return await self._client.get(API_ENDPOINT, params=params)

    async def get_item(self, model: str, model_id: int) -> dict[str, Any]:
        """Get a single search item."""
        return await self._client.get(f"{API_ENDPOINT}/{model}/{model_id}")
