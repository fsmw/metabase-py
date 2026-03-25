"""Action models for metabase-py.

Actions are enterprise features for performing write operations via API.
"""

from typing import Any

from pydantic import Field

from metabase_py.models.common import MetabaseModel, TimestampMixin


class Action(TimestampMixin):
    """Action model.

    Actions allow performing write operations (insert, update, delete)
    on tables via the API.

    Attributes:
        id: Action ID
        name: Action name
        description: Action description
        model_id: Card/Model ID this action belongs to
        type: Action type (query, http, implicit)
        kind: Implicit action kind (row create, row update, row delete)
        database_id: Target database ID
        table_id: Target table ID
        parameters: Action parameters
        parameter_mappings: Parameter to field mappings
        visualization_settings: Visualization configuration
        made_public_by_id: User ID who made it public
        creator_id: User ID who created the action
        credentials: Connection credentials
        response_operation: Response operation type
        prefect: (deprecated)
        state: (deprecated)
    """

    id: int | None = None
    name: str | None = None
    description: str | None = None
    model_id: int | None = None
    type: str | None = None
    kind: str | None = None
    database_id: int | None = None
    table_id: int | None = None
    parameters: list[dict[str, Any]] = Field(default_factory=list)
    parameter_mappings: list[dict[str, Any]] = Field(default_factory=list)
    visualization_settings: dict[str, Any] = Field(default_factory=dict)
    made_public_by_id: int | None = None
    creator_id: int | None = None
    credentials: dict | None = None
    response_operation: dict | None = None
    prefect: bool | None = None
    state: str | None = None


class ImplicitAction(MetabaseModel):
    """Implicit action definition.

    Implicit actions are predefined row-level operations.
    """

    kind: str | None = None


class QueryAction(TimestampMixin):
    """Query action (custom query action).

    Attributes:
        id: Action ID
        name: Action name
        type: Always "query"
        model_id: Card/Model ID
        database_id: Target database ID
        table_id: Target table ID
        dataset_query: The query to execute
    """

    id: int | None = None
    name: str | None = None
    type: str = "query"
    model_id: int | None = None
    database_id: int | None = None
    table_id: int | None = None
    dataset_query: dict[str, Any] | None = None


class HttpAction(TimestampMixin):
    """HTTP action (sends HTTP request to external service).

    Attributes:
        id: Action ID
        name: Action name
        type: Always "http"
        model_id: Card/Model ID
        template: HTTP request template
        response_handle: How to handle response
        error_handle: How to handle errors
    """

    id: int | None = None
    name: str | None = None
    type: str = "http"
    model_id: int | None = None
    template: dict[str, Any] | None = None
    response_handle: str | None = None
    error_handle: str | None = None


class CreateActionRequest(MetabaseModel):
    """Request body for creating an action.

    Attributes:
        name: Action name (required)
        type: Action type (query, http, implicit)
        model_id: Model/Card ID to attach action to
        table_id: Target table ID
        database_id: Target database ID
        dataset_query: Query definition (for query actions)
        parameters: Parameter definitions
        parameter_mappings: Parameter to field mappings
        visualization_settings: Visualization settings
    """

    name: str
    type: str
    model_id: int | None = None
    table_id: int | None = None
    database_id: int | None = None
    dataset_query: dict[str, Any] | None = None
    parameters: list[dict[str, Any]] | None = None
    parameter_mappings: list[dict[str, Any]] | None = None
    visualization_settings: dict[str, Any] | None = None


class ExecuteActionRequest(MetabaseModel):
    """Request body for executing an action.

    Attributes:
        parameters: Parameter values for the action
        parameters_values: Same as parameters (alternate field)
    """

    parameters: dict[str, Any] | None = None
    parameters_values: dict[str, Any] | None = None
