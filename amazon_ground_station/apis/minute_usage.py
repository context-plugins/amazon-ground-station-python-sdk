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
from ..errors.get_minute_usage_error import GetMinuteUsageErrorBody, get_minute_usage_error_mapper
from ..models.get_minute_usage_response import GetMinuteUsageResponse
from ..models.minute_usage_request import MinuteUsageRequest, MinuteUsageRequestDict
from ..server.server import Server


class MinuteUsage:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MinuteUsageWithRawResponse(client, server, auth)

    def get_minute_usage(
        self,
        *,
        body: MinuteUsageRequest | MinuteUsageRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetMinuteUsageResponse:
        """Returns the number of reserved minutes used by account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(self._with_raw_response.get_minute_usage(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> MinuteUsageWithRawResponse:
        return self._with_raw_response


class AsyncMinuteUsage:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMinuteUsageWithRawResponse(client, server, auth)

    async def get_minute_usage(
        self,
        *,
        body: MinuteUsageRequest | MinuteUsageRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetMinuteUsageResponse:
        """Returns the number of reserved minutes used by account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(await self._with_raw_response.get_minute_usage(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncMinuteUsageWithRawResponse:
        return self._with_raw_response


class MinuteUsageWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_minute_usage(
        self,
        *,
        body: MinuteUsageRequest | MinuteUsageRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMinuteUsageResponse, GetMinuteUsageErrorBody]:
        """Returns the number of reserved minutes used by account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/minute-usage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MinuteUsageRequest | MinuteUsageRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetMinuteUsageResponse],
            error_mapper=get_minute_usage_error_mapper,
            request_options=request_options,
        )


class AsyncMinuteUsageWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_minute_usage(
        self,
        *,
        body: MinuteUsageRequest | MinuteUsageRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMinuteUsageResponse, GetMinuteUsageErrorBody]:
        """Returns the number of reserved minutes used by account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/minute-usage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MinuteUsageRequest | MinuteUsageRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetMinuteUsageResponse],
            error_mapper=get_minute_usage_error_mapper,
            request_options=request_options,
        )
