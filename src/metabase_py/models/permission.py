"""Permission models for metabase-py.

Permissions control access to databases, collections, and other resources.
"""

from typing import Any

from pydantic import Field

from metabase_py.models.common import MetabaseModel


class Group(MetabaseModel):
    """User group model.

    Attributes:
        id: Group ID
        name: Group name
        member_count: Number of members
        is_group_group: Whether this is a group of groups
        is_superuser: Whether this is the superuser group
    """

    id: int | None = None
    name: str | None = None
    member_count: int | None = None
    is_group_group: bool = False
    is_superuser: bool = False


class Membership(MetabaseModel):
    """User group membership.

    Attributes:
        id: Membership ID
        user_id: User ID
        group_id: Group ID
        group: Group object
    """

    id: int | None = None
    user_id: int | None = None
    group_id: int | None = None
    group: Group | None = None


class PermissionsGraph(MetabaseModel):
    """Permissions graph structure.

    The permissions graph shows all permissions in a structured format.

    Attributes:
        groups: Map of group ID to permissions
        revision: Graph revision number
    """

    groups: dict[str, Any] = Field(default_factory=dict)
    revision: int | None = None


class DatabasePermissions(MetabaseModel):
    """Database-level permissions.

    Attributes:
        data: Data access permissions (none, limited, full)
        download: Download permissions (none, limited, full)
        data_model: Data model permissions (none, limited, full)
        details: Details permissions (none, limited, full)
    """

    data: str | None = None
    download: dict[str, str] | None = None
    data_model: dict[str, str] | None = None
    details: dict[str, str] | None = None


class CollectionPermissions(MetabaseModel):
    """Collection-level permissions.

    Attributes:
        collection: Collection access (none, read, write)
        subscription: Subscription access (none, read, write)
    """

    collection: str | None = None
    subscription: str | None = None


class CreateGroupRequest(MetabaseModel):
    """Request body for creating a group.

    Attributes:
        name: Group name (required)
    """

    name: str


class UpdateGroupRequest(MetabaseModel):
    """Request body for updating a group.

    Attributes:
        name: New group name
    """

    name: str | None = None


class AddMembersRequest(MetabaseModel):
    """Request body for adding members to a group.

    Attributes:
        members: List of user IDs to add
    """

    members: list[int]


class UpdatePermissionsRequest(MetabaseModel):
    """Request body for updating permissions.

    Attributes:
        groups: Map of group permissions
        revision: Graph revision (must match current)
    """

    groups: dict[str, Any]
    revision: int
