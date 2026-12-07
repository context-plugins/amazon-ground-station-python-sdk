from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.list_ephemerides_error import ListEphemeridesErrorBody, list_ephemerides_error_mapper
from ..models.ephemerides_request import EphemeridesRequest, EphemeridesRequestDict
from ..models.list_ephemerides_response import ListEphemeridesResponse
from ..server.server import Server


class Ephemerides:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EphemeridesWithRawResponse(client, server, auth)

    def list_ephemerides(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: EphemeridesRequest | EphemeridesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListEphemeridesResponse:
        """List your existing ephemerides.

        Args:
            max_results: Maximum number of ephemerides to return.
            next_token: Pagination token.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(
            self._with_raw_response.list_ephemerides(
                max_results=max_results, next_token=next_token, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> EphemeridesWithRawResponse:
        return self._with_raw_response


class AsyncEphemerides:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEphemeridesWithRawResponse(client, server, auth)

    async def list_ephemerides(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: EphemeridesRequest | EphemeridesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListEphemeridesResponse:
        """List your existing ephemerides.

        Args:
            max_results: Maximum number of ephemerides to return.
            next_token: Pagination token.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_ephemerides(
                max_results=max_results, next_token=next_token, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncEphemeridesWithRawResponse:
        return self._with_raw_response


class EphemeridesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_ephemerides(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: EphemeridesRequest | EphemeridesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEphemeridesResponse, ListEphemeridesErrorBody]:
        """List your existing ephemerides.

        Args:
            max_results: Maximum number of ephemerides to return.
            next_token: Pagination token.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ephemerides"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EphemeridesRequest | EphemeridesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListEphemeridesResponse],
            error_mapper=list_ephemerides_error_mapper,
            request_options=request_options,
        )


class AsyncEphemeridesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_ephemerides(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: EphemeridesRequest | EphemeridesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEphemeridesResponse, ListEphemeridesErrorBody]:
        """List your existing ephemerides.

        Args:
            max_results: Maximum number of ephemerides to return.
            next_token: Pagination token.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ephemerides"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EphemeridesRequest | EphemeridesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListEphemeridesResponse],
            error_mapper=list_ephemerides_error_mapper,
            request_options=request_options,
        )
