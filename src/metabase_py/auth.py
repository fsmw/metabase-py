"""Authentication handlers for Metabase API."""

from typing import TYPE_CHECKING

import httpx

if TYPE_CHECKING:
    from metabase_py.config import ClientConfig


class AuthHandler:
    """Base authentication handler."""

    def get_headers(self) -> dict[str, str]:
        """Return headers needed for authentication."""
        raise NotImplementedError


class APIKeyAuth(AuthHandler):
    """API key authentication handler.

    Use this for server-to-server communication.
    The API key is passed in the X-API-KEY header.
    """

    def __init__(self, api_key: str) -> None:
        self.api_key = api_key

    def get_headers(self) -> dict[str, str]:
        return {"X-API-KEY": self.api_key}


class SessionAuth(AuthHandler):
    """Session-based authentication handler.

    Use this for user-facing applications where users log in with credentials.
    The session ID is stored in a cookie and X-Metabase-Session header.
    """

    SESSION_HEADER = "X-Metabase-Session"

    def __init__(self) -> None:
        self.session_id: str | None = None

    def get_headers(self) -> dict[str, str]:
        if not self.session_id:
            raise RuntimeError("Not logged in. Call login() first.")
        return {self.SESSION_HEADER: self.session_id}

    @property
    def is_logged_in(self) -> bool:
        """Check if user is logged in."""
        return self.session_id is not None

    def set_session(self, session_id: str) -> None:
        """Set the session ID after successful login."""
        self.session_id = session_id

    def clear_session(self) -> None:
        """Clear the session (logout)."""
        self.session_id = None


class AuthManager:
    """Manages authentication for the Metabase client.

    Supports both API key and session-based authentication.
    """

    def __init__(self, config: "ClientConfig") -> None:
        self.config = config
        self._session_auth = SessionAuth()

        if config.uses_api_key:
            self._auth: AuthHandler = APIKeyAuth(config.api_key)  # type: ignore[assignment]
        else:
            self._auth = self._session_auth

    def get_auth_headers(self) -> dict[str, str]:
        """Get headers for the current authentication method."""
        return self._auth.get_headers()

    @property
    def is_logged_in(self) -> bool:
        """Check if using session auth and logged in."""
        return isinstance(self._auth, SessionAuth) and self._auth.is_logged_in

    def set_session(self, session_id: str) -> None:
        """Set session ID for session-based auth."""
        if not isinstance(self._auth, SessionAuth):
            raise RuntimeError("Cannot set session when using API key auth")
        self._auth.set_session(session_id)

    def clear_session(self) -> None:
        """Clear session (logout)."""
        if isinstance(self._auth, SessionAuth):
            self._auth.clear_session()

    async def login(self, client: httpx.AsyncClient) -> str:
        """Log in with username and password.

        Returns:
            The session ID on successful login.

        Raises:
            AuthenticationError: If login fails.
        """
        if self.config.uses_api_key:
            raise RuntimeError("Cannot login when using API key auth")

        from metabase_py.exceptions import AuthenticationError

        response = await client.post(
            f"{self.config.host}/api/session",
            json={
                "username": self.config.username,
                "password": self.config.password,
            },
        )

        if response.status_code == 401:
            raise AuthenticationError(
                "Invalid username or password",
                status_code=401,
            )

        response.raise_for_status()

        data = response.json()
        session_id = data.get("id")

        if not session_id:
            raise AuthenticationError(
                "No session ID returned",
                status_code=500,
            )

        self.set_session(session_id)
        return session_id

    async def logout(self, client: httpx.AsyncClient) -> None:
        """Log out and clear the session."""
        if not self.is_logged_in:
            return

        try:
            await client.delete(
                f"{self.config.host}/api/session",
                headers=self.get_auth_headers(),
            )
        finally:
            self.clear_session()
