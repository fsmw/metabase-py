"""Tests for metabase_py.config module."""

import pytest

from metabase_py.config import APIEndpoints, ClientConfig


class TestClientConfig:
    """Tests for ClientConfig class."""

    def test_create_with_api_key(self) -> None:
        """Test creating config with API key."""
        config = ClientConfig(host="http://localhost:3000", api_key="test-key")
        assert config.host == "http://localhost:3000"
        assert config.api_key == "test-key"
        assert config.username is None
        assert config.password is None
        assert config.uses_api_key is True

    def test_create_with_session(self) -> None:
        """Test creating config with username/password."""
        config = ClientConfig(
            host="http://localhost:3000",
            username="admin@metabase.com",
            password="password",
        )
        assert config.host == "http://localhost:3000"
        assert config.api_key is None
        assert config.username == "admin@metabase.com"
        assert config.password == "password"
        assert config.uses_api_key is False

    def test_host_stripped(self) -> None:
        """Test that trailing slash is stripped from host (done by client)."""
        config = ClientConfig(host="http://localhost:3000/", api_key="key")
        assert config.host == "http://localhost:3000/"

    def test_missing_host_raises(self) -> None:
        """Test that empty host raises ValueError."""
        with pytest.raises(ValueError, match="host is required"):
            ClientConfig(host="", api_key="key")

    def test_api_key_and_password_raises(self) -> None:
        """Test that using both API key and password raises error."""
        with pytest.raises(ValueError, match="Cannot use both api_key and username/password"):
            ClientConfig(
                host="http://localhost:3000",
                api_key="key",
                username="user",
                password="pass",
            )

    def test_password_without_username_raises(self) -> None:
        """Test that password without username raises error."""
        with pytest.raises(ValueError, match="username is required when password"):
            ClientConfig(host="http://localhost:3000", password="pass")

    def test_username_without_password_raises(self) -> None:
        """Test that username without password raises error."""
        with pytest.raises(ValueError, match="password is required when username"):
            ClientConfig(host="http://localhost:3000", username="user")

    def test_no_auth_raises(self) -> None:
        """Test that neither API key nor username raises error."""
        with pytest.raises(ValueError, match="Either api_key or username/password"):
            ClientConfig(host="http://localhost:3000")

    def test_default_timeout(self) -> None:
        """Test default timeout value."""
        config = ClientConfig(host="http://localhost:3000", api_key="key")
        assert config.timeout == 30.0
        assert config.max_retries == 3

    def test_custom_timeout(self) -> None:
        """Test custom timeout value."""
        config = ClientConfig(
            host="http://localhost:3000",
            api_key="key",
            timeout=60.0,
            max_retries=5,
        )
        assert config.timeout == 60.0
        assert config.max_retries == 5


class TestAPIEndpoints:
    """Tests for APIEndpoints class."""

    def test_base_endpoint(self) -> None:
        """Test base API endpoint."""
        assert APIEndpoints.BASE == "/api"

    def test_session_endpoint(self) -> None:
        """Test session endpoint."""
        assert APIEndpoints.SESSION == "/api/session"

    def test_dashboard_endpoint(self) -> None:
        """Test dashboard endpoint."""
        assert APIEndpoints.DASHBOARD == "/api/dashboard"

    def test_card_endpoint(self) -> None:
        """Test card endpoint."""
        assert APIEndpoints.CARD == "/api/card"

    def test_collection_endpoint(self) -> None:
        """Test collection endpoint."""
        assert APIEndpoints.COLLECTION == "/api/collection"

    def test_database_endpoint(self) -> None:
        """Test database endpoint."""
        assert APIEndpoints.DATABASE == "/api/database"

    def test_table_endpoint(self) -> None:
        """Test table endpoint."""
        assert APIEndpoints.TABLE == "/api/table"

    def test_field_endpoint(self) -> None:
        """Test field endpoint."""
        assert APIEndpoints.FIELD == "/api/field"

    def test_user_endpoint(self) -> None:
        """Test user endpoint."""
        assert APIEndpoints.USER == "/api/user"

    def test_dataset_endpoint(self) -> None:
        """Test dataset (query) endpoint."""
        assert APIEndpoints.DATASET == "/api/dataset"
