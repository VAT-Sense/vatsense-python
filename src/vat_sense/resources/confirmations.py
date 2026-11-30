# Confirmations: the signed record behind a confirmation number (December 2026).

from __future__ import annotations

import httpx

from .._types import Body, Query, Headers, NotGiven, not_given
from .._utils import path_template
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._base_client import make_request_options
from ..types.confirmation import ConfirmationResponse

__all__ = ["ConfirmationsResource", "AsyncConfirmationsResource"]

_RETRIEVE_DOC = """The full record behind one of your confirmation numbers, with its signature and
`intact`, which says whether the record still matches it. A lookup is never
counted. A live key finds live records and a test key test ones; any other
number is a 404."""


class ConfirmationsResource(SyncAPIResource):
    """Confirmation numbers: the signed record behind each answered check"""

    @cached_property
    def with_raw_response(self) -> ConfirmationsResourceWithRawResponse:
        return ConfirmationsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ConfirmationsResourceWithStreamingResponse:
        return ConfirmationsResourceWithStreamingResponse(self)

    def retrieve(
        self,
        confirmation_number: str,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ConfirmationResponse:
        if not confirmation_number:
            raise ValueError(
                f"Expected a non-empty value for `confirmation_number` but received {confirmation_number!r}"
            )
        return self._get(
            path_template("/confirmations/{confirmation_number}", confirmation_number=confirmation_number),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ConfirmationResponse,
        )

    retrieve.__doc__ = _RETRIEVE_DOC


class AsyncConfirmationsResource(AsyncAPIResource):
    """Confirmation numbers: the signed record behind each answered check"""

    @cached_property
    def with_raw_response(self) -> AsyncConfirmationsResourceWithRawResponse:
        return AsyncConfirmationsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncConfirmationsResourceWithStreamingResponse:
        return AsyncConfirmationsResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        confirmation_number: str,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ConfirmationResponse:
        if not confirmation_number:
            raise ValueError(
                f"Expected a non-empty value for `confirmation_number` but received {confirmation_number!r}"
            )
        return await self._get(
            path_template("/confirmations/{confirmation_number}", confirmation_number=confirmation_number),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ConfirmationResponse,
        )

    retrieve.__doc__ = _RETRIEVE_DOC


class ConfirmationsResourceWithRawResponse:
    def __init__(self, confirmations: ConfirmationsResource) -> None:
        self._confirmations = confirmations

        self.retrieve = to_raw_response_wrapper(
            confirmations.retrieve,
        )


class AsyncConfirmationsResourceWithRawResponse:
    def __init__(self, confirmations: AsyncConfirmationsResource) -> None:
        self._confirmations = confirmations

        self.retrieve = async_to_raw_response_wrapper(
            confirmations.retrieve,
        )


class ConfirmationsResourceWithStreamingResponse:
    def __init__(self, confirmations: ConfirmationsResource) -> None:
        self._confirmations = confirmations

        self.retrieve = to_streamed_response_wrapper(
            confirmations.retrieve,
        )


class AsyncConfirmationsResourceWithStreamingResponse:
    def __init__(self, confirmations: AsyncConfirmationsResource) -> None:
        self._confirmations = confirmations

        self.retrieve = async_to_streamed_response_wrapper(
            confirmations.retrieve,
        )
