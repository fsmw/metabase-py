"""Search models for metabase-py."""

from pydantic import Field

from metabase_py.models.common import MetabaseModel


class SearchResult(MetabaseModel):
    """A search result item.

    Attributes:
        id: Item ID
        name: Item name
        description: Item description
        model: Model type (card, dashboard, collection, database, table, segment, metric)
        model_id: ID of the model instance
        collection_id: Parent collection ID
        collection: Parent collection name
        collection_position: Position in collection
        ptable_id: Parent table ID
        ptable: Parent table name
        database_id: Parent database ID
        database: Parent database name
        table_id: Table ID
        table: Table name
        field_id: Field ID
        field: Field name
        segment_id: Segment ID
        segment: Segment name
        metric_id: Metric ID
        metric: Metric name
        last_editor_id: ID of user who last edited
        last_editor_name: Name of user who last edited
        created_at: When item was created
        updated_at: When item was last updated
        archived: Whether item is archived
        archived_directly: Whether archived directly
        breadcrumbs: Breadcrumb path
        counter: Counter
        can_write: Whether current user can write
        can_read: Whether current user can read
        initial_sync_status: Initial sync status
    """

    id: int | None = None
    name: str | None = None
    description: str | None = None
    model: str | None = None
    model_id: int | None = None
    collection_id: int | None = None
    collection: str | None = None
    collection_position: int | None = None
    ptable_id: int | None = None
    ptable: str | None = None
    database_id: int | None = None
    database: str | None = None
    table_id: int | None = None
    table: str | None = None
    field_id: int | None = None
    field: str | None = None
    segment_id: int | None = None
    segment: str | None = None
    metric_id: int | None = None
    metric: str | None = None
    last_editor_id: int | None = None
    last_editor_name: str | None = None
    created_at: str | None = None
    updated_at: str | None = None
    archived: bool = False
    archived_directly: bool | None = None
    breadcrumbs: list[str] = Field(default_factory=list)
    counter: str | None = None
    can_write: bool = False
    can_read: bool = True
    initial_sync_status: str | None = None


class SearchRequest(MetabaseModel):
    """Request parameters for search.

    Attributes:
        q: Search query string
        models: List of model types to search
        filter_items_in_personal_subcollection: Include personal subcollections
        sort_column: Column to sort by
        sort_direction: Sort direction (asc, desc)
        search_official_collections: Include official collections
    """

    q: str | None = None
    models: list[str] | None = None
    filter_items_in_personal_subcollection: bool | None = None
    sort_column: str | None = None
    sort_direction: str | None = None
    search_official_collections: str | None = None
