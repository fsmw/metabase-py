"""Pulses API for Metabase.

Pulses are scheduled reports that can be sent via email or Slack.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from metabase_py.client import AsyncMetabaseClient, MetabaseClient

API_ENDPOINT = "/api/pulse"


class PulseAPI:
    """Synchronous Pulse API.

    Pulses are scheduled reports that can be sent via email or Slack.

    Example:
        >>> client = MetabaseClient(host="...", api_key="...")
        >>> pulses = client.pulses.list()
        >>> pulse = client.pulses.get(1)
    """

    def __init__(self, client: MetabaseClient) -> None:
        self._client = client

    def list(self) -> list[dict[str, Any]]:
        """List all pulses.

        Returns:
            List of pulse dictionaries
        """
        return self._client.get(API_ENDPOINT)

    def get(self, pulse_id: int) -> dict[str, Any]:
        """Get a pulse by ID.

        Args:
            pulse_id: Pulse ID

        Returns:
            Pulse dictionary
        """
        return self._client.get(f"{API_ENDPOINT}/{pulse_id}")

    def create(
        self,
        name: str,
        cards: list[dict[str, Any]],
        channels: list[dict[str, Any]],
        skip_if_empty: bool = False,
        collection_id: int | None = None,
        dashboard_id: int | None = None,
        parameters: list[dict[str, Any]] | None = None,
    ) -> dict[str, Any]:
        """Create a pulse.

        Args:
            name: Pulse name (required)
            cards: Cards to include (required)
            channels: Delivery channels (required)
            skip_if_empty: Skip sending if no results
            collection_id: Collection to save in
            dashboard_id: Dashboard to include
            parameters: Pulse parameters

        Returns:
            Created pulse dictionary
        """
        data: dict[str, Any] = {
            "name": name,
            "cards": cards,
            "channels": channels,
            "skip_if_empty": skip_if_empty,
        }
        if collection_id is not None:
            data["collection_id"] = collection_id
        if dashboard_id is not None:
            data["dashboard_id"] = dashboard_id
        if parameters is not None:
            data["parameters"] = parameters

        return self._client.post(API_ENDPOINT, json=data)

    def update(
        self,
        pulse_id: int,
        name: str | None = None,
        cards: list[dict[str, Any]] | None = None,
        channels: list[dict[str, Any]] | None = None,
        skip_if_empty: bool | None = None,
        archived: bool | None = None,
    ) -> dict[str, Any]:
        """Update a pulse.

        Args:
            pulse_id: Pulse ID
            name: New pulse name
            cards: New cards list
            channels: New channels list
            skip_if_empty: New skip_if_empty value
            archived: Archive/unarchive

        Returns:
            Updated pulse dictionary
        """
        data: dict[str, Any] = {}
        if name is not None:
            data["name"] = name
        if cards is not None:
            data["cards"] = cards
        if channels is not None:
            data["channels"] = channels
        if skip_if_empty is not None:
            data["skip_if_empty"] = skip_if_empty
        if archived is not None:
            data["archived"] = archived

        return self._client.put(f"{API_ENDPOINT}/{pulse_id}", json=data)

    def delete(self, pulse_id: int) -> dict[str, Any] | None:
        """Delete a pulse.

        Args:
            pulse_id: Pulse ID

        Returns:
            None on success
        """
        return self._client.delete(f"{API_ENDPOINT}/{pulse_id}")

    def unsubscribe(self, pulse_id: int) -> dict[str, Any]:
        """Unsubscribe from a pulse.

        Args:
            pulse_id: Pulse ID

        Returns:
            Updated pulse dictionary
        """
        return self._client.delete(f"{API_ENDPOINT}/{pulse_id}/unsubscribe")


class AsyncPulseAPI:
    """Asynchronous Pulse API."""

    def __init__(self, client: AsyncMetabaseClient) -> None:
        self._client = client

    async def list(self) -> list[dict[str, Any]]:
        """List all pulses."""
        return await self._client.get(API_ENDPOINT)

    async def get(self, pulse_id: int) -> dict[str, Any]:
        """Get a pulse by ID."""
        return await self._client.get(f"{API_ENDPOINT}/{pulse_id}")

    async def create(
        self,
        name: str,
        cards: list[dict[str, Any]],
        channels: list[dict[str, Any]],
        skip_if_empty: bool = False,
        collection_id: int | None = None,
        dashboard_id: int | None = None,
        parameters: list[dict[str, Any]] | None = None,
    ) -> dict[str, Any]:
        """Create a pulse."""
        data: dict[str, Any] = {
            "name": name,
            "cards": cards,
            "channels": channels,
            "skip_if_empty": skip_if_empty,
        }
        if collection_id is not None:
            data["collection_id"] = collection_id
        if dashboard_id is not None:
            data["dashboard_id"] = dashboard_id
        if parameters is not None:
            data["parameters"] = parameters

        return await self._client.post(API_ENDPOINT, json=data)

    async def update(
        self,
        pulse_id: int,
        name: str | None = None,
        cards: list[dict[str, Any]] | None = None,
        channels: list[dict[str, Any]] | None = None,
        skip_if_empty: bool | None = None,
        archived: bool | None = None,
    ) -> dict[str, Any]:
        """Update a pulse."""
        data: dict[str, Any] = {}
        if name is not None:
            data["name"] = name
        if cards is not None:
            data["cards"] = cards
        if channels is not None:
            data["channels"] = channels
        if skip_if_empty is not None:
            data["skip_if_empty"] = skip_if_empty
        if archived is not None:
            data["archived"] = archived

        return await self._client.put(f"{API_ENDPOINT}/{pulse_id}", json=data)

    async def delete(self, pulse_id: int) -> dict[str, Any] | None:
        """Delete a pulse."""
        return await self._client.delete(f"{API_ENDPOINT}/{pulse_id}")

    async def unsubscribe(self, pulse_id: int) -> dict[str, Any]:
        """Unsubscribe from a pulse."""
        return await self._client.delete(f"{API_ENDPOINT}/{pulse_id}/unsubscribe")
