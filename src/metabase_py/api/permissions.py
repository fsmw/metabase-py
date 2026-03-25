"""Permissions API for Metabase.

Permissions control access to databases, collections, and other resources.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from metabase_py.client import AsyncMetabaseClient, MetabaseClient

API_ENDPOINT = "/api/permissions"
GROUPS_ENDPOINT = "/api/permissions/group"
GRAPH_ENDPOINT = "/api/permissions/graph"


class PermissionsAPI:
    """Synchronous Permissions API.

    Manage user group permissions.

    Example:
        >>> client = MetabaseClient(host="...", api_key="...")
        >>> groups = client.permissions.list_groups()
        >>> graph = client.permissions.get_graph()
        >>> client.permissions.update_graph(graph)
    """

    def __init__(self, client: MetabaseClient) -> None:
        self._client = client

    def list_groups(self) -> list[dict[str, Any]]:
        """List all user groups.

        Returns:
            List of group dictionaries
        """
        return self._client.get(GROUPS_ENDPOINT)

    def get_group(self, group_id: int) -> dict[str, Any]:
        """Get a user group by ID.

        Args:
            group_id: Group ID

        Returns:
            Group dictionary
        """
        return self._client.get(f"{GROUPS_ENDPOINT}/{group_id}")

    def create_group(self, name: str) -> dict[str, Any]:
        """Create a user group.

        Args:
            name: Group name (required)

        Returns:
            Created group dictionary
        """
        return self._client.post(GROUPS_ENDPOINT, json={"name": name})

    def update_group(self, group_id: int, name: str) -> dict[str, Any]:
        """Update a user group.

        Args:
            group_id: Group ID
            name: New group name

        Returns:
            Updated group dictionary
        """
        return self._client.put(f"{GROUPS_ENDPOINT}/{group_id}", json={"name": name})

    def delete_group(self, group_id: int) -> dict[str, Any] | None:
        """Delete a user group.

        Args:
            group_id: Group ID

        Returns:
            None on success
        """
        return self._client.delete(f"{GROUPS_ENDPOINT}/{group_id}")

    def add_members(
        self,
        group_id: int,
        members: list[int],
    ) -> dict[str, Any] | None:
        """Add members to a group.

        Args:
            group_id: Group ID
            members: List of user IDs to add

        Returns:
            None on success
        """
        return self._client.post(
            f"{GROUPS_ENDPOINT}/{group_id}/members",
            json={"members": members},
        )

    def remove_member(self, group_id: int, user_id: int) -> dict[str, Any] | None:
        """Remove a member from a group.

        Args:
            group_id: Group ID
            user_id: User ID to remove

        Returns:
            None on success
        """
        return self._client.delete(f"{GROUPS_ENDPOINT}/{group_id}/members/{user_id}")

    def get_graph(self) -> dict[str, Any]:
        """Get the permissions graph.

        Returns:
            Permissions graph dictionary
        """
        return self._client.get(GRAPH_ENDPOINT)

    def update_graph(self, graph: dict[str, Any]) -> dict[str, Any]:
        """Update the permissions graph.

        Args:
            graph: Permissions graph with groups and revision

        Returns:
            Updated graph dictionary
        """
        return self._client.put(GRAPH_ENDPOINT, json=graph)


class AsyncPermissionsAPI:
    """Asynchronous Permissions API."""

    def __init__(self, client: AsyncMetabaseClient) -> None:
        self._client = client

    async def list_groups(self) -> list[dict[str, Any]]:
        """List all user groups."""
        return await self._client.get(GROUPS_ENDPOINT)

    async def get_group(self, group_id: int) -> dict[str, Any]:
        """Get a user group by ID."""
        return await self._client.get(f"{GROUPS_ENDPOINT}/{group_id}")

    async def create_group(self, name: str) -> dict[str, Any]:
        """Create a user group."""
        return await self._client.post(GROUPS_ENDPOINT, json={"name": name})

    async def update_group(self, group_id: int, name: str) -> dict[str, Any]:
        """Update a user group."""
        return await self._client.put(f"{GROUPS_ENDPOINT}/{group_id}", json={"name": name})

    async def delete_group(self, group_id: int) -> dict[str, Any] | None:
        """Delete a user group."""
        return await self._client.delete(f"{GROUPS_ENDPOINT}/{group_id}")

    async def add_members(
        self,
        group_id: int,
        members: list[int],
    ) -> dict[str, Any] | None:
        """Add members to a group."""
        return await self._client.post(
            f"{GROUPS_ENDPOINT}/{group_id}/members",
            json={"members": members},
        )

    async def remove_member(self, group_id: int, user_id: int) -> dict[str, Any] | None:
        """Remove a member from a group."""
        return await self._client.delete(f"{GROUPS_ENDPOINT}/{group_id}/members/{user_id}")

    async def get_graph(self) -> dict[str, Any]:
        """Get the permissions graph."""
        return await self._client.get(GRAPH_ENDPOINT)

    async def update_graph(self, graph: dict[str, Any]) -> dict[str, Any]:
        """Update the permissions graph."""
        return await self._client.put(GRAPH_ENDPOINT, json=graph)
