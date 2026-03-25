"""Collection models for metabase-py."""

from pydantic import Field

from metabase_py.models.common import MetabaseModel, TimestampMixin


class Collection(TimestampMixin):
    """Collection model.

    Collections are folders for organizing dashboards and cards.

    Attributes:
        id: Collection ID
        name: Collection name
        description: Collection description
        color: Color hex code (e.g., "#509EE3")
        parent_id: Parent collection ID (None for root)
        parent: Parent collection object
        authority_level: "official" for official collections
        slug: URL-safe identifier
        path: Full path of collection IDs
        archive_log: Archive history
        can_write: Whether current user can write
        can_read: Whether current user can read
        children: Child collections
        cards: Cards in this collection (when include_cards=true)
        dashboards: Dashboards in this collection
    """

    id: int | None = None
    name: str | None = None
    description: str | None = None
    color: str | None = None
    parent_id: int | None = None
    parent: dict | None = None
    authority_level: str | None = None
    slug: str | None = None
    path: list[int] = Field(default_factory=list)
    archive_log: list[dict] | None = None
    can_write: bool = False
    can_read: bool = True
    children: list[dict] | None = None
    cards: list[dict] | None = None
    dashboards: list[dict] | None = None


class CollectionItem(MetabaseModel):
    """An item (card, dashboard, or collection) within a collection.

    Attributes:
        id: Item ID
        model: Model type (card, dashboard, collection)
        name: Item name
        description: Item description
        collection_id: Parent collection ID
        collection: Parent collection
        can_write: Whether current user can write
        can_read: Whether current user can read
    """

    id: int
    model: str
    name: str | None = None
    description: str | None = None
    collection_id: int | None = None
    collection: dict | None = None
    can_write: bool = False
    can_read: bool = True


class CreateCollectionRequest(MetabaseModel):
    """Request body for creating a collection.

    Attributes:
        name: Collection name (required)
        description: Collection description
        color: Color hex code
        parent_id: Parent collection ID
        authority_level: "official" for official collections
    """

    name: str
    description: str | None = None
    color: str | None = None
    parent_id: int | None = None
    authority_level: str | None = None


class UpdateCollectionRequest(MetabaseModel):
    """Request body for updating a collection."""

    name: str | None = None
    description: str | None = None
    color: str | None = None
    parent_id: int | None = None
    authority_level: str | None = None
    archived: bool | None = None
