"""Tests for Actions API."""

import pytest
import respx
from httpx import Response

from metabase_py import AsyncMetabaseClient, MetabaseClient


class TestActionAPI:
    """Tests for synchronous Action API."""

    def test_list_actions(self, respx_mock, host: str, api_key: str) -> None:
        """Test listing actions."""
        route = respx.get(f"{host}/api/action").mock(
            return_value=Response(
                200,
                json=[
                    {"id": 1, "name": "Update Status", "type": "query"},
                    {"id": 2, "name": "Delete Row", "type": "query"},
                ],
            )
        )

        client = MetabaseClient(host=host, api_key=api_key)
        actions = client.actions.list()

        assert len(actions) == 2
        assert actions[0]["name"] == "Update Status"
        assert route.call_count == 1

    def test_get_action(self, respx_mock, host: str, api_key: str) -> None:
        """Test getting an action by ID."""
        route = respx.get(f"{host}/api/action/1").mock(
            return_value=Response(
                200,
                json={
                    "id": 1,
                    "name": "Update Status",
                    "type": "query",
                    "model_id": 10,
                },
            )
        )

        client = MetabaseClient(host=host, api_key=api_key)
        action = client.actions.get(1)

        assert action["id"] == 1
        assert action["name"] == "Update Status"

    def test_create_action(self, respx_mock, host: str, api_key: str) -> None:
        """Test creating an action."""
        route = respx.post(f"{host}/api/action").mock(
            return_value=Response(
                200,
                json={
                    "id": 3,
                    "name": "New Action",
                    "type": "query",
                },
            )
        )

        client = MetabaseClient(host=host, api_key=api_key)
        action = client.actions.create(
            name="New Action",
            type="query",
            model_id=10,
        )

        assert action["id"] == 3
        assert action["name"] == "New Action"

    def test_execute_action(self, respx_mock, host: str, api_key: str) -> None:
        """Test executing an action."""
        route = respx.post(f"{host}/api/action/1/execute").mock(
            return_value=Response(200, json={"rows_affected": 1})
        )

        client = MetabaseClient(host=host, api_key=api_key)
        result = client.actions.execute(action_id=1, parameters={"id": 123})

        assert result["rows_affected"] == 1


class TestAsyncActionAPI:
    """Tests for asynchronous Action API."""

    @pytest.mark.asyncio
    async def test_list_actions(self, respx_mock, host: str, api_key: str) -> None:
        """Test async listing actions."""
        route = respx.get(f"{host}/api/action").mock(
            return_value=Response(
                200,
                json=[
                    {"id": 1, "name": "Update Status"},
                ],
            )
        )

        client = AsyncMetabaseClient(host=host, api_key=api_key)
        actions = await client.actions.list()

        assert len(actions) == 1
        assert route.call_count == 1
