"""Configuration for Metabase client."""

from dataclasses import dataclass


@dataclass
class ClientConfig:
    """Configuration for MetabaseClient.

    Attributes:
        host: Base URL of Metabase instance (e.g., "https://metabase.example.com")
        api_key: API key for authentication (preferred for server-to-server)
        username: Username for session authentication (use with password)
        password: Password for session authentication (use with username)
        timeout: Request timeout in seconds (default: 30)
        max_retries: Maximum number of retry attempts (default: 3)
    """

    host: str
    api_key: str | None = None
    username: str | None = None
    password: str | None = None
    timeout: float = 30.0
    max_retries: int = 3

    def __post_init__(self) -> None:
        """Validate configuration after initialization."""
        if not self.host:
            raise ValueError("host is required")

        if self.api_key and (self.username or self.password):
            raise ValueError("Cannot use both api_key and username/password authentication")

        if self.username and not self.password:
            raise ValueError("password is required when username is provided")

        if self.password and not self.username:
            raise ValueError("username is required when password is provided")

        if not self.api_key and not self.username:
            raise ValueError("Either api_key or username/password is required")

    @property
    def uses_api_key(self) -> bool:
        """Check if using API key authentication."""
        return self.api_key is not None


@dataclass
class APIEndpoints:
    """Base API endpoints for Metabase.

    These constants define the REST API paths used by the client.
    """

    BASE: str = "/api"

    SESSION: str = "/api/session"
    DASHBOARD: str = "/api/dashboard"
    CARD: str = "/api/card"
    CARDS: str = "/api/cards"
    COLLECTION: str = "/api/collection"
    DATABASE: str = "/api/database"
    TABLE: str = "/api/table"
    FIELD: str = "/api/field"
    USER: str = "/api/user"
    DATASET: str = "/api/dataset"
    SEARCH: str = "/api/search"
    PERMISSIONS: str = "/api/permissions"
    PULSE: str = "/api/pulse"
    ACTION: str = "/api/action"
    TIMELINE: str = "/api/timeline"
