"""Tests for metabase_py.auth module."""

import pytest

from metabase_py.auth import APIKeyAuth, AuthManager, SessionAuth
from metabase_py.config import ClientConfig


class TestAPIKeyAuth:
    """Tests for APIKeyAuth class."""

    def test_get_headers(self) -> None:
        """Test getting headers with API key."""
        auth = APIKeyAuth("test-api-key")
        headers = auth.get_headers()
        assert headers == {"X-API-KEY": "test-api-key"}

    def test_headers_includes_key(self) -> None:
        """Test that headers contain API key."""
        auth = APIKeyAuth("my-secret-key")
        headers = auth.get_headers()
        assert "X-API-KEY" in headers
        assert headers["X-API-KEY"] == "my-secret-key"


class TestSessionAuth:
    """Tests for SessionAuth class."""

    def test_not_logged_in_initially(self) -> None:
        """Test that session auth is not logged in initially."""
        auth = SessionAuth()
        assert auth.is_logged_in is False

    def test_get_headers_raises_when_not_logged_in(self) -> None:
        """Test that getting headers raises when not logged in."""
        auth = SessionAuth()
        with pytest.raises(RuntimeError, match="Not logged in"):
            auth.get_headers()

    def test_set_session(self) -> None:
        """Test setting session ID."""
        auth = SessionAuth()
        auth.set_session("session-123")
        assert auth.is_logged_in is True
        assert auth.session_id == "session-123"

    def test_get_headers_after_login(self) -> None:
        """Test getting headers after login."""
        auth = SessionAuth()
        auth.set_session("session-456")
        headers = auth.get_headers()
        assert headers == {"X-Metabase-Session": "session-456"}

    def test_clear_session(self) -> None:
        """Test clearing session."""
        auth = SessionAuth()
        auth.set_session("session-123")
        auth.clear_session()
        assert auth.is_logged_in is False
        assert auth.session_id is None

    def test_clear_session_raises_on_get_headers(self) -> None:
        """Test that getting headers raises after clearing session."""
        auth = SessionAuth()
        auth.set_session("session-123")
        auth.clear_session()
        with pytest.raises(RuntimeError, match="Not logged in"):
            auth.get_headers()


class TestAuthManager:
    """Tests for AuthManager class."""

    def test_api_key_auth(self) -> None:
        """Test auth manager with API key."""
        config = ClientConfig(host="http://localhost:3000", api_key="test-key")
        manager = AuthManager(config)
        headers = manager.get_auth_headers()
        assert "X-API-KEY" in headers
        assert headers["X-API-KEY"] == "test-key"

    def test_session_auth(self) -> None:
        """Test auth manager with session auth."""
        config = ClientConfig(
            host="http://localhost:3000",
            username="user",
            password="pass",
        )
        manager = AuthManager(config)
        assert manager.is_logged_in is False

    def test_is_logged_in_with_api_key(self) -> None:
        """Test is_logged_in property with API key."""
        config = ClientConfig(host="http://localhost:3000", api_key="key")
        manager = AuthManager(config)
        assert manager.is_logged_in is False

    def test_set_session_requires_session_auth(self) -> None:
        """Test that set_session raises with API key auth."""
        config = ClientConfig(host="http://localhost:3000", api_key="key")
        manager = AuthManager(config)
        with pytest.raises(RuntimeError, match="Cannot set session"):
            manager.set_session("session-123")

    def test_set_session_with_session_auth(self) -> None:
        """Test setting session with session auth."""
        config = ClientConfig(
            host="http://localhost:3000",
            username="user",
            password="pass",
        )
        manager = AuthManager(config)
        manager.set_session("session-789")
        assert manager.is_logged_in is True
        headers = manager.get_auth_headers()
        assert headers["X-Metabase-Session"] == "session-789"

    def test_clear_session_with_api_key_noop(self) -> None:
        """Test that clear_session does nothing with API key auth."""
        config = ClientConfig(host="http://localhost:3000", api_key="key")
        manager = AuthManager(config)
        result = manager.clear_session()
        assert result is None
