"""Collections API for Metabase."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from metabase_py.client import AsyncMetabaseClient, MetabaseClient

API_ENDPOINT = "/api/collection"


class CollectionAPI:
    """Synchronous Collection API.

    Example:
        >>> client = MetabaseClient(host="...", api_key="...")
        >>> collections = client.collections.list()
        >>> collection = client.collections.get(1)
        >>> new_col = client.collections.create(name="My Collection")
    """

    def __init__(self, client: MetabaseClient) -> None:
        self._client = client

    def list(
        self,
        f: str | None = None,
        tree: bool = False,
    ) -> list[dict[str, Any]]:
        """List collections.

        Args:
            f: Filter - 'all' (default), 'mine', 'bookmarked'
            tree: If True, return nested tree structure

        Returns:
            List of collection dictionaries or tree
        """
        params: dict[str, Any] = {}
        if f is not None:
            params["f"] = f
        if tree:
            params["tree"] = True

        return self._client.get(API_ENDPOINT, params=params if params else None)

    def get(self, collection_id: int) -> dict[str, Any]:
        """Get a collection by ID.

        Args:
            collection_id: Collection ID

        Returns:
            Collection dictionary
        """
        if collection_id == "root":
            return self._client.get(f"{API_ENDPOINT}/root")
        return self._client.get(f"{API_ENDPOINT}/{collection_id}")

    def get_items(
        self,
        collection_id: int,
        models: str | list[str] | None = None,
        limit: int | None = None,
        offset: int | None = None,
    ) -> dict[str, Any]:
        """Get items in a collection.

        Args:
            collection_id: Collection ID or 'root'
            models: Filter by model type ('card', 'dashboard', 'collection')
            limit: Maximum items to return
            offset: Offset for pagination

        Returns:
            Dictionary with 'data' containing items
        """
        endpoint = (
            f"{API_ENDPOINT}/root/items"
            if collection_id == "root"
            else f"{API_ENDPOINT}/{collection_id}/items"
        )
        params: dict[str, Any] = {}
        if models is not None:
            params["models"] = models if isinstance(models, str) else ",".join(models)
        if limit is not None:
            params["limit"] = limit
        if offset is not None:
            params["offset"] = offset

        return self._client.get(endpoint, params=params if params else None)

    def create(
        self,
        name: str,
        description: str | None = None,
        color: str | None = None,
        parent_id: int | None = None,
        authority_level: str | None = None,
    ) -> dict[str, Any]:
        """Create a new collection.

        Args:
            name: Collection name (required)
            description: Collection description
            color: Color hex code (e.g., '#509EE3')
            parent_id: Parent collection ID for nesting
            authority_level: 'official' for official collections

        Returns:
            Created collection dictionary
        """
        data: dict[str, Any] = {"name": name}
        if description is not None:
            data["description"] = description
        if color is not None:
            data["color"] = color
        if parent_id is not None:
            data["parent_id"] = parent_id
        if authority_level is not None:
            data["authority_level"] = authority_level

        return self._client.post(API_ENDPOINT, json=data)

    def update(
        self,
        collection_id: int,
        name: str | None = None,
        description: str | None = None,
        color: str | None = None,
        parent_id: int | None = None,
        authority_level: str | None = None,
        archived: bool | None = None,
    ) -> dict[str, Any]:
        """Update a collection.

        Args:
            collection_id: Collection ID
            name: New name
            description: New description
            color: New color
            parent_id: New parent ID
            authority_level: New authority level
            archived: Whether to archive

        Returns:
            Updated collection dictionary
        """
        data: dict[str, Any] = {}
        if name is not None:
            data["name"] = name
        if description is not None:
            data["description"] = description
        if color is not None:
            data["color"] = color
        if parent_id is not None:
            data["parent_id"] = parent_id
        if authority_level is not None:
            data["authority_level"] = authority_level
        if archived is not None:
            data["archived"] = archived

        return self._client.put(f"{API_ENDPOINT}/{collection_id}", json=data)

    def delete(self, collection_id: int) -> dict[str, Any] | None:
        """Delete a collection.

        Args:
            collection_id: Collection ID

        Returns:
            None on success
        """
        return self._client.delete(f"{API_ENDPOINT}/{collection_id}")

    def move(self, collection_id: int, parent_id: int | None) -> dict[str, Any]:
        """Move a collection to a new parent.

        Args:
            collection_id: Collection ID
            parent_id: New parent ID (None for root)

        Returns:
            Updated collection dictionary
        """
        return self.update(collection_id, parent_id=parent_id)


class AsyncCollectionAPI:
    """Asynchronous Collection API."""

    def __init__(self, client: AsyncMetabaseClient) -> None:
        self._client = client

    async def list(
        self,
        f: str | None = None,
        tree: bool = False,
    ) -> list[dict[str, Any]]:
        """List collections."""
        params: dict[str, Any] = {}
        if f is not None:
            params["f"] = f
        if tree:
            params["tree"] = True

        return await self._client.get(API_ENDPOINT, params=params if params else None)

    async def get(self, collection_id: int) -> dict[str, Any]:
        """Get a collection by ID."""
        if collection_id == "root":
            return await self._client.get(f"{API_ENDPOINT}/root")
        return await self._client.get(f"{API_ENDPOINT}/{collection_id}")

    async def get_items(
        self,
        collection_id: int,
        models: str | list[str] | None = None,
        limit: int | None = None,
        offset: int | None = None,
    ) -> dict[str, Any]:
        """Get items in a collection."""
        endpoint = (
            f"{API_ENDPOINT}/root/items"
            if collection_id == "root"
            else f"{API_ENDPOINT}/{collection_id}/items"
        )
        params: dict[str, Any] = {}
        if models is not None:
            params["models"] = models if isinstance(models, str) else ",".join(models)
        if limit is not None:
            params["limit"] = limit
        if offset is not None:
            params["offset"] = offset

        return await self._client.get(endpoint, params=params if params else None)

    async def create(
        self,
        name: str,
        description: str | None = None,
        color: str | None = None,
        parent_id: int | None = None,
        authority_level: str | None = None,
    ) -> dict[str, Any]:
        """Create a new collection."""
        data: dict[str, Any] = {"name": name}
        if description is not None:
            data["description"] = description
        if color is not None:
            data["color"] = color
        if parent_id is not None:
            data["parent_id"] = parent_id
        if authority_level is not None:
            data["authority_level"] = authority_level

        return await self._client.post(API_ENDPOINT, json=data)

    async def update(
        self,
        collection_id: int,
        name: str | None = None,
        description: str | None = None,
        color: str | None = None,
        parent_id: int | None = None,
        authority_level: str | None = None,
        archived: bool | None = None,
    ) -> dict[str, Any]:
        """Update a collection."""
        data: dict[str, Any] = {}
        if name is not None:
            data["name"] = name
        if description is not None:
            data["description"] = description
        if color is not None:
            data["color"] = color
        if parent_id is not None:
            data["parent_id"] = parent_id
        if authority_level is not None:
            data["authority_level"] = authority_level
        if archived is not None:
            data["archived"] = archived

        return await self._client.put(f"{API_ENDPOINT}/{collection_id}", json=data)

    async def delete(self, collection_id: int) -> dict[str, Any] | None:
        """Delete a collection."""
        return await self._client.delete(f"{API_ENDPOINT}/{collection_id}")
