"""Common models for metabase-py."""

from datetime import datetime
from typing import Any, Generic, TypeVar

from pydantic import BaseModel, ConfigDict, Field


class MetabaseModel(BaseModel):
    """Base model for all Metabase models.

    Provides common configuration for Pydantic models.
    """

    model_config = ConfigDict(
        populate_by_name=True,
        from_attributes=True,
    )


class TimestampMixin(MetabaseModel):
    """Mixin for models with created_at and updated_at timestamps."""

    created_at: datetime | None = Field(default=None, alias="created_at")
    updated_at: datetime | None = Field(default=None, alias="updated_at")


T = TypeVar("T", bound=MetabaseModel)


class ListParams(BaseModel):
    """Parameters for list endpoints.

    Attributes:
        limit: Maximum number of items to return (default: 100)
        offset: Number of items to skip (for pagination)
    """

    limit: int | None = Field(default=100, ge=0, le=1000)
    offset: int | None = Field(default=0, ge=0)


class PaginationResult(MetabaseModel, Generic[T]):
    """Result of a paginated list operation.

    Attributes:
        data: List of items
        total: Total number of items (if available)
        limit: Limit used for this request
        offset: Offset used for this request
    """

    data: list[T]
    total: int | None = None
    limit: int | None = None
    offset: int | None = None


class ErrorResponse(MetabaseModel):
    """Error response from Metabase API.

    Attributes:
        message: Error message
        errors: Dictionary of field-specific errors
    """

    message: str | None = None
    errors: dict[str, str] | None = None


class User(MetabaseModel):
    """User model.

    Attributes:
        id: User ID
        first_name: User's first name
        last_name: User's last name
        email: User's email
        common_name: Full name (first_name + last_name)
        is_superuser: Whether user is an admin
    """

    id: int
    first_name: str | None = None
    last_name: str | None = None
    email: str | None = None
    common_name: str | None = None
    is_superuser: bool = False


class Collection(MetabaseModel):
    """Collection model.

    Collections are folders for organizing dashboards and cards.

    Attributes:
        id: Collection ID
        name: Collection name
        description: Collection description
        color: Color hex code
        parent_id: Parent collection ID (for nested collections)
        authority_level: "official" for official collections
    """

    id: int | None = None
    name: str | None = None
    description: str | None = None
    color: str | None = None
    parent_id: int | None = None
    authority_level: str | None = None


class Database(MetabaseModel):
    """Database model.

    Attributes:
        id: Database ID
        name: Database name
        description: Database description
        db_engine: Database type (postgres, mysql, etc.)
        is_sample: Whether this is a sample database
    """

    id: int | None = None
    name: str | None = None
    description: str | None = None
    db_engine: str | None = None
    is_sample: bool = False


class Table(MetabaseModel):
    """Table model.

    Attributes:
        id: Table ID
        name: Table name
        display_name: Human-readable name
        schema: Schema name
        database_id: Parent database ID
        is_active: Whether table is active
    """

    id: int | None = None
    name: str | None = None
    display_name: str | None = None
    schema: str | None = None
    database_id: int | None = None
    is_active: bool = True


class FieldModel(MetabaseModel):
    """Field (column) model.

    Attributes:
        id: Field ID
        name: Field name
        display_name: Human-readable name
        table_id: Parent table ID
        parent_id: Parent field ID (for nested fields)
        effective_type: The underlying data type
    """

    id: int | None = None
    name: str | None = None
    display_name: str | None = None
    table_id: int | None = None
    parent_id: int | None = None
    effective_type: str | None = None


class Dashboard(MetabaseModel):
    """Dashboard model.

    Attributes:
        id: Dashboard ID
        name: Dashboard name
        description: Dashboard description
        collection_id: Parent collection ID
        parameters: Dashboard parameters (filters)
        cache_ttl: Cache TTL in seconds
    """

    id: int | None = None
    name: str | None = None
    description: str | None = None
    collection_id: int | None = None
    parameters: list[dict[str, Any]] = Field(default_factory=list)
    cache_ttl: int | None = None


class Card(MetabaseModel):
    """Card (question) model.

    Attributes:
        id: Card ID
        name: Card name
        description: Card description
        display: Display type (table, scalar, bar, line, etc.)
        dataset_query: The query definition (MBQL or native)
        visualization_settings: Visualization configuration
        collection_id: Parent collection ID
        cache_ttl: Cache TTL in seconds
    """

    id: int | None = None
    name: str | None = None
    description: str | None = None
    display: str | None = None
    dataset_query: dict[str, Any] | None = None
    visualization_settings: dict[str, Any] = Field(default_factory=dict)
    collection_id: int | None = None
    cache_ttl: int | None = None


class QueryResult(MetabaseModel):
    """Query execution result.

    Attributes:
        status: "completed" or "failed"
        data: Result data with rows and columns
        error: Error message if failed
    """

    status: str | None = None
    data: dict[str, Any] | None = None
    error: str | None = None
