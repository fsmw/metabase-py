"""Databases API for Metabase."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from metabase_py.client import AsyncMetabaseClient, MetabaseClient

API_ENDPOINT = "/api/database"


class DatabaseAPI:
    """Synchronous Database API.

    Example:
        >>> client = MetabaseClient(host="...", api_key="...")
        >>> databases = client.databases.list()
        >>> db = client.databases.get(1)
        >>> metadata = client.databases.get_metadata(1)
    """

    def __init__(self, client: MetabaseClient) -> None:
        self._client = client

    def list(self, include_cards: bool = False) -> list[dict[str, Any]]:
        """List all databases.

        Args:
            include_cards: Include saved questions (default False)

        Returns:
            List of database dictionaries
        """
        params = {"include_cards": include_cards} if include_cards else None
        return self._client.get(API_ENDPOINT, params=params)

    def get(self, database_id: int) -> dict[str, Any]:
        """Get a database by ID.

        Args:
            database_id: Database ID

        Returns:
            Database dictionary
        """
        return self._client.get(f"{API_ENDPOINT}/{database_id}")

    def get_metadata(self, database_id: int) -> dict[str, Any]:
        """Get database metadata including tables and fields.

        Args:
            database_id: Database ID

        Returns:
            Database metadata dictionary with 'tables' list
        """
        return self._client.get(f"{API_ENDPOINT}/{database_id}/metadata")

    def list_tables(self, database_id: int) -> list[dict[str, Any]]:
        """List tables in a database.

        Args:
            database_id: Database ID

        Returns:
            List of table dictionaries
        """
        return self._client.get(f"{API_ENDPOINT}/{database_id}/tables")

    def sync_schema(self, database_id: int) -> dict[str, Any]:
        """Trigger a schema sync for a database.

        Args:
            database_id: Database ID

        Returns:
            Task info dictionary
        """
        return self._client.post(f"{API_ENDPOINT}/{database_id}/sync_schema")

    def rescan_values(self, database_id: int) -> dict[str, Any]:
        """Rescan field values for a database.

        Args:
            database_id: Database ID

        Returns:
            Task info dictionary
        """
        return self._client.post(f"{API_ENDPOINT}/{database_id}/rescan_values")


class AsyncDatabaseAPI:
    """Asynchronous Database API."""

    def __init__(self, client: AsyncMetabaseClient) -> None:
        self._client = client

    async def list(self, include_cards: bool = False) -> list[dict[str, Any]]:
        """List all databases."""
        params = {"include_cards": include_cards} if include_cards else None
        return await self._client.get(API_ENDPOINT, params=params)

    async def get(self, database_id: int) -> dict[str, Any]:
        """Get a database by ID."""
        return await self._client.get(f"{API_ENDPOINT}/{database_id}")

    async def get_metadata(self, database_id: int) -> dict[str, Any]:
        """Get database metadata."""
        return await self._client.get(f"{API_ENDPOINT}/{database_id}/metadata")

    async def list_tables(self, database_id: int) -> list[dict[str, Any]]:
        """List tables in a database."""
        return await self._client.get(f"{API_ENDPOINT}/{database_id}/tables")

    async def sync_schema(self, database_id: int) -> dict[str, Any]:
        """Trigger a schema sync."""
        return await self._client.post(f"{API_ENDPOINT}/{database_id}/sync_schema")

    async def rescan_values(self, database_id: int) -> dict[str, Any]:
        """Rescan field values."""
        return await self._client.post(f"{API_ENDPOINT}/{database_id}/rescan_values")
