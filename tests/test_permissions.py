"""Tests for Permissions API."""

import pytest
import respx
from httpx import Response

from metabase_py import AsyncMetabaseClient, MetabaseClient


class TestPermissionsAPI:
    """Tests for synchronous Permissions API."""

    def test_list_groups(self, respx_mock, host: str, api_key: str) -> None:
        """Test listing user groups."""
        route = respx.get(f"{host}/api/permissions/group").mock(
            return_value=Response(
                200,
                json=[
                    {"id": 1, "name": "Administrators", "member_count": 3},
                    {"id": 2, "name": "All Users", "member_count": 10},
                ],
            )
        )

        client = MetabaseClient(host=host, api_key=api_key)
        groups = client.permissions.list_groups()

        assert len(groups) == 2
        assert groups[0]["name"] == "Administrators"
        assert route.call_count == 1

    def test_get_group(self, respx_mock, host: str, api_key: str) -> None:
        """Test getting a group by ID."""
        route = respx.get(f"{host}/api/permissions/group/1").mock(
            return_value=Response(200, json={"id": 1, "name": "Administrators"})
        )

        client = MetabaseClient(host=host, api_key=api_key)
        group = client.permissions.get_group(1)

        assert group["id"] == 1
        assert group["name"] == "Administrators"

    def test_create_group(self, respx_mock, host: str, api_key: str) -> None:
        """Test creating a group."""
        route = respx.post(f"{host}/api/permissions/group").mock(
            return_value=Response(200, json={"id": 5, "name": "New Group"})
        )

        client = MetabaseClient(host=host, api_key=api_key)
        group = client.permissions.create_group(name="New Group")

        assert group["id"] == 5
        assert group["name"] == "New Group"

    def test_delete_group(self, respx_mock, host: str, api_key: str) -> None:
        """Test deleting a group."""
        route = respx.delete(f"{host}/api/permissions/group/5").mock(
            return_value=Response(204, json=None)
        )

        client = MetabaseClient(host=host, api_key=api_key)
        result = client.permissions.delete_group(5)

        assert result is None

    def test_get_graph(self, respx_mock, host: str, api_key: str) -> None:
        """Test getting permissions graph."""
        route = respx.get(f"{host}/api/permissions/graph").mock(
            return_value=Response(200, json={"groups": {"1": {}}, "revision": 1})
        )

        client = MetabaseClient(host=host, api_key=api_key)
        graph = client.permissions.get_graph()

        assert "groups" in graph
        assert graph["revision"] == 1

    def test_update_graph(self, respx_mock, host: str, api_key: str) -> None:
        """Test updating permissions graph."""
        route = respx.put(f"{host}/api/permissions/graph").mock(
            return_value=Response(200, json={"groups": {"1": {}}, "revision": 2})
        )

        client = MetabaseClient(host=host, api_key=api_key)
        graph = client.permissions.update_graph({"groups": {"1": {}}, "revision": 1})

        assert graph["revision"] == 2


class TestAsyncPermissionsAPI:
    """Tests for asynchronous Permissions API."""

    @pytest.mark.asyncio
    async def test_list_groups(self, respx_mock, host: str, api_key: str) -> None:
        """Test async listing groups."""
        route = respx.get(f"{host}/api/permissions/group").mock(
            return_value=Response(
                200,
                json=[
                    {"id": 1, "name": "Administrators"},
                ],
            )
        )

        client = AsyncMetabaseClient(host=host, api_key=api_key)
        groups = await client.permissions.list_groups()

        assert len(groups) == 1
        assert route.call_count == 1
