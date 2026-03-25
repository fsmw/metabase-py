"""Main Metabase client for metabase-py."""

from __future__ import annotations

import time
from typing import TYPE_CHECKING, Any

import httpx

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
from metabase_py.auth import AuthManager
from metabase_py.config import ClientConfig
from metabase_py.exceptions import (
    AuthenticationError,
    MetabaseError,
    NotFoundError,
    PermissionError,
    RateLimitError,
    ServerError,
    ValidationError,
)

if TYPE_CHECKING:
    from httpx import Response


DEFAULT_RETRY_STATUS_CODES = (429, 503, 504)


class MetabaseClient:
    """Main client for interacting with Metabase API.

    This client provides access to all Metabase API endpoints through
    resource-based interfaces (e.g., client.dashboards, client.cards).

    Attributes:
        config: Client configuration
        actions: Actions API operations (enterprise)
        dashboards: Dashboard API operations
        cards: Card API operations
        collections: Collection API operations
        databases: Database API operations
        tables: Table API operations
        fields: Field API operations
        users: User API operations
        queries: Query execution API
        search: Search API operations
        pulses: Pulses API operations
        permissions: Permissions API operations

    Example:
        >>> client = MetabaseClient(host="https://metabase.example.com", api_key="...")
        >>> dashboards = client.dashboards.list()
        >>> for d in dashboards:
        ...     print(d.id, d.name)
    """

    def __init__(
        self,
        host: str,
        api_key: str | None = None,
        username: str | None = None,
        password: str | None = None,
        timeout: float = 30.0,
        max_retries: int = 3,
        retry_base_delay: float = 1.0,
    ) -> None:
        """Initialize Metabase client.

        Args:
            host: Base URL of Metabase instance
            api_key: API key for authentication (preferred)
            username: Username for session auth
            password: Password for session auth
            timeout: Request timeout in seconds
            max_retries: Maximum retry attempts for rate limit/server errors
            retry_base_delay: Base delay in seconds for exponential backoff
        """
        self.config = ClientConfig(
            host=host.rstrip("/"),
            api_key=api_key,
            username=username,
            password=password,
            timeout=timeout,
            max_retries=max_retries,
        )

        self._http_client = httpx.Client(
            timeout=self.config.timeout,
            limits=httpx.Limits(max_keepalive_connections=5, max_connections=10),
        )
        self._auth = AuthManager(self.config)
        self._retry_base_delay = retry_base_delay

        self.actions = ActionAPI(self)
        self.dashboards = DashboardAPI(self)
        self.cards = CardAPI(self)
        self.collections = CollectionAPI(self)
        self.databases = DatabaseAPI(self)
        self.tables = TableAPI(self)
        self.fields = FieldAPI(self)
        self.users = UserAPI(self)
        self.queries = QueryAPI(self)
        self.search = SearchAPI(self)
        self.pulses = PulseAPI(self)
        self.permissions = PermissionsAPI(self)

    def _get_url(self, endpoint: str) -> str:
        """Build full URL for an endpoint."""
        return f"{self.config.host}{endpoint}"

    def _get_headers(self) -> dict[str, str]:
        """Get headers including auth."""
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json",
        }
        headers.update(self._auth.get_auth_headers())
        return headers

    def _handle_response(self, response: Response) -> Any:
        """Handle HTTP response and raise appropriate exceptions."""
        status = response.status_code

        if 200 <= status < 300:
            if len(response.content) == 0:
                return None
            return response.json()

        if status == 400:
            try:
                data = response.json()
                message = data.get("message", "Validation failed")
            except Exception:
                message = "Bad request"
            raise ValidationError(message=message, status_code=status)

        if status == 401:
            raise AuthenticationError(
                message="Authentication required",
                status_code=status,
            )

        if status == 403:
            raise PermissionError(
                message="Permission denied",
                status_code=status,
            )

        if status == 404:
            raise NotFoundError(
                message="Resource not found",
                status_code=status,
            )

        if status == 429:
            raise RateLimitError(
                message="Rate limit exceeded",
                status_code=status,
            )

        if status >= 500:
            try:
                data = response.json()
                message = data.get("message", "Internal server error")
            except Exception:
                message = "Internal server error"
            raise ServerError(message=message, status_code=status)

        raise MetabaseError(
            message=f"Unexpected error: {response.text}",
            status_code=status,
        )

    def _request_with_retry(
        self,
        method: str,
        url: str,
        headers: dict[str, str],
        retry_count: int = 0,
        **kwargs: Any,
    ) -> Any:
        """Make HTTP request with retry on transient errors.

        Args:
            method: HTTP method (GET, POST, etc.)
            url: Full URL
            headers: Request headers
            retry_count: Current retry attempt
            **kwargs: Additional arguments for httpx request

        Returns:
            Parsed JSON response

        Raises:
            RateLimitError: After max retries on 429
            ServerError: After max retries on 5xx
        """
        if method == "GET":
            response = self._http_client.get(url, headers=headers, **kwargs)
        elif method == "POST":
            response = self._http_client.post(url, headers=headers, **kwargs)
        elif method == "PUT":
            response = self._http_client.put(url, headers=headers, **kwargs)
        elif method == "DELETE":
            response = self._http_client.delete(url, headers=headers, **kwargs)
        else:
            raise ValueError(f"Unsupported HTTP method: {method}")

        if (
            response.status_code in DEFAULT_RETRY_STATUS_CODES
            and retry_count < self.config.max_retries
        ):
            delay = self._retry_base_delay * (2**retry_count)
            time.sleep(delay)
            return self._request_with_retry(method, url, headers, retry_count + 1, **kwargs)

        return self._handle_response(response)

    def get(self, endpoint: str, params: dict[str, Any] | None = None) -> Any:
        """Make GET request.

        Args:
            endpoint: API endpoint path
            params: Query parameters

        Returns:
            Parsed JSON response
        """
        url = self._get_url(endpoint)
        headers = self._get_headers()
        return self._request_with_retry("GET", url, headers, params=params)

    def post(
        self,
        endpoint: str,
        json: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
    ) -> Any:
        """Make POST request.

        Args:
            endpoint: API endpoint path
            json: JSON body
            params: Query parameters

        Returns:
            Parsed JSON response
        """
        url = self._get_url(endpoint)
        headers = self._get_headers()
        return self._request_with_retry("POST", url, headers, json=json, params=params)

    def put(
        self,
        endpoint: str,
        json: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
    ) -> Any:
        """Make PUT request.

        Args:
            endpoint: API endpoint path
            json: JSON body
            params: Query parameters

        Returns:
            Parsed JSON response
        """
        url = self._get_url(endpoint)
        headers = self._get_headers()
        return self._request_with_retry("PUT", url, headers, json=json, params=params)

    def delete(self, endpoint: str, params: dict[str, Any] | None = None) -> Any:
        """Make DELETE request.

        Args:
            endpoint: API endpoint path
            params: Query parameters

        Returns:
            Parsed JSON response
        """
        url = self._get_url(endpoint)
        headers = self._get_headers()
        return self._request_with_retry("DELETE", url, headers, params=params)

    def login(self) -> str:
        """Log in with username/password (session auth only).

        Returns:
            Session ID

        Raises:
            RuntimeError: If using API key auth
        """
        if self.config.uses_api_key:
            raise RuntimeError("Cannot login when using API key auth")

        import asyncio

        from httpx import AsyncClient

        async def _login() -> str:
            async with AsyncClient(timeout=self.config.timeout) as client:
                return await self._auth.login(client)

        return asyncio.run(_login())

    def logout(self) -> None:
        """Log out and clear session (session auth only)."""
        if not self._auth.is_logged_in:
            return

        import asyncio

        from httpx import AsyncClient

        async def _logout() -> None:
            async with AsyncClient(timeout=self.config.timeout) as client:
                await self._auth.logout(client)

        asyncio.run(_logout())

    def close(self) -> None:
        """Close the HTTP client."""
        self._http_client.close()

    def __enter__(self) -> MetabaseClient:
        return self

    def __exit__(self, exc_type: Any, exc_val: Any, exc_tb: Any) -> None:
        self.close()


