"""Card models for metabase-py."""

from typing import Any

from pydantic import Field

from metabase_py.models.common import MetabaseModel, TimestampMixin


class Card(TimestampMixin):
    """Card (question) model.

    Attributes:
        id: Card ID
        name: Card name
        description: Card description
        display: Display type (table, scalar, bar, line, pie, etc.)
        dataset_query: The query definition (MBQL or native)
        visualization_settings: Visualization configuration
        collection_id: Parent collection ID
        collection: Parent collection object
        cache_ttl: Cache TTL in seconds
        archived: Whether card is archived
        creator_id: ID of user who created card
        table_id: Source table ID
        database_id: Source database ID
        enable_embedding: Whether embedding is enabled
        embedding_params: Embedding parameters
        result_metadata: Metadata about query results
        can_write: Whether current user can write
        can_read: Whether current user can read
    """

    id: int | None = None
    name: str | None = None
    description: str | None = None
    display: str | None = None
    dataset_query: dict[str, Any] | None = None
    visualization_settings: dict[str, Any] = Field(default_factory=dict)
    collection_id: int | None = None
    collection: dict[str, Any] | None = None
    cache_ttl: int | None = None
    archived: bool = False
    creator_id: int | None = None
    table_id: int | None = None
    database_id: int | None = None
    enable_embedding: bool = False
    embedding_params: dict[str, str] | None = None
    result_metadata: list[dict[str, Any]] | None = None
    can_write: bool = False
    can_read: bool = True


class CreateCardRequest(MetabaseModel):
    """Request body for creating a card.

    Attributes:
        name: Card name (required)
        display: Display type (required)
        dataset_query: Query definition (required)
        description: Card description
        collection_id: Parent collection ID
        cache_ttl: Cache TTL in seconds
        visualization_settings: Visualization config
    """

    name: str
    display: str
    dataset_query: dict[str, Any]
    description: str | None = None
    collection_id: int | None = None
    cache_ttl: int | None = None
    visualization_settings: dict[str, Any] | None = None


class UpdateCardRequest(MetabaseModel):
    """Request body for updating a card."""

    name: str | None = None
    description: str | None = None
    display: str | None = None
    dataset_query: dict[str, Any] | None = None
    collection_id: int | None = None
    cache_ttl: int | None = None
    archived: bool | None = None
    enable_embedding: bool | None = None
    embedding_params: dict[str, str] | None = None
    visualization_settings: dict[str, Any] | None = None
