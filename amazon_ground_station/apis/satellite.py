from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_satellite_error import GetSatelliteErrorBody, get_satellite_error_mapper
from ..errors.list_satellites_error import ListSatellitesErrorBody, list_satellites_error_mapper
from ..models.get_satellite_response import GetSatelliteResponse
from ..models.list_satellites_response import ListSatellitesResponse
from ..server.server import Server


class Satellite:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SatelliteWithRawResponse(client, server, auth)

    def get_satellite(
        self, satellite_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetSatelliteResponse:
        """Returns a satellite.

        Args:
            satellite_id: UUID of a satellite.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(self._with_raw_response.get_satellite(satellite_id, request_options=request_options))

    def list_satellites(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListSatellitesResponse:
        """Returns a list of satellites.

        Args:
            max_results: Maximum number of satellites returned.
            next_token: Next token that can be supplied in the next call to get the next page of satellites.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(
            self._with_raw_response.list_satellites(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> SatelliteWithRawResponse:
        return self._with_raw_response


class AsyncSatellite:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSatelliteWithRawResponse(client, server, auth)

    async def get_satellite(
        self, satellite_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetSatelliteResponse:
        """Returns a satellite.

        Args:
            satellite_id: UUID of a satellite.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(await self._with_raw_response.get_satellite(satellite_id, request_options=request_options))

    async def list_satellites(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListSatellitesResponse:
        """Returns a list of satellites.

        Args:
            max_results: Maximum number of satellites returned.
            next_token: Next token that can be supplied in the next call to get the next page of satellites.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_satellites(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncSatelliteWithRawResponse:
        return self._with_raw_response


class SatelliteWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_satellite(
        self, satellite_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetSatelliteResponse, GetSatelliteErrorBody]:
        """Returns a satellite.

        Args:
            satellite_id: UUID of a satellite.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/satellite/{satelliteId}"),
            path_params=[param[str]("satelliteId", satellite_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetSatelliteResponse],
            error_mapper=get_satellite_error_mapper,
            request_options=request_options,
        )

    def list_satellites(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSatellitesResponse, ListSatellitesErrorBody]:
        """Returns a list of satellites.

        Args:
            max_results: Maximum number of satellites returned.
            next_token: Next token that can be supplied in the next call to get the next page of satellites.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/satellite"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListSatellitesResponse],
            error_mapper=list_satellites_error_mapper,
            request_options=request_options,
        )


class AsyncSatelliteWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_satellite(
        self, satellite_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetSatelliteResponse, GetSatelliteErrorBody]:
        """Returns a satellite.

        Args:
            satellite_id: UUID of a satellite.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/satellite/{satelliteId}"),
            path_params=[param[str]("satelliteId", satellite_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetSatelliteResponse],
            error_mapper=get_satellite_error_mapper,
            request_options=request_options,
        )

    async def list_satellites(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSatellitesResponse, ListSatellitesErrorBody]:
        """Returns a list of satellites.

        Args:
            max_results: Maximum number of satellites returned.
            next_token: Next token that can be supplied in the next call to get the next page of satellites.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/satellite"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListSatellitesResponse],
            error_mapper=list_satellites_error_mapper,
            request_options=request_options,
        )
