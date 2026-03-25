"""Database models for metabase-py."""

from pydantic import Field

from metabase_py.models.common import MetabaseModel, TimestampMixin


class Database(TimestampMixin):
    """Database model.

    Attributes:
        id: Database ID
        name: Database name
        description: Database description
        db_engine: Database type (postgres, mysql, etc.)
        db_details: Connection details (passwords masked)
        engine: Same as db_engine
        is_sample: Whether this is a sample database
        is_on_demand: Whether to sync on demand
        is_full_sync: Whether to do full sync
        caches_internal_tables: Whether to cache internal tables
        auto_run_query: Whether to auto-run queries
        setting: Database-specific settings
        tables: Tables in this database
        capabilities: Database capabilities
        native_permissions: Native query permissions
        can_write: Whether current user can write
        can_read: Whether current user can read
    """

    id: int | None = None
    name: str | None = None
    description: str | None = None
    db_engine: str | None = None
    engine: str | None = None
    db_details: dict | None = None
    details: dict | None = None
    is_sample: bool = False
    is_on_demand: bool = False
    is_full_sync: bool = True
    caches_internal_tables: bool = False
    auto_run_query: bool = True
    setting: dict | None = None
    tables: list[dict] = Field(default_factory=list)
    capabilities: dict | None = None
    native_permissions: str | None = None
    can_write: bool = False
    can_read: bool = True


class Table(MetabaseModel):
    """Table model.

    Attributes:
        id: Table ID
        db_id: Parent database ID
        name: Table name (e.g., "orders")
        display_name: Human-readable name (e.g., "Orders")
        schema: Schema name (e.g., "public")
        is_active: Whether table is active
        visibility_type: Visibility (nil, hidden, deleted)
        description: Table description
        entity_type: Entity type
        initial_sync_status: Initial sync status
        caveats: Caveats about the table
        points_of_interest: Points of interest
        show_in_getting_started: Whether to show in getting started
        fields: Fields (columns) in this table
        metrics: Metrics defined on this table
        segments: Segments defined on this table
        can_write: Whether current user can write
        can_read: Whether current user can read
    """

    id: int | None = None
    db_id: int | None = Field(default=None, alias="db_id")
    database_id: int | None = None
    name: str | None = None
    display_name: str | None = None
    schema: str | None = None
    is_active: bool = True
    visibility_type: str | None = None
    description: str | None = None
    entity_type: str | None = None
    initial_sync_status: str | None = None
    caveats: str | None = None
    points_of_interest: str | None = None
    show_in_getting_started: bool = False
    fields: list[dict] = Field(default_factory=list)
    metrics: list[dict] = Field(default_factory=list)
    segments: list[dict] = Field(default_factory=list)
    can_write: bool = False
    can_read: bool = True


class FieldModel(MetabaseModel):
    """Field (column) model.

    Attributes:
        id: Field ID
        table_id: Parent table ID
        name: Field name (e.g., "total")
        display_name: Human-readable name
        description: Field description
        base_type: Base type (e.g., "Integer", "Text")
        effective_type: Effective type after coercion
        coercion_strategy: Coercion strategy
        semantic_type: Semantic type (e.g., "currency", "latitude")
        fk_target_field_id: Foreign key target field ID
        target: Target field object
        parent_id: Parent field ID (for nested fields)
        parent: Parent field object
        nesting: Nesting information
        dimensions: Field dimensions
        has_field_values: How field values are treated
        values: Possible values for this field
        mapping: Value mapping
        is_checklist: Whether to show checklist
        is Castle: Whether field uses Castle
        json_unfolding: Whether to unfold JSON
        visibility_type: Visibility (normal, details-only, hidden, retired)
        settings: Field settings
        caveats: Caveats
        points_of_interest: Points of interest
        can_write: Whether current user can write
        can_read: Whether current user can read
    """

    id: int | None = None
    table_id: int | None = None
    name: str | None = None
    display_name: str | None = None
    description: str | None = None
    base_type: str | None = None
    effective_type: str | None = None
    coercion_strategy: str | None = None
    semantic_type: str | None = None
    fk_target_field_id: int | None = None
    target: dict | None = None
    parent_id: int | None = None
    parent: dict | None = None
    nesting: list[dict] | None = None
    dimensions: list[dict] | None = None
    has_field_values: str | None = None
    values: list | None = None
    mapping: dict | None = None
    is_checklist: bool | None = None
    is_castle: bool | None = None
    json_unfolding: bool = False
    visibility_type: str | None = None
    settings: dict | None = None
    caveats: str | None = None
    points_of_interest: str | None = None
    can_write: bool = False
    can_read: bool = True


class CreateDatabaseRequest(MetabaseModel):
    """Request body for adding a database.

    Attributes:
        name: Database name
        engine: Database type (required)
        details: Connection details
        auto_run_query: Whether to auto-run queries
        is_full_sync: Whether to do full sync
        is_on_demand: Whether to sync on demand
    """

    name: str | None = None
    engine: str
    details: dict
    auto_run_query: bool = True
    is_full_sync: bool = True
    is_on_demand: bool = False


class CreateTableRequest(MetabaseModel):
    """Request body for creating a table."""

    name: str
    schema: str | None = None
    display_name: str | None = None
    is_active: bool = True
    description: str | None = None
