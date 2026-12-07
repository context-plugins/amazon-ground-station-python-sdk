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
from ..errors.create_ephemeris_error import CreateEphemerisErrorBody, create_ephemeris_error_mapper
from ..errors.delete_ephemeris_error import DeleteEphemerisErrorBody, delete_ephemeris_error_mapper
from ..errors.describe_ephemeris_error import DescribeEphemerisErrorBody, describe_ephemeris_error_mapper
from ..errors.update_ephemeris_error import UpdateEphemerisErrorBody, update_ephemeris_error_mapper
from ..models.describe_ephemeris_response import DescribeEphemerisResponse
from ..models.ephemeris_id_response import EphemerisIdResponse
from ..models.ephemeris_request import EphemerisRequest, EphemerisRequestDict
from ..models.ephemeris_request_update_ephemeris import (
    EphemerisRequestUpdateEphemeris,
    EphemerisRequestUpdateEphemerisDict,
)
from ..server.server import Server


class Ephemeris:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EphemerisWithRawResponse(client, server, auth)

    def create_ephemeris(
        self,
        *,
        body: EphemerisRequest | EphemerisRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EphemerisIdResponse:
        """Create an ephemeris with your specified EphemerisData.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(self._with_raw_response.create_ephemeris(body=body, request_options=request_options))

    def delete_ephemeris(
        self, ephemeris_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> EphemerisIdResponse:
        """Delete an ephemeris.

        Args:
            ephemeris_id: The AWS Ground Station ephemeris ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceInUseException ResourceNotFoundException
                ``error`` is ``ResourceInUseException | InvalidParameterException | ResourceNotFoundException |
                DependencyException | RawError``."""
        return unwrap(self._with_raw_response.delete_ephemeris(ephemeris_id, request_options=request_options))

    def describe_ephemeris(
        self, ephemeris_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeEphemerisResponse:
        """Retrieve information about an existing ephemeris.

        Args:
            ephemeris_id: The AWS Ground Station ephemeris ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(self._with_raw_response.describe_ephemeris(ephemeris_id, request_options=request_options))

    def update_ephemeris(
        self,
        ephemeris_id: str,
        *,
        body: EphemerisRequestUpdateEphemeris | EphemerisRequestUpdateEphemerisDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EphemerisIdResponse:
        """Update an existing ephemeris.

        Args:
            ephemeris_id: The AWS Ground Station ephemeris ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(
            self._with_raw_response.update_ephemeris(ephemeris_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> EphemerisWithRawResponse:
        return self._with_raw_response


class AsyncEphemeris:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEphemerisWithRawResponse(client, server, auth)

    async def create_ephemeris(
        self,
        *,
        body: EphemerisRequest | EphemerisRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EphemerisIdResponse:
        """Create an ephemeris with your specified EphemerisData.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(await self._with_raw_response.create_ephemeris(body=body, request_options=request_options))

    async def delete_ephemeris(
        self, ephemeris_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> EphemerisIdResponse:
        """Delete an ephemeris.

        Args:
            ephemeris_id: The AWS Ground Station ephemeris ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceInUseException ResourceNotFoundException
                ``error`` is ``ResourceInUseException | InvalidParameterException | ResourceNotFoundException |
                DependencyException | RawError``."""
        return unwrap(await self._with_raw_response.delete_ephemeris(ephemeris_id, request_options=request_options))

    async def describe_ephemeris(
        self, ephemeris_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeEphemerisResponse:
        """Retrieve information about an existing ephemeris.

        Args:
            ephemeris_id: The AWS Ground Station ephemeris ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(await self._with_raw_response.describe_ephemeris(ephemeris_id, request_options=request_options))

    async def update_ephemeris(
        self,
        ephemeris_id: str,
        *,
        body: EphemerisRequestUpdateEphemeris | EphemerisRequestUpdateEphemerisDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EphemerisIdResponse:
        """Update an existing ephemeris.

        Args:
            ephemeris_id: The AWS Ground Station ephemeris ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_ephemeris(ephemeris_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncEphemerisWithRawResponse:
        return self._with_raw_response


class EphemerisWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_ephemeris(
        self,
        *,
        body: EphemerisRequest | EphemerisRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EphemerisIdResponse, CreateEphemerisErrorBody]:
        """Create an ephemeris with your specified EphemerisData.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ephemeris"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EphemerisRequest | EphemerisRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[EphemerisIdResponse],
            error_mapper=create_ephemeris_error_mapper,
            request_options=request_options,
        )

    def delete_ephemeris(
        self, ephemeris_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[EphemerisIdResponse, DeleteEphemerisErrorBody]:
        """Delete an ephemeris.

        Args:
            ephemeris_id: The AWS Ground Station ephemeris ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/ephemeris/{ephemerisId}"),
            path_params=[param[str]("ephemerisId", ephemeris_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[EphemerisIdResponse],
            error_mapper=delete_ephemeris_error_mapper,
            request_options=request_options,
        )

    def describe_ephemeris(
        self, ephemeris_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeEphemerisResponse, DescribeEphemerisErrorBody]:
        """Retrieve information about an existing ephemeris.

        Args:
            ephemeris_id: The AWS Ground Station ephemeris ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ephemeris/{ephemerisId}"),
            path_params=[param[str]("ephemerisId", ephemeris_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeEphemerisResponse],
            error_mapper=describe_ephemeris_error_mapper,
            request_options=request_options,
        )

    def update_ephemeris(
        self,
        ephemeris_id: str,
        *,
        body: EphemerisRequestUpdateEphemeris | EphemerisRequestUpdateEphemerisDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EphemerisIdResponse, UpdateEphemerisErrorBody]:
        """Update an existing ephemeris.

        Args:
            ephemeris_id: The AWS Ground Station ephemeris ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/ephemeris/{ephemerisId}"),
            path_params=[param[str]("ephemerisId", ephemeris_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EphemerisRequestUpdateEphemeris | EphemerisRequestUpdateEphemerisDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[EphemerisIdResponse],
            error_mapper=update_ephemeris_error_mapper,
            request_options=request_options,
        )


class AsyncEphemerisWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_ephemeris(
        self,
        *,
        body: EphemerisRequest | EphemerisRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EphemerisIdResponse, CreateEphemerisErrorBody]:
        """Create an ephemeris with your specified EphemerisData.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ephemeris"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EphemerisRequest | EphemerisRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[EphemerisIdResponse],
            error_mapper=create_ephemeris_error_mapper,
            request_options=request_options,
        )

    async def delete_ephemeris(
        self, ephemeris_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[EphemerisIdResponse, DeleteEphemerisErrorBody]:
        """Delete an ephemeris.

        Args:
            ephemeris_id: The AWS Ground Station ephemeris ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/ephemeris/{ephemerisId}"),
            path_params=[param[str]("ephemerisId", ephemeris_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[EphemerisIdResponse],
            error_mapper=delete_ephemeris_error_mapper,
            request_options=request_options,
        )

    async def describe_ephemeris(
        self, ephemeris_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeEphemerisResponse, DescribeEphemerisErrorBody]:
        """Retrieve information about an existing ephemeris.

        Args:
            ephemeris_id: The AWS Ground Station ephemeris ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ephemeris/{ephemerisId}"),
            path_params=[param[str]("ephemerisId", ephemeris_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeEphemerisResponse],
            error_mapper=describe_ephemeris_error_mapper,
            request_options=request_options,
        )

    async def update_ephemeris(
        self,
        ephemeris_id: str,
        *,
        body: EphemerisRequestUpdateEphemeris | EphemerisRequestUpdateEphemerisDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EphemerisIdResponse, UpdateEphemerisErrorBody]:
        """Update an existing ephemeris.

        Args:
            ephemeris_id: The AWS Ground Station ephemeris ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/ephemeris/{ephemerisId}"),
            path_params=[param[str]("ephemerisId", ephemeris_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EphemerisRequestUpdateEphemeris | EphemerisRequestUpdateEphemerisDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[EphemerisIdResponse],
            error_mapper=update_ephemeris_error_mapper,
            request_options=request_options,
        )
