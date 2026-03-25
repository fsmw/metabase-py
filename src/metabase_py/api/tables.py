"""Tables API for Metabase."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from metabase_py.client import AsyncMetabaseClient, MetabaseClient

API_ENDPOINT = "/api/table"


class TableAPI:
    """Synchronous Table API.

    Example:
        >>> client = MetabaseClient(host="...", api_key="...")
        >>> tables = client.tables.list()
        >>> table = client.tables.get(1)
        >>> fields = client.tables.get_fields(1)
    """

    def __init__(self, client: MetabaseClient) -> None:
        self._client = client

    def list(self, include_cards: bool = False) -> list[dict[str, Any]]:
        """List all tables.

        Args:
            include_cards: Include saved questions (default False)

        Returns:
            List of table dictionaries
        """
        params = {"include_cards": include_cards} if include_cards else None
        return self._client.get(API_ENDPOINT, params=params)

    def get(self, table_id: int) -> dict[str, Any]:
        """Get a table by ID.

        Args:
            table_id: Table ID

        Returns:
            Table dictionary
        """
        return self._client.get(f"{API_ENDPOINT}/{table_id}")

    def get_query_metadata(self, table_id: int) -> dict[str, Any]:
        """Get table query metadata.

        Args:
            table_id: Table ID

        Returns:
            Table metadata dictionary with 'fields' list
        """
        return self._client.get(f"{API_ENDPOINT}/{table_id}/query_metadata")

    def get_fields(self, table_id: int) -> list[dict[str, Any]]:
        """Get fields (columns) for a table.

        Args:
            table_id: Table ID

        Returns:
            List of field dictionaries
        """
        return self._client.get(f"{API_ENDPOINT}/{table_id}/fields")

    def update(
        self,
        table_id: int,
        display_name: str | None = None,
        caveats: str | None = None,
        points_of_interest: str | None = None,
        is_active: bool | None = None,
    ) -> dict[str, Any]:
        """Update a table.

        Args:
            table_id: Table ID
            display_name: New display name
            caveats: Caveats text
            points_of_interest: Points of interest text
            is_active: Whether table is active

        Returns:
            Updated table dictionary
        """
        data: dict[str, Any] = {}
        if display_name is not None:
            data["display_name"] = display_name
        if caveats is not None:
            data["caveats"] = caveats
        if points_of_interest is not None:
            data["points_of_interest"] = points_of_interest
        if is_active is not None:
            data["is_active"] = is_active

        return self._client.put(f"{API_ENDPOINT}/{table_id}", json=data)


class AsyncTableAPI:
    """Asynchronous Table API."""

    def __init__(self, client: AsyncMetabaseClient) -> None:
        self._client = client

    async def list(self, include_cards: bool = False) -> list[dict[str, Any]]:
        """List all tables."""
        params = {"include_cards": include_cards} if include_cards else None
        return await self._client.get(API_ENDPOINT, params=params)

    async def get(self, table_id: int) -> dict[str, Any]:
        """Get a table by ID."""
        return await self._client.get(f"{API_ENDPOINT}/{table_id}")

    async def get_query_metadata(self, table_id: int) -> dict[str, Any]:
        """Get table query metadata."""
        return await self._client.get(f"{API_ENDPOINT}/{table_id}/query_metadata")

    async def get_fields(self, table_id: int) -> list[dict[str, Any]]:
        """Get fields for a table."""
        return await self._client.get(f"{API_ENDPOINT}/{table_id}/fields")

    async def update(
        self,
        table_id: int,
        display_name: str | None = None,
        caveats: str | None = None,
        points_of_interest: str | None = None,
        is_active: bool | None = None,
    ) -> dict[str, Any]:
        """Update a table."""
        data: dict[str, Any] = {}
        if display_name is not None:
            data["display_name"] = display_name
        if caveats is not None:
            data["caveats"] = caveats
        if points_of_interest is not None:
            data["points_of_interest"] = points_of_interest
        if is_active is not None:
            data["is_active"] = is_active

        return await self._client.put(f"{API_ENDPOINT}/{table_id}", json=data)
