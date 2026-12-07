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
from ..errors.list_ground_stations_error import ListGroundStationsErrorBody, list_ground_stations_error_mapper
from ..models.list_ground_stations_response import ListGroundStationsResponse
from ..server.server import Server


class Groundstation:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GroundstationWithRawResponse(client, server, auth)

    def list_ground_stations(
        self,
        *,
        satellite_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListGroundStationsResponse:
        """Returns a list of ground stations.

        Args:
            satellite_id: Satellite ID to retrieve on-boarded ground stations.
            max_results: Maximum number of ground stations returned.
            next_token: Next token that can be supplied in the next call to get the next page of ground stations.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(
            self._with_raw_response.list_ground_stations(
                satellite_id=satellite_id,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> GroundstationWithRawResponse:
        return self._with_raw_response


class AsyncGroundstation:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGroundstationWithRawResponse(client, server, auth)

    async def list_ground_stations(
        self,
        *,
        satellite_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListGroundStationsResponse:
        """Returns a list of ground stations.

        Args:
            satellite_id: Satellite ID to retrieve on-boarded ground stations.
            max_results: Maximum number of ground stations returned.
            next_token: Next token that can be supplied in the next call to get the next page of ground stations.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_ground_stations(
                satellite_id=satellite_id,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncGroundstationWithRawResponse:
        return self._with_raw_response


class GroundstationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_ground_stations(
        self,
        *,
        satellite_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGroundStationsResponse, ListGroundStationsErrorBody]:
        """Returns a list of ground stations.

        Args:
            satellite_id: Satellite ID to retrieve on-boarded ground stations.
            max_results: Maximum number of ground stations returned.
            next_token: Next token that can be supplied in the next call to get the next page of ground stations.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/groundstation"),
            query_params=[
                param[str | None]("satelliteId", satellite_id),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListGroundStationsResponse],
            error_mapper=list_ground_stations_error_mapper,
            request_options=request_options,
        )


class AsyncGroundstationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_ground_stations(
        self,
        *,
        satellite_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGroundStationsResponse, ListGroundStationsErrorBody]:
        """Returns a list of ground stations.

        Args:
            satellite_id: Satellite ID to retrieve on-boarded ground stations.
            max_results: Maximum number of ground stations returned.
            next_token: Next token that can be supplied in the next call to get the next page of ground stations.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/groundstation"),
            query_params=[
                param[str | None]("satelliteId", satellite_id),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListGroundStationsResponse],
            error_mapper=list_ground_stations_error_mapper,
            request_options=request_options,
        )
