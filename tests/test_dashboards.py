"""Tests for Dashboard API."""

import respx
from httpx import Response

from metabase_py import MetabaseClient


class TestDashboardAPI:
    """Tests for DashboardAPI class."""

    def test_list_dashboards(self, host: str, api_key: str, mock_dashboards: list) -> None:
        """Test listing dashboards."""
        with respx.mock:
            route = respx.get(f"{host}/api/dashboard").mock(
                return_value=Response(200, json=mock_dashboards)
            )
            client = MetabaseClient(host=host, api_key=api_key)
            result = client.dashboards.list()
            assert len(result) == 3
            assert result[0]["name"] == "Test Dashboard"

    def test_get_dashboard(self, host: str, api_key: str, mock_dashboard: dict) -> None:
        """Test getting a single dashboard."""
        with respx.mock:
            route = respx.get(f"{host}/api/dashboard/1").mock(
                return_value=Response(200, json=mock_dashboard)
            )
            client = MetabaseClient(host=host, api_key=api_key)
            result = client.dashboards.get(1)
            assert result["id"] == 1
            assert result["name"] == "Test Dashboard"

    def test_create_dashboard(self, host: str, api_key: str, mock_dashboard: dict) -> None:
        """Test creating a dashboard."""
        with respx.mock:
            route = respx.post(f"{host}/api/dashboard").mock(
                return_value=Response(200, json=mock_dashboard)
            )
            client = MetabaseClient(host=host, api_key=api_key)
            result = client.dashboards.create(name="Test Dashboard")
            assert result["name"] == "Test Dashboard"

    def test_update_dashboard(self, host: str, api_key: str, mock_dashboard: dict) -> None:
        """Test updating a dashboard."""
        updated = {**mock_dashboard, "name": "Updated Name"}
        with respx.mock:
            route = respx.put(f"{host}/api/dashboard/1").mock(
                return_value=Response(200, json=updated)
            )
            client = MetabaseClient(host=host, api_key=api_key)
            result = client.dashboards.update(1, name="Updated Name")
            assert result["name"] == "Updated Name"

    def test_delete_dashboard(self, host: str, api_key: str) -> None:
        """Test deleting a dashboard."""
        with respx.mock:
            route = respx.delete(f"{host}/api/dashboard/1").mock(
                return_value=Response(204, content=b"")
            )
            client = MetabaseClient(host=host, api_key=api_key)
            result = client.dashboards.delete(1)
            assert result is None
