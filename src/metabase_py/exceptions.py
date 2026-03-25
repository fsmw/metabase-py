"""Exception classes for metabase-py."""


class MetabaseError(Exception):
    """Base exception for Metabase API errors.

    Attributes:
        message: Human-readable error message
        status_code: HTTP status code if available
        error_code: Metabase error code if available
    """

    def __init__(
        self,
        message: str,
        status_code: int | None = None,
        error_code: str | None = None,
    ) -> None:
        super().__init__(message)
        self.message = message
        self.status_code = status_code
        self.error_code = error_code

    def __str__(self) -> str:
        if self.error_code:
            return f"[{self.error_code}] {self.message}"
        if self.status_code:
            return f"[HTTP {self.status_code}] {self.message}"
        return self.message


class AuthenticationError(MetabaseError):
    """Raised when authentication fails.

    May occur when:
    - Invalid API key
    - Invalid username/password
    - Session has expired
    - Insufficient permissions
    """

    def __init__(
        self,
        message: str = "Authentication failed",
        status_code: int | None = 401,
        error_code: str | None = "unauthenticated",
    ) -> None:
        super().__init__(message, status_code, error_code)


class NotFoundError(MetabaseError):
    """Raised when a requested resource is not found.

    May occur when:
    - Dashboard, card, or collection does not exist
    - Invalid ID provided
    """

    def __init__(
        self,
        message: str = "Resource not found",
        status_code: int | None = 404,
        error_code: str | None = "not_found",
    ) -> None:
        super().__init__(message, status_code, error_code)


class PermissionError(MetabaseError):
    """Raised when user lacks permission for an operation.

    May occur when:
    - User doesn't have access to a database
    - User lacks write permissions for a collection
    - Admin-only operation attempted
    """

    def __init__(
        self,
        message: str = "Permission denied",
        status_code: int | None = 403,
        error_code: str | None = "permission-denied",
    ) -> None:
        super().__init__(message, status_code, error_code)


class ValidationError(MetabaseError):
    """Raised when request data fails validation.

    May occur when:
    - Missing required fields
    - Invalid field values
    - Constraint violations
    """

    def __init__(
        self,
        message: str = "Validation failed",
        status_code: int | None = 400,
        error_code: str | None = "validation-error",
    ) -> None:
        super().__init__(message, status_code, error_code)


class RateLimitError(MetabaseError):
    """Raised when API rate limit is exceeded.

    May occur when:
    - Too many requests in a short period
    - Concurrent query limit exceeded
    """

    def __init__(
        self,
        message: str = "Rate limit exceeded",
        status_code: int | None = 429,
        error_code: str | None = "rate-limit-exceeded",
    ) -> None:
        super().__init__(message, status_code, error_code)


class ServerError(MetabaseError):
    """Raised when Metabase server encounters an error.

    May occur when:
    - Internal server error
    - Database connection issues
    - Query timeout
    """

    def __init__(
        self,
        message: str = "Internal server error",
        status_code: int | None = 500,
        error_code: str | None = "server-error",
    ) -> None:
        super().__init__(message, status_code, error_code)
