"""metabase-py - Python SDK for Metabase API."""

__version__ = "0.1.0"

from metabase_py.client import AsyncMetabaseClient, MetabaseClient
from metabase_py.exceptions import (
    AuthenticationError,
    MetabaseError,
    NotFoundError,
    PermissionError,
    ValidationError,
)

__all__ = [
    "__version__",
    "MetabaseClient",
    "AsyncMetabaseClient",
    "MetabaseError",
    "AuthenticationError",
    "NotFoundError",
    "PermissionError",
    "ValidationError",
]