class AsyncMetabaseClient:
    """Async version of MetabaseClient.

    Use this for async applications with httpx.

    Example:
        >>> async with AsyncMetabaseClient(host="...", api_key="...") as client:
        >>>     dashboards = await client.dashboards.list()
    """

    def __init__(
        self,
        host: str,
        api_key: str | None = None,
        username: str | None = None,
        password: str | None = None,
        timeout: float = 30.0,
        max_retries: int = 3,
        retry_base_delay: float = 1.0,
    ) -> None:
        """Initialize async Metabase client."""
        self.config = ClientConfig(
            host=host.rstrip("/"),
            api_key=api_key,
            username=username,
            password=password,
            timeout=timeout,
            max_retries=max_retries,
        )

        self._http_client = httpx.AsyncClient(
            timeout=self.config.timeout,
            limits=httpx.Limits(max_keepalive_connections=5, max_connections=10),
        )
        self._auth = AuthManager(self.config)
        self._retry_base_delay = retry_base_delay

        self.actions = AsyncActionAPI(self)
        self.dashboards = AsyncDashboardAPI(self)
        self.cards = AsyncCardAPI(self)
        self.collections = AsyncCollectionAPI(self)
        self.databases = AsyncDatabaseAPI(self)
        self.tables = AsyncTableAPI(self)
        self.fields = AsyncFieldAPI(self)
        self.users = AsyncUserAPI(self)
        self.queries = AsyncQueryAPI(self)
        self.search = AsyncSearchAPI(self)
        self.pulses = AsyncPulseAPI(self)
        self.permissions = AsyncPermissionsAPI(self)

    def _get_url(self, endpoint: str) -> str:
        return f"{self.config.host}{endpoint}"

    def _get_headers(self) -> dict[str, str]:
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json",
        }
        headers.update(self._auth.get_auth_headers())
        return headers

    async def _handle_response(self, response: httpx.Response) -> Any:
        status = response.status_code

        if 200 <= status < 300:
            if len(response.content) == 0:
                return None
            return response.json()

        if status == 400:
            try:
                data = response.json()
                message = data.get("message", "Validation failed")
            except Exception:
                message = "Bad request"
            raise ValidationError(message=message, status_code=status)

        if status == 401:
            raise AuthenticationError(message="Authentication required", status_code=status)

        if status == 403:
            raise PermissionError(message="Permission denied", status_code=status)

        if status == 404:
            raise NotFoundError(message="Resource not found", status_code=status)

        if status == 429:
            raise RateLimitError(message="Rate limit exceeded", status_code=status)

        if status >= 500:
            try:
                data = response.json()
                message = data.get("message", "Internal server error")
            except Exception:
                message = "Internal server error"
            raise ServerError(message=message, status_code=status)

        raise MetabaseError(message=f"Unexpected error: {response.text}", status_code=status)

    async def _request_with_retry(
        self,
        method: str,
        url: str,
        headers: dict[str, str],
        retry_count: int = 0,
        **kwargs: Any,
    ) -> Any:
        """Make async HTTP request with retry on transient errors."""
        import asyncio

        if method == "GET":
            response = await self._http_client.get(url, headers=headers, **kwargs)
        elif method == "POST":
            response = await self._http_client.post(url, headers=headers, **kwargs)
        elif method == "PUT":
            response = await self._http_client.put(url, headers=headers, **kwargs)
        elif method == "DELETE":
            response = await self._http_client.delete(url, headers=headers, **kwargs)
        else:
            raise ValueError(f"Unsupported HTTP method: {method}")

        if (
            response.status_code in DEFAULT_RETRY_STATUS_CODES
            and retry_count < self.config.max_retries
        ):
            delay = self._retry_base_delay * (2**retry_count)
            await asyncio.sleep(delay)
            return await self._request_with_retry(method, url, headers, retry_count + 1, **kwargs)

        return await self._handle_response(response)

    async def get(self, endpoint: str, params: dict[str, Any] | None = None) -> Any:
        url = self._get_url(endpoint)
        headers = self._get_headers()
        return await self._request_with_retry("GET", url, headers, params=params)

    async def post(
        self,
        endpoint: str,
        json: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
    ) -> Any:
        url = self._get_url(endpoint)
        headers = self._get_headers()
        return await self._request_with_retry("POST", url, headers, json=json, params=params)

    async def put(
        self,
        endpoint: str,
        json: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
    ) -> Any:
        url = self._get_url(endpoint)
        headers = self._get_headers()
        return await self._request_with_retry("PUT", url, headers, json=json, params=params)

    async def delete(self, endpoint: str, params: dict[str, Any] | None = None) -> Any:
        url = self._get_url(endpoint)
        headers = self._get_headers()
        return await self._request_with_retry("DELETE", url, headers, params=params)

    async def login(self) -> str:
        """Log in with username/password."""
        if self.config.uses_api_key:
            raise RuntimeError("Cannot login when using API key auth")
        return await self._auth.login(self._http_client)

    async def logout(self) -> None:
        """Log out and clear session."""
        if self._auth.is_logged_in:
            await self._auth.logout(self._http_client)

    async def close(self) -> None:
        """Close the async HTTP client."""
        await self._http_client.aclose()

    async def __aenter__(self) -> AsyncMetabaseClient:
        return self

    async def __aexit__(self, exc_type: Any, exc_val: Any, exc_tb: Any) -> None:
        await self.close()
