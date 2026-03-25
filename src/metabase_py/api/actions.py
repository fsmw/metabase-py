"""Actions API for Metabase.

Actions are an enterprise feature for performing write operations via API.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from metabase_py.client import AsyncMetabaseClient, MetabaseClient

API_ENDPOINT = "/api/action"


class ActionAPI:
    """Synchronous Action API.

    Actions allow performing write operations (insert, update, delete) on tables.

    Example:
        >>> client = MetabaseClient(host="...", api_key="...")
        >>> # Execute a query action
        >>> result = client.actions.execute(action_id=1, parameters={"id": 123})
    """

    def __init__(self, client: MetabaseClient) -> None:
        self._client = client

    def list(self) -> list[dict[str, Any]]:
        """List all actions.

        Returns:
            List of action dictionaries
        """
        return self._client.get(API_ENDPOINT)

    def get(self, action_id: int) -> dict[str, Any]:
        """Get an action by ID.

        Args:
            action_id: Action ID

        Returns:
            Action dictionary
        """
        return self._client.get(f"{API_ENDPOINT}/{action_id}")

    def create(
        self,
        name: str,
        type: str,
        model_id: int | None = None,
        table_id: int | None = None,
        database_id: int | None = None,
        dataset_query: dict[str, Any] | None = None,
        parameters: list[dict[str, Any]] | None = None,
        parameter_mappings: list[dict[str, Any]] | None = None,
        visualization_settings: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Create an action.

        Args:
            name: Action name (required)
            type: Action type - 'query', 'http', or 'implicit' (required)
            model_id: Model/Card ID to attach action to
            table_id: Target table ID
            database_id: Target database ID
            dataset_query: Query definition (for query actions)
            parameters: Parameter definitions
            parameter_mappings: Parameter to field mappings
            visualization_settings: Visualization settings

        Returns:
            Created action dictionary
        """
        data: dict[str, Any] = {"name": name, "type": type}
        if model_id is not None:
            data["model_id"] = model_id
        if table_id is not None:
            data["table_id"] = table_id
        if database_id is not None:
            data["database_id"] = database_id
        if dataset_query is not None:
            data["dataset_query"] = dataset_query
        if parameters is not None:
            data["parameters"] = parameters
        if parameter_mappings is not None:
            data["parameter_mappings"] = parameter_mappings
        if visualization_settings is not None:
            data["visualization_settings"] = visualization_settings

        return self._client.post(API_ENDPOINT, json=data)

    def update(
        self,
        action_id: int,
        name: str | None = None,
        type: str | None = None,
        model_id: int | None = None,
        table_id: int | None = None,
        database_id: int | None = None,
        dataset_query: dict[str, Any] | None = None,
        parameters: list[dict[str, Any]] | None = None,
        parameter_mappings: list[dict[str, Any]] | None = None,
        visualization_settings: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Update an action.

        Args:
            action_id: Action ID
            name: New action name
            type: New action type
            model_id: New model ID
            table_id: New table ID
            database_id: New database ID
            dataset_query: New query definition
            parameters: New parameters
            parameter_mappings: New parameter mappings
            visualization_settings: New visualization settings

        Returns:
            Updated action dictionary
        """
        data: dict[str, Any] = {}
        if name is not None:
            data["name"] = name
        if type is not None:
            data["type"] = type
        if model_id is not None:
            data["model_id"] = model_id
        if table_id is not None:
            data["table_id"] = table_id
        if database_id is not None:
            data["database_id"] = database_id
        if dataset_query is not None:
            data["dataset_query"] = dataset_query
        if parameters is not None:
            data["parameters"] = parameters
        if parameter_mappings is not None:
            data["parameter_mappings"] = parameter_mappings
        if visualization_settings is not None:
            data["visualization_settings"] = visualization_settings

        return self._client.put(f"{API_ENDPOINT}/{action_id}", json=data)

    def delete(self, action_id: int) -> dict[str, Any] | None:
        """Delete an action.

        Args:
            action_id: Action ID

        Returns:
            None on success
        """
        return self._client.delete(f"{API_ENDPOINT}/{action_id}")

    def execute(
        self,
        action_id: int,
        parameters: dict[str, Any] | None = None,
        parameters_values: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Execute an action.

        Args:
            action_id: Action ID to execute
            parameters: Parameter values for the action
            parameters_values: Alternative field for parameter values

        Returns:
            Execution result dictionary
        """
        data: dict[str, Any] = {}
        if parameters is not None:
            data["parameters"] = parameters
        if parameters_values is not None:
            data["parameters_values"] = parameters_values

        return self._client.post(f"{API_ENDPOINT}/{action_id}/execute", json=data)


class AsyncActionAPI:
    """Asynchronous Action API."""

    def __init__(self, client: AsyncMetabaseClient) -> None:
        self._client = client

    async def list(self) -> list[dict[str, Any]]:
        """List all actions."""
        return await self._client.get(API_ENDPOINT)

    async def get(self, action_id: int) -> dict[str, Any]:
        """Get an action by ID."""
        return await self._client.get(f"{API_ENDPOINT}/{action_id}")

    async def create(
        self,
        name: str,
        type: str,
        model_id: int | None = None,
        table_id: int | None = None,
        database_id: int | None = None,
        dataset_query: dict[str, Any] | None = None,
        parameters: list[dict[str, Any]] | None = None,
        parameter_mappings: list[dict[str, Any]] | None = None,
        visualization_settings: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Create an action."""
        data: dict[str, Any] = {"name": name, "type": type}
        if model_id is not None:
            data["model_id"] = model_id
        if table_id is not None:
            data["table_id"] = table_id
        if database_id is not None:
            data["database_id"] = database_id
        if dataset_query is not None:
            data["dataset_query"] = dataset_query
        if parameters is not None:
            data["parameters"] = parameters
        if parameter_mappings is not None:
            data["parameter_mappings"] = parameter_mappings
        if visualization_settings is not None:
            data["visualization_settings"] = visualization_settings

        return await self._client.post(API_ENDPOINT, json=data)

    async def update(
        self,
        action_id: int,
        name: str | None = None,
        type: str | None = None,
        model_id: int | None = None,
        table_id: int | None = None,
        database_id: int | None = None,
        dataset_query: dict[str, Any] | None = None,
        parameters: list[dict[str, Any]] | None = None,
        parameter_mappings: list[dict[str, Any]] | None = None,
        visualization_settings: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Update an action."""
        data: dict[str, Any] = {}
        if name is not None:
            data["name"] = name
        if type is not None:
            data["type"] = type
        if model_id is not None:
            data["model_id"] = model_id
        if table_id is not None:
            data["table_id"] = table_id
        if database_id is not None:
            data["database_id"] = database_id
        if dataset_query is not None:
            data["dataset_query"] = dataset_query
        if parameters is not None:
            data["parameters"] = parameters
        if parameter_mappings is not None:
            data["parameter_mappings"] = parameter_mappings
        if visualization_settings is not None:
            data["visualization_settings"] = visualization_settings

        return await self._client.put(f"{API_ENDPOINT}/{action_id}", json=data)

    async def delete(self, action_id: int) -> dict[str, Any] | None:
        """Delete an action."""
        return await self._client.delete(f"{API_ENDPOINT}/{action_id}")

    async def execute(
        self,
        action_id: int,
        parameters: dict[str, Any] | None = None,
        parameters_values: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Execute an action."""
        data: dict[str, Any] = {}
        if parameters is not None:
            data["parameters"] = parameters
        if parameters_values is not None:
            data["parameters_values"] = parameters_values

        return await self._client.post(f"{API_ENDPOINT}/{action_id}/execute", json=data)
