"""Users API for Metabase."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from metabase_py.client import AsyncMetabaseClient, MetabaseClient

API_ENDPOINT = "/api/user"


class UserAPI:
    """Synchronous User API.

    Example:
        >>> client = MetabaseClient(host="...", api_key="...")
        >>> users = client.users.list()
        >>> user = client.users.get(1)
        >>> new_user = client.users.create(email="user@example.com", first_name="John")
    """

    def __init__(self, client: MetabaseClient) -> None:
        self._client = client

    def list(
        self,
        limit: int | None = None,
        offset: int | None = None,
        status: str = "active",
    ) -> list[dict[str, Any]]:
        """List all users.

        Args:
            limit: Maximum users to return
            offset: Offset for pagination
            status: 'active' (default), 'deactivated', 'all'

        Returns:
            List of user dictionaries
        """
        params: dict[str, Any] = {"status": status}
        if limit is not None:
            params["limit"] = limit
        if offset is not None:
            params["offset"] = offset

        return self._client.get(API_ENDPOINT, params=params)

    def get(self, user_id: int) -> dict[str, Any]:
        """Get a user by ID.

        Args:
            user_id: User ID

        Returns:
            User dictionary
        """
        return self._client.get(f"{API_ENDPOINT}/{user_id}")

    def get_current(self) -> dict[str, Any]:
        """Get current user.

        Returns:
            Current user dictionary
        """
        return self._client.get(f"{API_ENDPOINT}/current")

    def me(self) -> dict[str, Any]:
        """Get current user (alias for get_current).

        Returns:
            Current user dictionary
        """
        return self.get_current()

    def create(
        self,
        email: str,
        first_name: str | None = None,
        last_name: str | None = None,
        password: str | None = None,
        is_superuser: bool = False,
    ) -> dict[str, Any]:
        """Create a new user.

        Args:
            email: User email (required)
            first_name: First name
            last_name: Last name
            password: Password (if not provided, invite email is sent)
            is_superuser: Grant admin privileges

        Returns:
            Created user dictionary
        """
        data: dict[str, Any] = {"email": email}
        if first_name is not None:
            data["first_name"] = first_name
        if last_name is not None:
            data["last_name"] = last_name
        if password is not None:
            data["password"] = password
        if is_superuser:
            data["is_superuser"] = True

        return self._client.post(API_ENDPOINT, json=data)

    def update(
        self,
        user_id: int,
        email: str | None = None,
        first_name: str | None = None,
        last_name: str | None = None,
        is_superuser: bool | None = None,
    ) -> dict[str, Any]:
        """Update a user.

        Args:
            user_id: User ID
            email: New email
            first_name: New first name
            last_name: New last name
            is_superuser: Update admin status

        Returns:
            Updated user dictionary
        """
        data: dict[str, Any] = {}
        if email is not None:
            data["email"] = email
        if first_name is not None:
            data["first_name"] = first_name
        if last_name is not None:
            data["last_name"] = last_name
        if is_superuser is not None:
            data["is_superuser"] = is_superuser

        return self._client.put(f"{API_ENDPOINT}/{user_id}", json=data)

    def delete(self, user_id: int) -> dict[str, Any] | None:
        """Deactivate a user.

        Args:
            user_id: User ID

        Returns:
            None on success
        """
        return self._client.delete(f"{API_ENDPOINT}/{user_id}")

    def reactivate(self, user_id: int) -> dict[str, Any]:
        """Reactivate a deactivated user.

        Args:
            user_id: User ID

        Returns:
            Reactivated user dictionary
        """
        return self._client.put(f"{API_ENDPOINT}/{user_id}/reactivate")


class AsyncUserAPI:
    """Asynchronous User API."""

    def __init__(self, client: AsyncMetabaseClient) -> None:
        self._client = client

    async def list(
        self,
        limit: int | None = None,
        offset: int | None = None,
        status: str = "active",
    ) -> list[dict[str, Any]]:
        """List all users."""
        params: dict[str, Any] = {"status": status}
        if limit is not None:
            params["limit"] = limit
        if offset is not None:
            params["offset"] = offset

        return await self._client.get(API_ENDPOINT, params=params)

    async def get(self, user_id: int) -> dict[str, Any]:
        """Get a user by ID."""
        return await self._client.get(f"{API_ENDPOINT}/{user_id}")

    async def get_current(self) -> dict[str, Any]:
        """Get current user."""
        return await self._client.get(f"{API_ENDPOINT}/current")

    async def me(self) -> dict[str, Any]:
        """Get current user (alias for get_current)."""
        return await self.get_current()

    async def create(
        self,
        email: str,
        first_name: str | None = None,
        last_name: str | None = None,
        password: str | None = None,
        is_superuser: bool = False,
    ) -> dict[str, Any]:
        """Create a new user."""
        data: dict[str, Any] = {"email": email}
        if first_name is not None:
            data["first_name"] = first_name
        if last_name is not None:
            data["last_name"] = last_name
        if password is not None:
            data["password"] = password
        if is_superuser:
            data["is_superuser"] = True

        return await self._client.post(API_ENDPOINT, json=data)

    async def update(
        self,
        user_id: int,
        email: str | None = None,
        first_name: str | None = None,
        last_name: str | None = None,
        is_superuser: bool | None = None,
    ) -> dict[str, Any]:
        """Update a user."""
        data: dict[str, Any] = {}
        if email is not None:
            data["email"] = email
        if first_name is not None:
            data["first_name"] = first_name
        if last_name is not None:
            data["last_name"] = last_name
        if is_superuser is not None:
            data["is_superuser"] = is_superuser

        return await self._client.put(f"{API_ENDPOINT}/{user_id}", json=data)

    async def delete(self, user_id: int) -> dict[str, Any] | None:
        """Deactivate a user."""
        return await self._client.delete(f"{API_ENDPOINT}/{user_id}")

    async def reactivate(self, user_id: int) -> dict[str, Any]:
        """Reactivate a deactivated user."""
        return await self._client.put(f"{API_ENDPOINT}/{user_id}/reactivate")
