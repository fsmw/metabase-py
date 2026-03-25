"""Fields API for Metabase."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from metabase_py.client import AsyncMetabaseClient, MetabaseClient

API_ENDPOINT = "/api/field"


class FieldAPI:
    """Synchronous Field API.

    Example:
        >>> client = MetabaseClient(host="...", api_key="...")
        >>> field = client.fields.get(1)
        >>> values = client.fields.get_values(1)
        >>> client.fields.update_values(1, values=["a", "b", "c"])
    """

    def __init__(self, client: MetabaseClient) -> None:
        self._client = client

    def get(self, field_id: int) -> dict[str, Any]:
        """Get a field by ID.

        Args:
            field_id: Field ID

        Returns:
            Field dictionary
        """
        return self._client.get(f"{API_ENDPOINT}/{field_id}")

    def update(
        self,
        field_id: int,
        display_name: str | None = None,
        description: str | None = None,
        visibility_type: str | None = None,
        caveats: str | None = None,
        points_of_interest: str | None = None,
    ) -> dict[str, Any]:
        """Update a field.

        Args:
            field_id: Field ID
            display_name: New display name
            description: New description
            visibility_type: 'normal', 'sensitive', 'hidden'
            caveats: Caveats text
            points_of_interest: Points of interest text

        Returns:
            Updated field dictionary
        """
        data: dict[str, Any] = {}
        if display_name is not None:
            data["display_name"] = display_name
        if description is not None:
            data["description"] = description
        if visibility_type is not None:
            data["visibility_type"] = visibility_type
        if caveats is not None:
            data["caveats"] = caveats
        if points_of_interest is not None:
            data["points_of_interest"] = points_of_interest

        return self._client.put(f"{API_ENDPOINT}/{field_id}", json=data)

    def get_values(self, field_id: int) -> list[Any]:
        """Get field values (for semantic/categorical fields).

        Args:
            field_id: Field ID

        Returns:
            List of field values
        """
        response = self._client.get(f"{API_ENDPOINT}/{field_id}/values")
        return response.get("values", [])

    def update_values(
        self,
        field_id: int,
        values: list[Any],
        field_type: str | None = None,
        human_readable_values: dict[int, str] | None = None,
    ) -> dict[str, Any]:
        """Update field values.

        Args:
            field_id: Field ID
            values: List of values
            field_type: 'category', 'search', etc.
            human_readable_values: Mapping of values to readable names

        Returns:
            Updated field info
        """
        data: dict[str, Any] = {
            "values": values,
        }
        if field_type is not None:
            data["field_type"] = field_type
        if human_readable_values is not None:
            data["human_readable_values"] = human_readable_values

        return self._client.post(f"{API_ENDPOINT}/{field_id}/values", json=data)

    def rescan_values(self, field_id: int) -> dict[str, Any]:
        """Rescan values for a field.

        Args:
            field_id: Field ID

        Returns:
            Task info dictionary
        """
        return self._client.post(f"{API_ENDPOINT}/{field_id}/rescan_values")


class AsyncFieldAPI:
    """Asynchronous Field API."""

    def __init__(self, client: AsyncMetabaseClient) -> None:
        self._client = client

    async def get(self, field_id: int) -> dict[str, Any]:
        """Get a field by ID."""
        return await self._client.get(f"{API_ENDPOINT}/{field_id}")

    async def update(
        self,
        field_id: int,
        display_name: str | None = None,
        description: str | None = None,
        visibility_type: str | None = None,
        caveats: str | None = None,
        points_of_interest: str | None = None,
    ) -> dict[str, Any]:
        """Update a field."""
        data: dict[str, Any] = {}
        if display_name is not None:
            data["display_name"] = display_name
        if description is not None:
            data["description"] = description
        if visibility_type is not None:
            data["visibility_type"] = visibility_type
        if caveats is not None:
            data["caveats"] = caveats
        if points_of_interest is not None:
            data["points_of_interest"] = points_of_interest

        return await self._client.put(f"{API_ENDPOINT}/{field_id}", json=data)

    async def get_values(self, field_id: int) -> list[Any]:
        """Get field values."""
        response = await self._client.get(f"{API_ENDPOINT}/{field_id}/values")
        return response.get("values", [])

    async def update_values(
        self,
        field_id: int,
        values: list[Any],
        field_type: str | None = None,
        human_readable_values: dict[int, str] | None = None,
    ) -> dict[str, Any]:
        """Update field values."""
        data: dict[str, Any] = {
            "values": values,
        }
        if field_type is not None:
            data["field_type"] = field_type
        if human_readable_values is not None:
            data["human_readable_values"] = human_readable_values

        return await self._client.post(f"{API_ENDPOINT}/{field_id}/values", json=data)

    async def rescan_values(self, field_id: int) -> dict[str, Any]:
        """Rescan values for a field."""
        return await self._client.post(f"{API_ENDPOINT}/{field_id}/rescan_values")
