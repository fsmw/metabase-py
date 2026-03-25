"""Pagination utilities for metabase-py."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from metabase_py.client import AsyncMetabaseClient, MetabaseClient


def unwrap_paginated_response(response: dict[str, Any] | list[Any]) -> list[Any]:
    """Unwrap paginated API responses to return the data list.

    Many Metabase endpoints return paginated responses like:
    {
        "data": [...items...],
        "total": 100,
        "limit": 50,
        "offset": 0
    }

    This function extracts the 'data' list if present, otherwise returns
    the response as-is (for non-paginated endpoints).

    Args:
        response: API response (dict or list)

    Returns:
        List of items from the response
    """
    if isinstance(response, dict) and "data" in response:
        return response["data"]
    if isinstance(response, list):
        return response
    return []


def get_pagination_info(response: dict[str, Any]) -> dict[str, Any] | None:
    """Extract pagination metadata from response.

    Args:
        response: API response dict

    Returns:
        Dict with total, limit, offset or None if not paginated
    """
    if isinstance(response, dict) and "data" in response:
        return {
            "total": response.get("total"),
            "limit": response.get("limit"),
            "offset": response.get("offset"),
        }
    return None


class PaginatedList:
    """Wrapper for paginated list responses with iteration support.

    Allows iterating through all items or accessing pagination metadata.

    Attributes:
        data: List of items in current page
        total: Total number of items (if available)
        limit: Current page size
        offset: Current offset
        response: Full API response for metadata access
    """

    def __init__(
        self,
        client: MetabaseClient,
        first_response: dict[str, Any],
        endpoint: str,
        params: dict[str, Any],
    ) -> None:
        self._client = client
        self._endpoint = endpoint
        self._params = params
        self._data = unwrap_paginated_response(first_response)
        self._response = first_response
        self._total = first_response.get("total")
        self._limit = first_response.get("limit")
        self._offset = first_response.get("offset") or 0
        self._page = 0

    @property
    def data(self) -> list[Any]:
        """Items in current page."""
        return self._data

    @property
    def total(self) -> int | None:
        """Total number of items across all pages."""
        return self._total

    @property
    def limit(self) -> int | None:
        """Current page size."""
        return self._limit

    @property
    def offset(self) -> int | None:
        """Current offset."""
        return self._offset

    @property
    def response(self) -> dict[str, Any]:
        """Full API response."""
        return self._response

    def __iter__(self) -> PaginatedList:
        self._page = 0
        self._offset = 0
        return self

    def __next__(self) -> list[Any]:
        if self._page == 0:
            self._page += 1
            return self._data

        if self._total is not None and self._offset >= self._total:
            raise StopIteration

        if self._limit is None or self._limit == 0:
            raise StopIteration

        self._params["offset"] = self._offset + self._limit
        response = self._client.get(self._endpoint, params=self._params)
        self._data = unwrap_paginated_response(response)
        self._offset = response.get("offset", self._offset + self._limit)
        self._response = response

        if not self._data:
            raise StopIteration

        return self._data

    def __len__(self) -> int:
        """Return total items if known, else current page size."""
        if self._total is not None:
            return self._total
        return len(self._data)


class AsyncPaginatedList:
    """Async version of PaginatedList."""

    def __init__(
        self,
        client: AsyncMetabaseClient,
        first_response: dict[str, Any],
        endpoint: str,
        params: dict[str, Any],
    ) -> None:
        self._client = client
        self._endpoint = endpoint
        self._params = params
        self._data = unwrap_paginated_response(first_response)
        self._response = first_response
        self._total = first_response.get("total")
        self._limit = first_response.get("limit")
        self._offset = first_response.get("offset") or 0

    @property
    def data(self) -> list[Any]:
        return self._data

    @property
    def total(self) -> int | None:
        return self._total

    @property
    def limit(self) -> int | None:
        return self._limit

    @property
    def offset(self) -> int | None:
        return self._offset

    @property
    def response(self) -> dict[str, Any]:
        return self._response

    def __aiter__(self) -> AsyncPaginatedList:
        return self

    async def __anext__(self) -> list[Any]:
        raise StopIteration
