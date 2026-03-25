"""Models for metabase-py."""

from metabase_py.models.action import (
    Action,
    CreateActionRequest,
    ExecuteActionRequest,
    HttpAction,
    ImplicitAction,
    QueryAction,
)
from metabase_py.models.card import (
    Card,
    CreateCardRequest,
    UpdateCardRequest,
)
from metabase_py.models.collection import (
    Collection,
    CollectionItem,
    CreateCollectionRequest,
    UpdateCollectionRequest,
)
from metabase_py.models.common import (
    ErrorResponse,
    ListParams,
    MetabaseModel,
    PaginationResult,
    TimestampMixin,
)
from metabase_py.models.dashboard import (
    CreateDashboardRequest,
    Dashboard,
    DashboardCard,
    UpdateDashboardRequest,
)
from metabase_py.models.database import (
    CreateDatabaseRequest,
    CreateTableRequest,
    Database,
    FieldModel,
    Table,
)
from metabase_py.models.permission import (
    AddMembersRequest,
    CollectionPermissions,
    CreateGroupRequest,
    DatabasePermissions,
    Group,
    Membership,
    PermissionsGraph,
    UpdateGroupRequest,
    UpdatePermissionsRequest,
)
from metabase_py.models.pulse import (
    CreatePulseRequest,
    Pulse,
    PulseCard,
    PulseChannel,
    UpdatePulseRequest,
)
from metabase_py.models.query import (
    ConvertToNativeResponse,
    MBQLQueryRequest,
    NativeQueryRequest,
    QueryMetadata,
    QueryResult,
    QueryResultData,
)
from metabase_py.models.search import (
    SearchRequest,
    SearchResult,
)
from metabase_py.models.user import (
    CreateUserRequest,
    UpdateUserRequest,
    User,
    UserGroupMembership,
)

__all__ = [
    # Action
    "Action",
    "CreateActionRequest",
    "ExecuteActionRequest",
    "HttpAction",
    "ImplicitAction",
    "QueryAction",
    # Card
    "Card",
    "CreateCardRequest",
    "UpdateCardRequest",
    # Collection
    "Collection",
    "CollectionItem",
    "CreateCollectionRequest",
    "UpdateCollectionRequest",
    # Common
    "ErrorResponse",
    "ListParams",
    "MetabaseModel",
    "PaginationResult",
    "TimestampMixin",
    # Dashboard
    "Dashboard",
    "DashboardCard",
    "CreateDashboardRequest",
    "UpdateDashboardRequest",
    # Database
    "Database",
    "FieldModel",
    "Table",
    "CreateDatabaseRequest",
    "CreateTableRequest",
    # Permission
    "Group",
    "Membership",
    "PermissionsGraph",
    "DatabasePermissions",
    "CollectionPermissions",
    "CreateGroupRequest",
    "UpdateGroupRequest",
    "AddMembersRequest",
    "UpdatePermissionsRequest",
    # Pulse
    "Pulse",
    "PulseCard",
    "PulseChannel",
    "CreatePulseRequest",
    "UpdatePulseRequest",
    # Query
    "QueryResult",
    "QueryResultData",
    "QueryMetadata",
    "NativeQueryRequest",
    "MBQLQueryRequest",
    "ConvertToNativeResponse",
    # Search
    "SearchResult",
    "SearchRequest",
    # User
    "User",
    "UserGroupMembership",
    "CreateUserRequest",
    "UpdateUserRequest",
]
