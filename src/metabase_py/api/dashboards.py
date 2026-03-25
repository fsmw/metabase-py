"""Dashboards API for Metabase."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from metabase_py.client import AsyncMetabaseClient, MetabaseClient

API_ENDPOINT = "/api/dashboard"


class DashboardAPI:
    """Synchronous Dashboard API.

    Example:
        >>> client = MetabaseClient(host="...", api_key="...")
        >>> dashboards = client.dashboards.list()
        >>> dashboard = client.dashboards.get(1)
        >>> new_dash = client.dashboards.create(name="My Dashboard")
    """

    def __init__(self, client: MetabaseClient) -> None:
        self._client = client

    def list(
        self,
        f: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
    ) -> list[dict[str, Any]]:
        """List all dashboards.

        Args:
            f: Filter - 'all' (default), 'mine', 'bookmarked', 'database', 'table', 'archived'
            limit: Maximum number of dashboards to return
            offset: Offset for pagination

        Returns:
            List of dashboard dictionaries
        """
        params: dict[str, Any] = {}
        if f is not None:
            params["f"] = f
        if limit is not None:
            params["limit"] = limit
        if offset is not None:
            params["offset"] = offset

        return self._client.get(API_ENDPOINT, params=params)

    def get(self, dashboard_id: int, include_cards: bool = False) -> dict[str, Any]:
        """Get a dashboard by ID.

        Args:
            dashboard_id: Dashboard ID
            include_cards: Whether to include cards (default False)

        Returns:
            Dashboard dictionary with optional 'cards' key
        """
        params = {"include_cards": include_cards} if include_cards else None
        return self._client.get(f"{API_ENDPOINT}/{dashboard_id}", params=params)

    def create(
        self,
        name: str,
        description: str | None = None,
        collection_id: int | None = None,
        parameters: list[dict[str, Any]] | None = None,
        cache_ttl: int | None = None,
    ) -> dict[str, Any]:
        """Create a new dashboard.

        Args:
            name: Dashboard name (required)
            description: Dashboard description
            collection_id: Parent collection ID
            parameters: Dashboard parameters (filters)
            cache_ttl: Cache TTL in seconds

        Returns:
            Created dashboard dictionary
        """
        data: dict[str, Any] = {"name": name}
        if description is not None:
            data["description"] = description
        if collection_id is not None:
            data["collection_id"] = collection_id
        if parameters is not None:
            data["parameters"] = parameters
        if cache_ttl is not None:
            data["cache_ttl"] = cache_ttl

        return self._client.post(API_ENDPOINT, json=data)

    def update(
        self,
        dashboard_id: int,
        name: str | None = None,
        description: str | None = None,
        collection_id: int | None = None,
        parameters: list[dict[str, Any]] | None = None,
        cache_ttl: int | None = None,
        archived: bool | None = None,
    ) -> dict[str, Any]:
        """Update a dashboard.

        Args:
            dashboard_id: Dashboard ID
            name: New name
            description: New description
            collection_id: New collection ID
            parameters: New parameters
            cache_ttl: New cache TTL
            archived: Whether to archive

        Returns:
            Updated dashboard dictionary
        """
        data: dict[str, Any] = {}
        if name is not None:
            data["name"] = name
        if description is not None:
            data["description"] = description
        if collection_id is not None:
            data["collection_id"] = collection_id
        if parameters is not None:
            data["parameters"] = parameters
        if cache_ttl is not None:
            data["cache_ttl"] = cache_ttl
        if archived is not None:
            data["archived"] = archived

        return self._client.put(f"{API_ENDPOINT}/{dashboard_id}", json=data)

    def delete(self, dashboard_id: int) -> dict[str, Any] | None:
        """Delete a dashboard.

        Args:
            dashboard_id: Dashboard ID

        Returns:
            None on success
        """
        return self._client.delete(f"{API_ENDPOINT}/{dashboard_id}")

    def copy(self, dashboard_id: int) -> dict[str, Any]:
        """Copy a dashboard.

        Args:
            dashboard_id: Dashboard ID to copy

        Returns:
            New dashboard dictionary
        """
        return self._client.post(f"{API_ENDPOINT}/{dashboard_id}/copy")

    def add_card(
        self,
        dashboard_id: int,
        card_id: int,
        *,
        parameter_id: str | None = None,
        parameter_mappings: list[dict[str, Any]] | None = None,
        series: list[int] | None = None,
    ) -> dict[str, Any]:
        """Add a card to a dashboard.

        Args:
            dashboard_id: Dashboard ID
            card_id: Card ID to add
            parameter_id: Parameter ID to connect
            parameter_mappings: Parameter mappings
            series: Additional card IDs for series

        Returns:
            Updated dashboard cards info
        """
        data: dict[str, Any] = {
            "cardId": card_id,
        }
        if parameter_id is not None:
            data["parameterId"] = parameter_id
        if parameter_mappings is not None:
            data["parameterMappings"] = parameter_mappings
        if series is not None:
            data["series"] = series

        return self._client.put(
            f"{API_ENDPOINT}/{dashboard_id}/cards",
            json={"cards": [data]},
        )

    def remove_card(self, dashboard_id: int, dashcard_id: int) -> dict[str, Any]:
        """Remove a card from a dashboard.

        Args:
            dashboard_id: Dashboard ID
            dashcard_id: Dashboard card ID to remove

        Returns:
            Updated dashboard cards info
        """
        return self._client.put(
            f"{API_ENDPOINT}/{dashboard_id}/cards",
            json={"cards": [{"id": dashcard_id, "isRemoved": True}]},
        )


class AsyncDashboardAPI:
    """Asynchronous Dashboard API.

    Example:
        >>> async with AsyncMetabaseClient(host="...", api_key="...") as client:
        >>>     dashboards = await client.dashboards.list()
    """

    def __init__(self, client: AsyncMetabaseClient) -> None:
        self._client = client

    async def list(
        self,
        f: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
    ) -> list[dict[str, Any]]:
        """List all dashboards."""
        params: dict[str, Any] = {}
        if f is not None:
            params["f"] = f
        if limit is not None:
            params["limit"] = limit
        if offset is not None:
            params["offset"] = offset

        return await self._client.get(API_ENDPOINT, params=params)

    async def get(self, dashboard_id: int, include_cards: bool = False) -> dict[str, Any]:
        """Get a dashboard by ID."""
        params = {"include_cards": include_cards} if include_cards else None
        return await self._client.get(f"{API_ENDPOINT}/{dashboard_id}", params=params)

    async def create(
        self,
        name: str,
        description: str | None = None,
        collection_id: int | None = None,
        parameters: list[dict[str, Any]] | None = None,
        cache_ttl: int | None = None,
    ) -> dict[str, Any]:
        """Create a new dashboard."""
        data: dict[str, Any] = {"name": name}
        if description is not None:
            data["description"] = description
        if collection_id is not None:
            data["collection_id"] = collection_id
        if parameters is not None:
            data["parameters"] = parameters
        if cache_ttl is not None:
            data["cache_ttl"] = cache_ttl

        return await self._client.post(API_ENDPOINT, json=data)

    async def update(
        self,
        dashboard_id: int,
        name: str | None = None,
        description: str | None = None,
        collection_id: int | None = None,
        parameters: list[dict[str, Any]] | None = None,
        cache_ttl: int | None = None,
        archived: bool | None = None,
    ) -> dict[str, Any]:
        """Update a dashboard."""
        data: dict[str, Any] = {}
        if name is not None:
            data["name"] = name
        if description is not None:
            data["description"] = description
        if collection_id is not None:
            data["collection_id"] = collection_id
        if parameters is not None:
            data["parameters"] = parameters
        if cache_ttl is not None:
            data["cache_ttl"] = cache_ttl
        if archived is not None:
            data["archived"] = archived

        return await self._client.put(f"{API_ENDPOINT}/{dashboard_id}", json=data)

    async def delete(self, dashboard_id: int) -> dict[str, Any] | None:
        """Delete a dashboard."""
        return await self._client.delete(f"{API_ENDPOINT}/{dashboard_id}")

    async def copy(self, dashboard_id: int) -> dict[str, Any]:
        """Copy a dashboard."""
        return await self._client.post(f"{API_ENDPOINT}/{dashboard_id}/copy")
