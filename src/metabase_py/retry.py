"""Retry logic with exponential backoff for metabase-py."""

from __future__ import annotations

import time
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    import httpx


class RetryConfig:
    """Configuration for retry behavior.

    Attributes:
        max_retries: Maximum number of retry attempts (default: 3)
        base_delay: Initial delay in seconds (default: 1.0)
        max_delay: Maximum delay in seconds (default: 60.0)
        exponential_base: Base for exponential calculation (default: 2.0)
        retry_on_timeout: Whether to retry on timeout errors (default: True)
        retry_on_status: HTTP status codes to retry on (default: 429, 503)
    """

    def __init__(
        self,
        max_retries: int = 3,
        base_delay: float = 1.0,
        max_delay: float = 60.0,
        exponential_base: float = 2.0,
        retry_on_timeout: bool = True,
        retry_on_status: tuple[int, ...] = (429, 503),
    ) -> None:
        self.max_retries = max_retries
        self.base_delay = base_delay
        self.max_delay = max_delay
        self.exponential_base = exponential_base
        self.retry_on_timeout = retry_on_timeout
        self.retry_on_status = retry_on_status

    def get_delay(self, attempt: int) -> float:
        """Calculate delay for given attempt with exponential backoff.

        Args:
            attempt: Attempt number (0-indexed)

        Returns:
            Delay in seconds
        """
        delay = self.base_delay * (self.exponential_base**attempt)
        return min(delay, self.max_delay)

    def should_retry(
        self,
        attempt: int,
        status: int | None = None,
        is_timeout: bool = False,
    ) -> bool:
        """Determine if request should be retried.

        Args:
            attempt: Current attempt number (0-indexed)
            status: HTTP status code if available
            is_timeout: Whether request timed out

        Returns:
            True if should retry, False otherwise
        """
        if attempt >= self.max_retries:
            return False

        if status is not None:
            return status in self.retry_on_status

        return bool(is_timeout and self.retry_on_timeout)


def retry_with_backoff(
    func: Any,
    retry_config: RetryConfig | None = None,
    on_retry: Any = None,
) -> Any:
    """Execute a function with exponential backoff retry.

    Args:
        func: Callable to execute
        retry_config: Retry configuration (uses defaults if None)
        on_retry: Optional callback called on each retry with (attempt, delay, error)

    Returns:
        Result of func on success

    Raises:
        Last exception if all retries exhausted

    Example:
        >>> result = retry_with_backoff(
        ...     lambda: client.get("/api/dashboard"),
        ...     RetryConfig(max_retries=3),
        ...     on_retry=lambda a, d, e: print(f"Retry {a} after {d}s: {e}")
        ... )
    """
    if retry_config is None:
        retry_config = RetryConfig()

    last_error: Exception | None = None

    for attempt in range(retry_config.max_retries + 1):
        try:
            return func()
        except Exception as e:
            last_error = e

            status = getattr(e, "response", None) and getattr(e.response, "status_code", None)
            is_timeout = isinstance(e, TimeoutError) or "timeout" in str(e).lower()

            if not retry_config.should_retry(attempt, status=status, is_timeout=is_timeout):
                raise

            delay = retry_config.get_delay(attempt)

            if on_retry:
                on_retry(attempt, delay, e)

            time.sleep(delay)

    if last_error is not None:
        raise last_error
    raise RuntimeError("Retry logic error: no error but didn't return")


class RetryingHTTPClient:
    """HTTP client wrapper that automatically retries failed requests.

    Wraps httpx.Client or httpx.AsyncClient with automatic retry logic.

    Attributes:
        client: Underlying HTTP client
        retry_config: Retry configuration
    """

    def __init__(
        self,
        client: httpx.Client | httpx.AsyncClient,
        retry_config: RetryConfig | None = None,
    ) -> None:
        self._client = client
        self._retry_config = retry_config or RetryConfig()

    def request(self, *args: Any, **kwargs: Any) -> httpx.Response:
        """Make request with retry logic."""
        last_error: Exception | None = None

        for attempt in range(self._retry_config.max_retries + 1):
            try:
                return self._client.request(*args, **kwargs)
            except Exception as e:
                last_error = e

                status = getattr(e, "response", None) and getattr(e.response, "status_code", None)
                is_timeout = isinstance(e, httpx.TimeoutException)

                if not self._retry_config.should_retry(
                    attempt, status=status, is_timeout=is_timeout
                ):
                    raise

                delay = self._retry_config.get_delay(attempt)
                time.sleep(delay)

        if last_error is not None:
            raise last_error
        raise RuntimeError("Retry logic error")

    def get(self, *args: Any, **kwargs: Any) -> httpx.Response:
        return self.request("GET", *args, **kwargs)

    def post(self, *args: Any, **kwargs: Any) -> httpx.Response:
        return self.request("POST", *args, **kwargs)

    def put(self, *args: Any, **kwargs: Any) -> httpx.Response:
        return self.request("PUT", *args, **kwargs)

    def delete(self, *args: Any, **kwargs: Any) -> httpx.Response:
        return self.request("DELETE", *args, **kwargs)

    def close(self) -> None:
        self._client.close()


class AsyncRetryingHTTPClient:
    """Async HTTP client wrapper with automatic retry logic."""

    def __init__(
        self,
        client: httpx.AsyncClient,
        retry_config: RetryConfig | None = None,
    ) -> None:
        self._client = client
        self._retry_config = retry_config or RetryConfig()

    async def request(self, *args: Any, **kwargs: Any) -> httpx.Response:
        """Make async request with retry logic."""
        import asyncio

        last_error: Exception | None = None

        for attempt in range(self._retry_config.max_retries + 1):
            try:
                return await self._client.request(*args, **kwargs)
            except Exception as e:
                last_error = e

                status = getattr(e, "response", None) and getattr(e.response, "status_code", None)
                is_timeout = isinstance(e, httpx.TimeoutException)

                if not self._retry_config.should_retry(
                    attempt, status=status, is_timeout=is_timeout
                ):
                    raise

                delay = self._retry_config.get_delay(attempt)
                await asyncio.sleep(delay)

        if last_error is not None:
            raise last_error
        raise RuntimeError("Retry logic error")

    async def get(self, *args: Any, **kwargs: Any) -> httpx.Response:
        return await self.request("GET", *args, **kwargs)

    async def post(self, *args: Any, **kwargs: Any) -> httpx.Response:
        return await self.request("POST", *args, **kwargs)

    async def put(self, *args: Any, **kwargs: Any) -> httpx.Response:
        return await self.request("PUT", *args, **kwargs)

    async def delete(self, *args: Any, **kwargs: Any) -> httpx.Response:
        return await self.request("DELETE", *args, **kwargs)

    async def aclose(self) -> None:
        await self._client.aclose()
