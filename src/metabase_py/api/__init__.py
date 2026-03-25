"""API modules for metabase-py."""

from metabase_py.api.actions import ActionAPI, AsyncActionAPI
from metabase_py.api.cards import AsyncCardAPI, CardAPI
from metabase_py.api.collections import AsyncCollectionAPI, CollectionAPI
from metabase_py.api.dashboards import AsyncDashboardAPI, DashboardAPI
from metabase_py.api.databases import AsyncDatabaseAPI, DatabaseAPI
from metabase_py.api.fields import AsyncFieldAPI, FieldAPI
from metabase_py.api.permissions import AsyncPermissionsAPI, PermissionsAPI
from metabase_py.api.pulses import AsyncPulseAPI, PulseAPI
from metabase_py.api.queries import AsyncQueryAPI, QueryAPI
from metabase_py.api.search import AsyncSearchAPI, SearchAPI
from metabase_py.api.tables import AsyncTableAPI, TableAPI
from metabase_py.api.users import AsyncUserAPI, UserAPI

__all__ = [
    "ActionAPI",
    "AsyncActionAPI",
    "CardAPI",
    "AsyncCardAPI",
    "CollectionAPI",
    "AsyncCollectionAPI",
    "DashboardAPI",
    "AsyncDashboardAPI",
    "DatabaseAPI",
    "AsyncDatabaseAPI",
    "FieldAPI",
    "AsyncFieldAPI",
    "PermissionsAPI",
    "AsyncPermissionsAPI",
    "PulseAPI",
    "AsyncPulseAPI",
    "QueryAPI",
    "AsyncQueryAPI",
    "SearchAPI",
    "AsyncSearchAPI",
    "TableAPI",
    "AsyncTableAPI",
    "UserAPI",
    "AsyncUserAPI",
]
