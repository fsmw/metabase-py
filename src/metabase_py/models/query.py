"""Query models for metabase-py."""

from typing import Any

from pydantic import Field

from metabase_py.models.common import MetabaseModel


class QueryResultData(MetabaseModel):
    """Data portion of a query result.

    Attributes:
        rows: Result rows (each row is a list of values)
        cols: Column metadata
        columns: List of column names
        fields: Field metadata
        rows_affected: Number of rows affected (for writes)
        insert_id: Inserted ID (for inserts)
        type: Result type
        download_perms: Download permissions
        native_form: Native query form
    """

    rows: list[list[Any]] = Field(default_factory=list)
    cols: list[dict[str, Any]] = Field(default_factory=list)
    columns: list[str] = Field(default_factory=list)
    fields: list[dict[str, Any]] = Field(default_factory=list)
    rows_affected: int | None = None
    insert_id: int | None = None
    type: str | None = None
    download_perms: str | None = None
    native_form: dict | None = None


class QueryResult(MetabaseModel):
    """Query execution result.

    Attributes:
        status: Query status ("completed", "failed", "running")
        data: Result data with rows, columns, etc.
        error: Error message if failed
        row_count: Number of rows returned
        running_time: Time taken to execute (ms)
        isexecuting: Whether query is still executing
        json_query: The original query
    """

    status: str | None = None
    data: QueryResultData | None = None
    error: str | None = None
    row_count: int | None = None
    running_time: int | None = None
    isexecuting: bool | None = None
    json_query: dict | None = None


class QueryMetadata(MetabaseModel):
    """Query metadata (schema information).

    Attributes:
        database_id: Database ID
        query: The query
        status: Status
        hash: Query hash
        data: Result data with columns and rows
    """

    database_id: int | None = None
    query: dict | None = None
    status: str | None = None
    hash: str | None = None
    data: QueryResultData | None = None


class NativeQueryRequest(MetabaseModel):
    """Request body for a native (SQL) query.

    Attributes:
        query: SQL query string
        template_tags: Template tags for parameters
        parameters: Parameter values
    """

    query: str
    template_tags: dict[str, Any] | None = None


class MBQLQueryRequest(MetabaseModel):
    """Request body for an MBQL query.

    Attributes:
        source_table: Source table ID
        aggregation: Aggregation expressions
        breakout: Breakout expressions
        filters: Filter expressions
        fields: Fields to select
        limit: Row limit
        order_by: Order by expressions
        parameters: Parameter values
    """

    source_table: int | None = None
    aggregation: list[Any] | None = None
    breakout: list[Any] | None = None
    filter: list[Any] | None = None
    filters: list[Any] | None = None
    fields: list[Any] | None = None
    limit: int | None = None
    order_by: list[Any] | None = None
    parameters: list[dict[str, Any]] | None = None


class ConvertToNativeResponse(MetabaseModel):
    """Response from converting MBQL to native SQL.

    Attributes:
        native: Native query with 'query' and 'params'
    """

    native: dict[str, Any] | None = None
