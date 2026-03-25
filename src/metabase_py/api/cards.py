"""Cards API for Metabase."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from metabase_py.client import AsyncMetabaseClient, MetabaseClient

API_ENDPOINT = "/api/card"


class CardAPI:
    """Synchronous Card API.

    Example:
        >>> client = MetabaseClient(host="...", api_key="...")
        >>> cards = client.cards.list()
        >>> card = client.cards.get(1)
        >>> new_card = client.cards.create(name="My Query", dataset_query={...})
    """

    def __init__(self, client: MetabaseClient) -> None:
        self._client = client

    def list(
        self,
        f: str | None = None,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
    ) -> list[dict[str, Any]]:
        """List all cards.

        Args:
            f: Filter - 'all', 'mine', 'bookmarked', 'database', 'table', 'archived'
            filter: Alternative filter parameter (same as f)
            limit: Maximum number of cards to return
            offset: Offset for pagination

        Returns:
            List of card dictionaries
        """
        params: dict[str, Any] = {}
        if f is not None:
            params["f"] = f
        if filter is not None:
            params["filter"] = filter
        if limit is not None:
            params["limit"] = limit
        if offset is not None:
            params["offset"] = offset

        return self._client.get(API_ENDPOINT, params=params)

    def get(self, card_id: int) -> dict[str, Any]:
        """Get a card by ID.

        Args:
            card_id: Card ID

        Returns:
            Card dictionary
        """
        return self._client.get(f"{API_ENDPOINT}/{card_id}")

    def create(
        self,
        name: str,
        dataset_query: dict[str, Any],
        display: str = "table",
        description: str | None = None,
        collection_id: int | None = None,
        cache_ttl: int | None = None,
        parameters: list[dict[str, Any]] | None = None,
        parameter_mappings: list[dict[str, Any]] | None = None,
        visualization_settings: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Create a new card.

        Args:
            name: Card name (required)
            dataset_query: Query definition (required) - MBQL or native query
            display: Display type - 'table', 'scalar', 'bar', 'line', 'pie', etc.
            description: Card description
            collection_id: Parent collection ID
            cache_ttl: Cache TTL in seconds
            parameters: Dashboard parameters
            parameter_mappings: Parameter mappings
            visualization_settings: Viz configuration

        Returns:
            Created card dictionary
        """
        data: dict[str, Any] = {
            "name": name,
            "dataset_query": dataset_query,
            "display": display,
        }
        if description is not None:
            data["description"] = description
        if collection_id is not None:
            data["collection_id"] = collection_id
        if cache_ttl is not None:
            data["cache_ttl"] = cache_ttl
        if parameters is not None:
            data["parameters"] = parameters
        if parameter_mappings is not None:
            data["parameter_mappings"] = parameter_mappings
        if visualization_settings is not None:
            data["visualization_settings"] = visualization_settings

        return self._client.post(API_ENDPOINT, json=data)

    def update(
        self,
        card_id: int,
        name: str | None = None,
        dataset_query: dict[str, Any] | None = None,
        display: str | None = None,
        description: str | None = None,
        collection_id: int | None = None,
        cache_ttl: int | None = None,
        parameters: list[dict[str, Any]] | None = None,
        parameter_mappings: list[dict[str, Any]] | None = None,
        visualization_settings: dict[str, Any] | None = None,
        archived: bool | None = None,
    ) -> dict[str, Any]:
        """Update a card.

        Args:
            card_id: Card ID
            name: New name
            dataset_query: New query definition
            display: New display type
            description: New description
            collection_id: New collection ID
            cache_ttl: New cache TTL
            parameters: New parameters
            parameter_mappings: New parameter mappings
            visualization_settings: New viz settings
            archived: Whether to archive

        Returns:
            Updated card dictionary
        """
        data: dict[str, Any] = {}
        if name is not None:
            data["name"] = name
        if dataset_query is not None:
            data["dataset_query"] = dataset_query
        if display is not None:
            data["display"] = display
        if description is not None:
            data["description"] = description
        if collection_id is not None:
            data["collection_id"] = collection_id
        if cache_ttl is not None:
            data["cache_ttl"] = cache_ttl
        if parameters is not None:
            data["parameters"] = parameters
        if parameter_mappings is not None:
            data["parameter_mappings"] = parameter_mappings
        if visualization_settings is not None:
            data["visualization_settings"] = visualization_settings
        if archived is not None:
            data["archived"] = archived

        return self._client.put(f"{API_ENDPOINT}/{card_id}", json=data)

    def delete(self, card_id: int) -> dict[str, Any] | None:
        """Delete a card.

        Args:
            card_id: Card ID

        Returns:
            None on success
        """
        return self._client.delete(f"{API_ENDPOINT}/{card_id}")

    def execute(
        self,
        card_id: int,
        parameters: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Execute a card query.

        Args:
            card_id: Card ID to execute
            parameters: Query parameters

        Returns:
            Query result dictionary
        """
        params: dict[str, Any] = {}
        if parameters is not None:
            params["parameters"] = parameters

        return self._client.post(
            f"{API_ENDPOINT}/{card_id}/query",
            json=params if params else None,
        )

    def get_metadata(self, card_id: int) -> dict[str, Any]:
        """Get card query metadata.

        Args:
            card_id: Card ID

        Returns:
            Card metadata dictionary
        """
        return self._client.get(f"{API_ENDPOINT}/{card_id}/query_metadata")

    def copy(self, card_id: int) -> dict[str, Any]:
        """Copy a card.

        Args:
            card_id: Card ID to copy

        Returns:
            New card dictionary
        """
        return self._client.post(f"{API_ENDPOINT}/{card_id}/copy")


class AsyncCardAPI:
    """Asynchronous Card API."""

    def __init__(self, client: AsyncMetabaseClient) -> None:
        self._client = client

    async def list(
        self,
        f: str | None = None,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
    ) -> list[dict[str, Any]]:
        """List all cards."""
        params: dict[str, Any] = {}
        if f is not None:
            params["f"] = f
        if filter is not None:
            params["filter"] = filter
        if limit is not None:
            params["limit"] = limit
        if offset is not None:
            params["offset"] = offset

        return await self._client.get(API_ENDPOINT, params=params)

    async def get(self, card_id: int) -> dict[str, Any]:
        """Get a card by ID."""
        return await self._client.get(f"{API_ENDPOINT}/{card_id}")

    async def create(
        self,
        name: str,
        dataset_query: dict[str, Any],
        display: str = "table",
        description: str | None = None,
        collection_id: int | None = None,
        cache_ttl: int | None = None,
        parameters: list[dict[str, Any]] | None = None,
        parameter_mappings: list[dict[str, Any]] | None = None,
        visualization_settings: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Create a new card."""
        data: dict[str, Any] = {
            "name": name,
            "dataset_query": dataset_query,
            "display": display,
        }
        if description is not None:
            data["description"] = description
        if collection_id is not None:
            data["collection_id"] = collection_id
        if cache_ttl is not None:
            data["cache_ttl"] = cache_ttl
        if parameters is not None:
            data["parameters"] = parameters
        if parameter_mappings is not None:
            data["parameter_mappings"] = parameter_mappings
        if visualization_settings is not None:
            data["visualization_settings"] = visualization_settings

        return await self._client.post(API_ENDPOINT, json=data)

    async def update(
        self,
        card_id: int,
        name: str | None = None,
        dataset_query: dict[str, Any] | None = None,
        display: str | None = None,
        description: str | None = None,
        collection_id: int | None = None,
        cache_ttl: int | None = None,
        parameters: list[dict[str, Any]] | None = None,
        parameter_mappings: list[dict[str, Any]] | None = None,
        visualization_settings: dict[str, Any] | None = None,
        archived: bool | None = None,
    ) -> dict[str, Any]:
        """Update a card."""
        data: dict[str, Any] = {}
        if name is not None:
            data["name"] = name
        if dataset_query is not None:
            data["dataset_query"] = dataset_query
        if display is not None:
            data["display"] = display
        if description is not None:
            data["description"] = description
        if collection_id is not None:
            data["collection_id"] = collection_id
        if cache_ttl is not None:
            data["cache_ttl"] = cache_ttl
        if parameters is not None:
            data["parameters"] = parameters
        if parameter_mappings is not None:
            data["parameter_mappings"] = parameter_mappings
        if visualization_settings is not None:
            data["visualization_settings"] = visualization_settings
        if archived is not None:
            data["archived"] = archived

        return await self._client.put(f"{API_ENDPOINT}/{card_id}", json=data)

    async def delete(self, card_id: int) -> dict[str, Any] | None:
        """Delete a card."""
        return await self._client.delete(f"{API_ENDPOINT}/{card_id}")

    async def execute(
        self,
        card_id: int,
        parameters: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Execute a card query."""
        params: dict[str, Any] = {}
        if parameters is not None:
            params["parameters"] = parameters

        return await self._client.post(
            f"{API_ENDPOINT}/{card_id}/query",
            json=params if params else None,
        )

    async def get_metadata(self, card_id: int) -> dict[str, Any]:
        """Get card query metadata."""
        return await self._client.get(f"{API_ENDPOINT}/{card_id}/query_metadata")

    async def copy(self, card_id: int) -> dict[str, Any]:
        """Copy a card."""
        return await self._client.post(f"{API_ENDPOINT}/{card_id}/copy")
