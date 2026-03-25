"""Tests for metabase_py.exceptions module."""

from metabase_py.exceptions import (
    AuthenticationError,
    MetabaseError,
    NotFoundError,
    PermissionError,
    RateLimitError,
    ServerError,
    ValidationError,
)


class TestMetabaseError:
    """Tests for MetabaseError base class."""

    def test_message_only(self) -> None:
        """Test error with message only."""
        error = MetabaseError("Something went wrong")
        assert str(error) == "Something went wrong"
        assert error.message == "Something went wrong"
        assert error.status_code is None
        assert error.error_code is None

    def test_with_status_code(self) -> None:
        """Test error with status code."""
        error = MetabaseError("Not found", status_code=404)
        assert str(error) == "[HTTP 404] Not found"
        assert error.status_code == 404

    def test_with_error_code(self) -> None:
        """Test error with error code."""
        error = MetabaseError("Invalid input", error_code="validation-error")
        assert str(error) == "[validation-error] Invalid input"

    def test_with_all_fields(self) -> None:
        """Test error with all fields."""
        error = MetabaseError(
            "Unauthorized",
            status_code=401,
            error_code="unauthenticated",
        )
        assert str(error) == "[unauthenticated] Unauthorized"
        assert error.status_code == 401
        assert error.error_code == "unauthenticated"


class TestAuthenticationError:
    """Tests for AuthenticationError."""

    def test_default(self) -> None:
        """Test default authentication error."""
        error = AuthenticationError()
        assert "Authentication failed" in str(error)
        assert error.status_code == 401
        assert error.error_code == "unauthenticated"

    def test_custom_message(self) -> None:
        """Test custom message."""
        error = AuthenticationError("Invalid API key")
        assert "Invalid API key" in str(error)

    def test_inheritance(self) -> None:
        """Test that it inherits from MetabaseError."""
        error = AuthenticationError()
        assert isinstance(error, MetabaseError)


class TestNotFoundError:
    """Tests for NotFoundError."""

    def test_default(self) -> None:
        """Test default not found error."""
        error = NotFoundError()
        assert "Resource not found" in str(error)
        assert error.status_code == 404
        assert error.error_code == "not_found"

    def test_custom_message(self) -> None:
        """Test custom message."""
        error = NotFoundError("Dashboard 123 not found")
        assert "Dashboard 123 not found" in str(error)

    def test_inheritance(self) -> None:
        """Test that it inherits from MetabaseError."""
        error = NotFoundError()
        assert isinstance(error, MetabaseError)


class TestPermissionError:
    """Tests for PermissionError."""

    def test_default(self) -> None:
        """Test default permission error."""
        error = PermissionError()
        assert "Permission denied" in str(error)
        assert error.status_code == 403
        assert error.error_code == "permission-denied"

    def test_custom_message(self) -> None:
        """Test custom message."""
        error = PermissionError("Admin access required")
        assert "Admin access required" in str(error)

    def test_inheritance(self) -> None:
        """Test that it inherits from MetabaseError."""
        error = PermissionError()
        assert isinstance(error, MetabaseError)


class TestValidationError:
    """Tests for ValidationError."""

    def test_default(self) -> None:
        """Test default validation error."""
        error = ValidationError()
        assert "Validation failed" in str(error)
        assert error.status_code == 400
        assert error.error_code == "validation-error"

    def test_custom_message(self) -> None:
        """Test custom message."""
        error = ValidationError("Name is required")
        assert "Name is required" in str(error)

    def test_inheritance(self) -> None:
        """Test that it inherits from MetabaseError."""
        error = ValidationError()
        assert isinstance(error, MetabaseError)


class TestRateLimitError:
    """Tests for RateLimitError."""

    def test_default(self) -> None:
        """Test default rate limit error."""
        error = RateLimitError()
        assert "Rate limit exceeded" in str(error)
        assert error.status_code == 429
        assert error.error_code == "rate-limit-exceeded"

    def test_inheritance(self) -> None:
        """Test that it inherits from MetabaseError."""
        error = RateLimitError()
        assert isinstance(error, MetabaseError)


class TestServerError:
    """Tests for ServerError."""

    def test_default(self) -> None:
        """Test default server error."""
        error = ServerError()
        assert "Internal server error" in str(error)
        assert error.status_code == 500
        assert error.error_code == "server-error"

    def test_inheritance(self) -> None:
        """Test that it inherits from MetabaseError."""
        error = ServerError()
        assert isinstance(error, MetabaseError)
