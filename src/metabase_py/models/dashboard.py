"""Dashboard models for metabase-py."""

from typing import Any

from pydantic import Field

from metabase_py.models.common import MetabaseModel, TimestampMixin


class DashboardCard(MetabaseModel):
    """A card (question) on a dashboard.

    Attributes:
        id: Dashcard ID
        card_id: The card ID this dashcard displays
        dashboard_id: Parent dashboard ID
        parameter_id: Connected parameter ID
        parameter_mappings: Parameter mappings
        series: Additional cards for series
        row: Row position
        col: Column position
        size_x: Width in grid units
        size_y: Height in grid units
    """

    id: int | None = None
    card_id: int | None = None
    dashboard_id: int | None = None
    parameter_id: str | None = None
    parameter_mappings: list[dict[str, Any]] = Field(default_factory=list)
    series: list[int] = Field(default_factory=list)
    row: int | None = None
    col: int | None = None
    size_x: int | None = None
    size_y: int | None = None


class Dashboard(TimestampMixin):
    """Dashboard model.

    Attributes:
        id: Dashboard ID
        name: Dashboard name
        description: Dashboard description
        collection_id: Parent collection ID
        collection: Parent collection object
        parameters: Dashboard parameters (filters)
        cache_ttl: Cache TTL in seconds
        archived: Whether dashboard is archived
        creator_id: ID of user who created dashboard
        ordered_cards: Cards on the dashboard
        can_write: Whether current user can write
        can_read: Whether current user can read
    """

    id: int | None = None
    name: str | None = None
    description: str | None = None
    collection_id: int | None = None
    collection: dict[str, Any] | None = None
    parameters: list[dict[str, Any]] = Field(default_factory=list)
    cache_ttl: int | None = None
    archived: bool = False
    creator_id: int | None = None
    ordered_cards: list[dict[str, Any]] = Field(default_factory=list)
    can_write: bool = False
    can_read: bool = True
    enable_embedding: bool = False
    embedding_params: dict[str, str] | None = None


class CreateDashboardRequest(MetabaseModel):
    """Request body for creating a dashboard.

    Attributes:
        name: Dashboard name (required)
        description: Dashboard description
        collection_id: Parent collection ID
        parameters: Dashboard parameters
        cache_ttl: Cache TTL in seconds
    """

    name: str
    description: str | None = None
    collection_id: int | None = None
    parameters: list[dict[str, Any]] | None = None
    cache_ttl: int | None = None


class UpdateDashboardRequest(MetabaseModel):
    """Request body for updating a dashboard.

    Attributes:
        name: New dashboard name
        description: New description
        collection_id: New parent collection
        parameters: New parameters
        cache_ttl: New cache TTL
        archived: Archive/unarchive
    """

    name: str | None = None
    description: str | None = None
    collection_id: int | None = None
    parameters: list[dict[str, Any]] | None = None
    cache_ttl: int | None = None
    archived: bool | None = None
