"""Tests for Pulses API."""

import pytest
import respx
from httpx import Response

from metabase_py import AsyncMetabaseClient, MetabaseClient


class TestPulseAPI:
    """Tests for synchronous Pulse API."""

    def test_list_pulses(self, respx_mock, host: str, api_key: str) -> None:
        """Test listing pulses."""
        route = respx.get(f"{host}/api/pulse").mock(
            return_value=Response(
                200,
                json=[
                    {"id": 1, "name": "Weekly Report", "cards": []},
                    {"id": 2, "name": "Daily Metrics", "cards": []},
                ],
            )
        )

        client = MetabaseClient(host=host, api_key=api_key)
        pulses = client.pulses.list()

        assert len(pulses) == 2
        assert pulses[0]["name"] == "Weekly Report"
        assert route.call_count == 1

    def test_get_pulse(self, respx_mock, host: str, api_key: str) -> None:
        """Test getting a pulse by ID."""
        route = respx.get(f"{host}/api/pulse/1").mock(
            return_value=Response(
                200,
                json={
                    "id": 1,
                    "name": "Weekly Report",
                    "cards": [{"id": 1}],
                    "channels": [{"id": 1, "channel_type": "email"}],
                },
            )
        )

        client = MetabaseClient(host=host, api_key=api_key)
        pulse = client.pulses.get(1)

        assert pulse["id"] == 1
        assert pulse["name"] == "Weekly Report"
        assert len(pulse["cards"]) == 1

    def test_create_pulse(self, respx_mock, host: str, api_key: str) -> None:
        """Test creating a pulse."""
        route = respx.post(f"{host}/api/pulse").mock(
            return_value=Response(
                200,
                json={
                    "id": 3,
                    "name": "New Pulse",
                    "cards": [],
                    "channels": [],
                },
            )
        )

        client = MetabaseClient(host=host, api_key=api_key)
        pulse = client.pulses.create(
            name="New Pulse",
            cards=[{"card_id": 1}],
            channels=[{"channel_type": "email", "recipients": []}],
        )

        assert pulse["id"] == 3
        assert pulse["name"] == "New Pulse"

    def test_delete_pulse(self, respx_mock, host: str, api_key: str) -> None:
        """Test deleting a pulse."""
        route = respx.delete(f"{host}/api/pulse/1").mock(return_value=Response(204, json=None))

        client = MetabaseClient(host=host, api_key=api_key)
        result = client.pulses.delete(1)

        assert result is None


class TestAsyncPulseAPI:
    """Tests for asynchronous Pulse API."""

    @pytest.mark.asyncio
    async def test_list_pulses(self, respx_mock, host: str, api_key: str) -> None:
        """Test async listing pulses."""
        route = respx.get(f"{host}/api/pulse").mock(
            return_value=Response(
                200,
                json=[
                    {"id": 1, "name": "Weekly Report"},
                ],
            )
        )

        client = AsyncMetabaseClient(host=host, api_key=api_key)
        pulses = await client.pulses.list()

        assert len(pulses) == 1
        assert pulses[0]["name"] == "Weekly Report"
