"""Tests for Query API."""

import respx
from httpx import Response

from metabase_py import MetabaseClient


class TestQueryAPI:
    """Tests for QueryAPI class."""

    def test_run_mbql_query(
        self,
        client: MetabaseClient,
        host: str,
        mock_query_result: dict,
        respx_mock,
    ) -> None:
        """Test running MBQL query."""
        route = respx.post(f"{host}/api/dataset").mock(
            return_value=Response(200, json=mock_query_result)
        )
        result = client.queries.run_mbql(
            database=1,
            query={"source-table": 1, "aggregation": [["count"]]},
        )
        assert result["status"] == "completed"
        assert "data" in result

    def test_run_mbql_with_parameters(
        self,
        client: MetabaseClient,
        host: str,
        mock_query_result: dict,
        respx_mock,
    ) -> None:
        """Test running MBQL query with parameters."""
        route = respx.post(f"{host}/api/dataset").mock(
            return_value=Response(200, json=mock_query_result)
        )
        result = client.queries.run_mbql(
            database=1,
            query={"source-table": 1},
            parameters=[{"id": "1", "type": "category", "value": "A"}],
        )
        assert result["status"] == "completed"

    def test_run_native_query(
        self,
        client: MetabaseClient,
        host: str,
        mock_query_result: dict,
        respx_mock,
    ) -> None:
        """Test running native SQL query."""
        route = respx.post(f"{host}/api/dataset").mock(
            return_value=Response(200, json=mock_query_result)
        )
        result = client.queries.run_native(
            database=1,
            native={"query": "SELECT * FROM orders LIMIT 10"},
        )
        assert result["status"] == "completed"

    def test_run_native_with_template_tags(
        self,
        client: MetabaseClient,
        host: str,
        mock_query_result: dict,
        respx_mock,
    ) -> None:
        """Test running native query with template tags."""
        route = respx.post(f"{host}/api/dataset").mock(
            return_value=Response(200, json=mock_query_result)
        )
        result = client.queries.run_native(
            database=1,
            native={
                "query": "SELECT * FROM orders WHERE status = {{status}}",
                "template_tags": {
                    "status": {
                        "id": "1",
                        "name": "status",
                        "type": "text",
                        "required": True,
                    }
                },
            },
        )
        assert result["status"] == "completed"

    def test_run_query_ignore_cache(
        self,
        client: MetabaseClient,
        host: str,
        mock_query_result: dict,
        respx_mock,
    ) -> None:
        """Test running query with cache bypass."""
        route = respx.post(f"{host}/api/dataset").mock(
            return_value=Response(200, json=mock_query_result)
        )
        result = client.queries.run_native(
            database=1,
            native={"query": "SELECT 1"},
            ignore_cache=True,
        )
        assert result["status"] == "completed"

    def test_get_query_metadata(
        self,
        client: MetabaseClient,
        host: str,
        respx_mock,
    ) -> None:
        """Test getting query metadata."""
        metadata = {"columns": [{"name": "id"}, {"name": "name"}]}
        route = respx.post(f"{host}/api/dataset/query_metadata").mock(
            return_value=Response(200, json=metadata)
        )
        result = client.queries.get_query_metadata(
            database=1,
            query={"source-table": 1},
        )
        assert "columns" in result

    def test_convert_to_native(
        self,
        client: MetabaseClient,
        host: str,
        respx_mock,
    ) -> None:
        """Test converting MBQL to native query."""
        native_query = {"query": "SELECT * FROM orders", "params": []}
        route = respx.post(f"{host}/api/dataset/native").mock(
            return_value=Response(200, json=native_query)
        )
        result = client.queries.convert_to_native(
            database=1,
            query={"source-table": 1},
        )
        assert "query" in result
