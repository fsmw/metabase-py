"""Queries API for Metabase."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from metabase_py.client import AsyncMetabaseClient, MetabaseClient

API_ENDPOINT = "/api/dataset"


class QueryAPI:
    """Synchronous Query API.

    Example:
        >>> client = MetabaseClient(host="...", api_key="...")
        >>> # Run MBQL query
        >>> result = client.queries.run_mbql(database_id=1, query={...})
        >>> # Run native SQL query
        >>> result = client.queries.run_native(database_id=1, native={"query": "SELECT * FROM orders"})
    """

    def __init__(self, client: MetabaseClient) -> None:
        self._client = client

    def run_mbql(
        self,
        database: int,
        query: dict[str, Any],
        parameters: list[dict[str, Any]] | None = None,
        middleware: dict[str, Any] | None = None,
        ignore_cache: bool = False,
    ) -> dict[str, Any]:
        """Execute an MBQL (Metabase Query Language) query.

        Args:
            database: Database ID to query
            query: MBQL query structure with 'source-table', 'aggregation', etc.
            parameters: Query parameters for template tags
            middleware: Middleware options
            ignore_cache: Force fresh results (bypass cache)

        Returns:
            Query result dictionary with 'data' containing rows and columns
        """
        data: dict[str, Any] = {
            "type": "query",
            "database": database,
            "query": query,
        }
        if parameters is not None:
            data["parameters"] = parameters
        if middleware is not None:
            data["middleware"] = middleware
        if ignore_cache:
            data["ignore_cache"] = True

        return self._client.post(API_ENDPOINT, json=data)

    def run_native(
        self,
        database: int,
        native: dict[str, Any],
        parameters: list[dict[str, Any]] | None = None,
        middleware: dict[str, Any] | None = None,
        ignore_cache: bool = False,
    ) -> dict[str, Any]:
        """Execute a native SQL query.

        Args:
            database: Database ID to query
            native: Native query with 'query' and optional 'template_tags'
            parameters: Query parameters for template tags
            middleware: Middleware options
            ignore_cache: Force fresh results (bypass cache)

        Returns:
            Query result dictionary with 'data' containing rows and columns
        """
        data: dict[str, Any] = {
            "type": "native",
            "database": database,
            "native": native,
        }
        if parameters is not None:
            data["parameters"] = parameters
        if middleware is not None:
            data["middleware"] = middleware
        if ignore_cache:
            data["ignore_cache"] = True

        return self._client.post(API_ENDPOINT, json=data)

    def get_query_metadata(
        self,
        database: int,
        query: dict[str, Any],
    ) -> dict[str, Any]:
        """Get query metadata without executing.

        Args:
            database: Database ID
            query: MBQL or native query structure

        Returns:
            Query metadata dictionary
        """
        data: dict[str, Any] = {
            "database": database,
            "query": query,
        }
        return self._client.post(f"{API_ENDPOINT}/query_metadata", json=data)

    def convert_to_native(
        self,
        database: int,
        query: dict[str, Any],
    ) -> dict[str, Any]:
        """Convert an MBQL query to native SQL.

        Args:
            database: Database ID
            query: MBQL query structure

        Returns:
            Dictionary with 'native' key containing native query
        """
        data: dict[str, Any] = {
            "database": database,
            "query": query,
        }
        return self._client.post(f"{API_ENDPOINT}/native", json=data)


class AsyncQueryAPI:
    """Asynchronous Query API."""

    def __init__(self, client: AsyncMetabaseClient) -> None:
        self._client = client

    async def run_mbql(
        self,
        database: int,
        query: dict[str, Any],
        parameters: list[dict[str, Any]] | None = None,
        middleware: dict[str, Any] | None = None,
        ignore_cache: bool = False,
    ) -> dict[str, Any]:
        """Execute an MBQL query."""
        data: dict[str, Any] = {
            "type": "query",
            "database": database,
            "query": query,
        }
        if parameters is not None:
            data["parameters"] = parameters
        if middleware is not None:
            data["middleware"] = middleware
        if ignore_cache:
            data["ignore_cache"] = True

        return await self._client.post(API_ENDPOINT, json=data)

    async def run_native(
        self,
        database: int,
        native: dict[str, Any],
        parameters: list[dict[str, Any]] | None = None,
        middleware: dict[str, Any] | None = None,
        ignore_cache: bool = False,
    ) -> dict[str, Any]:
        """Execute a native SQL query."""
        data: dict[str, Any] = {
            "type": "native",
            "database": database,
            "native": native,
        }
        if parameters is not None:
            data["parameters"] = parameters
        if middleware is not None:
            data["middleware"] = middleware
        if ignore_cache:
            data["ignore_cache"] = True

        return await self._client.post(API_ENDPOINT, json=data)

    async def get_query_metadata(
        self,
        database: int,
        query: dict[str, Any],
    ) -> dict[str, Any]:
        """Get query metadata without executing."""
        data: dict[str, Any] = {
            "database": database,
            "query": query,
        }
        return await self._client.post(f"{API_ENDPOINT}/query_metadata", json=data)

    async def convert_to_native(
        self,
        database: int,
        query: dict[str, Any],
    ) -> dict[str, Any]:
        """Convert an MBQL query to native SQL."""
        data: dict[str, Any] = {
            "database": database,
            "query": query,
        }
        return await self._client.post(f"{API_ENDPOINT}/native", json=data)
