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
from ..errors.create_dataflow_endpoint_group_v2_error import (
    CreateDataflowEndpointGroupV2ErrorBody,
    create_dataflow_endpoint_group_v2_error_mapper,
)
from ..errors.get_agent_task_response_url_error import (
    GetAgentTaskResponseUrlErrorBody,
    get_agent_task_response_url_error_mapper,
)
from ..errors.list_antennas_error import ListAntennasErrorBody, list_antennas_error_mapper
from ..errors.list_ground_station_reservations_error import (
    ListGroundStationReservationsErrorBody,
    list_ground_station_reservations_error_mapper,
)
from ..models.create_dataflow_endpoint_group_v2_response import CreateDataflowEndpointGroupV2Response
from ..models.dataflow_endpoint_group_v2_request import (
    DataflowEndpointGroupV2Request,
    DataflowEndpointGroupV2RequestDict,
)
from ..models.enums.reservation_type_list_ground_station_reservations import (
    ReservationTypeListGroundStationReservationsOrStr,
)
from ..models.get_agent_task_response_url_response import GetAgentTaskResponseUrlResponse
from ..models.list_antennas_response import ListAntennasResponse
from ..models.list_ground_station_reservations_response import ListGroundStationReservationsResponse
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def create_dataflow_endpoint_group_v2(
        self,
        *,
        body: DataflowEndpointGroupV2Request | DataflowEndpointGroupV2RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDataflowEndpointGroupV2Response:
        """Creates a DataflowEndpoint group containing the specified list of Ground Station Agent based endpoints. The
        name field in each endpoint is used in your mission profile DataflowEndpointConfig to specify which endpoints to
        use during a contact. When a contact uses multiple DataflowEndpointConfig objects, each Config must match a
        DataflowEndpoint in the same group.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException
                ServiceQuotaExceededException ``error`` is ``ServiceQuotaExceededException | InvalidParameterException |
                ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(
            self._with_raw_response.create_dataflow_endpoint_group_v2(body=body, request_options=request_options)
        )

    def get_agent_task_response_url(
        self, agent_id: str, task_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetAgentTaskResponseUrlResponse:
        """For use by AWS Ground Station Agent and shouldn't be called directly. Gets a presigned URL for uploading
        agent task response logs.

        Args:
            agent_id: UUID of agent requesting the response URL.
            task_id: GUID of the agent task for which the response URL is being requested.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(
            self._with_raw_response.get_agent_task_response_url(agent_id, task_id, request_options=request_options)
        )

    def list_antennas(
        self,
        ground_station_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAntennasResponse:
        """Returns a list of antennas at a specified ground station.

        Args:
            ground_station_id: ID of a ground station.
            max_results: Maximum number of antennas returned.
            next_token: Next token returned in the request of a previous ListAntennas call. Used to get the next page of
                results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ``error`` is ``InvalidParameterException |
                DependencyException | RawError``."""
        return unwrap(
            self._with_raw_response.list_antennas(
                ground_station_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_ground_station_reservations(
        self,
        ground_station_id: str,
        start_time: str,
        end_time: str,
        *,
        reservation_types: list[ReservationTypeListGroundStationReservationsOrStr] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListGroundStationReservationsResponse:
        """Returns a list of reservations for a specified ground station.

        Args:
            ground_station_id: ID of a ground station.
            start_time: Start time of the reservation window in UTC.
            end_time: End time of the reservation window in UTC.
            reservation_types: Types of reservations to filter by.
            max_results: Maximum number of ground station reservations returned.
            next_token: Next token returned in the request of a previous ListGroundStationReservations call. Used to get
                the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ``error`` is ``InvalidParameterException |
                DependencyException | RawError``."""
        return unwrap(
            self._with_raw_response.list_ground_station_reservations(
                ground_station_id,
                start_time,
                end_time,
                reservation_types=reservation_types,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def create_dataflow_endpoint_group_v2(
        self,
        *,
        body: DataflowEndpointGroupV2Request | DataflowEndpointGroupV2RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDataflowEndpointGroupV2Response:
        """Creates a DataflowEndpoint group containing the specified list of Ground Station Agent based endpoints. The
        name field in each endpoint is used in your mission profile DataflowEndpointConfig to specify which endpoints to
        use during a contact. When a contact uses multiple DataflowEndpointConfig objects, each Config must match a
        DataflowEndpoint in the same group.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException
                ServiceQuotaExceededException ``error`` is ``ServiceQuotaExceededException | InvalidParameterException |
                ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_dataflow_endpoint_group_v2(body=body, request_options=request_options)
        )

    async def get_agent_task_response_url(
        self, agent_id: str, task_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetAgentTaskResponseUrlResponse:
        """For use by AWS Ground Station Agent and shouldn't be called directly. Gets a presigned URL for uploading
        agent task response logs.

        Args:
            agent_id: UUID of agent requesting the response URL.
            task_id: GUID of the agent task for which the response URL is being requested.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_agent_task_response_url(
                agent_id, task_id, request_options=request_options
            ),
        )

    async def list_antennas(
        self,
        ground_station_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAntennasResponse:
        """Returns a list of antennas at a specified ground station.

        Args:
            ground_station_id: ID of a ground station.
            max_results: Maximum number of antennas returned.
            next_token: Next token returned in the request of a previous ListAntennas call. Used to get the next page of
                results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ``error`` is ``InvalidParameterException |
                DependencyException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_antennas(
                ground_station_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_ground_station_reservations(
        self,
        ground_station_id: str,
        start_time: str,
        end_time: str,
        *,
        reservation_types: list[ReservationTypeListGroundStationReservationsOrStr] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListGroundStationReservationsResponse:
        """Returns a list of reservations for a specified ground station.

        Args:
            ground_station_id: ID of a ground station.
            start_time: Start time of the reservation window in UTC.
            end_time: End time of the reservation window in UTC.
            reservation_types: Types of reservations to filter by.
            max_results: Maximum number of ground station reservations returned.
            next_token: Next token returned in the request of a previous ListGroundStationReservations call. Used to get
                the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ``error`` is ``InvalidParameterException |
                DependencyException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_ground_station_reservations(
                ground_station_id,
                start_time,
                end_time,
                reservation_types=reservation_types,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_dataflow_endpoint_group_v2(
        self,
        *,
        body: DataflowEndpointGroupV2Request | DataflowEndpointGroupV2RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDataflowEndpointGroupV2Response, CreateDataflowEndpointGroupV2ErrorBody]:
        """Creates a DataflowEndpoint group containing the specified list of Ground Station Agent based endpoints. The
        name field in each endpoint is used in your mission profile DataflowEndpointConfig to specify which endpoints to
        use during a contact. When a contact uses multiple DataflowEndpointConfig objects, each Config must match a
        DataflowEndpoint in the same group.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/dataflowEndpointGroupV2"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DataflowEndpointGroupV2Request | DataflowEndpointGroupV2RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDataflowEndpointGroupV2Response],
            error_mapper=create_dataflow_endpoint_group_v2_error_mapper,
            request_options=request_options,
        )

    def get_agent_task_response_url(
        self, agent_id: str, task_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetAgentTaskResponseUrlResponse, GetAgentTaskResponseUrlErrorBody]:
        """For use by AWS Ground Station Agent and shouldn't be called directly. Gets a presigned URL for uploading
        agent task response logs.

        Args:
            agent_id: UUID of agent requesting the response URL.
            task_id: GUID of the agent task for which the response URL is being requested.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/agentResponseUrl/{agentId}/{taskId}"),
            path_params=[param[str]("agentId", agent_id), param[str]("taskId", task_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAgentTaskResponseUrlResponse],
            error_mapper=get_agent_task_response_url_error_mapper,
            request_options=request_options,
        )

    def list_antennas(
        self,
        ground_station_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAntennasResponse, ListAntennasErrorBody]:
        """Returns a list of antennas at a specified ground station.

        Args:
            ground_station_id: ID of a ground station.
            max_results: Maximum number of antennas returned.
            next_token: Next token returned in the request of a previous ListAntennas call. Used to get the next page of
                results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/groundstation/{groundStationId}/antenna"),
            path_params=[param[str]("groundStationId", ground_station_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAntennasResponse],
            error_mapper=list_antennas_error_mapper,
            request_options=request_options,
        )

    def list_ground_station_reservations(
        self,
        ground_station_id: str,
        start_time: str,
        end_time: str,
        *,
        reservation_types: list[ReservationTypeListGroundStationReservationsOrStr] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGroundStationReservationsResponse, ListGroundStationReservationsErrorBody]:
        """Returns a list of reservations for a specified ground station.

        Args:
            ground_station_id: ID of a ground station.
            start_time: Start time of the reservation window in UTC.
            end_time: End time of the reservation window in UTC.
            reservation_types: Types of reservations to filter by.
            max_results: Maximum number of ground station reservations returned.
            next_token: Next token returned in the request of a previous ListGroundStationReservations call. Used to get
                the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/groundstation/{groundStationId}/reservation"),
            path_params=[param[str]("groundStationId", ground_station_id)],
            query_params=[
                param[str]("startTime", start_time),
                param[str]("endTime", end_time),
                param[list[ReservationTypeListGroundStationReservationsOrStr] | None](
                    "reservationTypes", reservation_types
                ),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListGroundStationReservationsResponse],
            error_mapper=list_ground_station_reservations_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_dataflow_endpoint_group_v2(
        self,
        *,
        body: DataflowEndpointGroupV2Request | DataflowEndpointGroupV2RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDataflowEndpointGroupV2Response, CreateDataflowEndpointGroupV2ErrorBody]:
        """Creates a DataflowEndpoint group containing the specified list of Ground Station Agent based endpoints. The
        name field in each endpoint is used in your mission profile DataflowEndpointConfig to specify which endpoints to
        use during a contact. When a contact uses multiple DataflowEndpointConfig objects, each Config must match a
        DataflowEndpoint in the same group.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/dataflowEndpointGroupV2"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DataflowEndpointGroupV2Request | DataflowEndpointGroupV2RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDataflowEndpointGroupV2Response],
            error_mapper=create_dataflow_endpoint_group_v2_error_mapper,
            request_options=request_options,
        )

    async def get_agent_task_response_url(
        self, agent_id: str, task_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetAgentTaskResponseUrlResponse, GetAgentTaskResponseUrlErrorBody]:
        """For use by AWS Ground Station Agent and shouldn't be called directly. Gets a presigned URL for uploading
        agent task response logs.

        Args:
            agent_id: UUID of agent requesting the response URL.
            task_id: GUID of the agent task for which the response URL is being requested.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/agentResponseUrl/{agentId}/{taskId}"),
            path_params=[param[str]("agentId", agent_id), param[str]("taskId", task_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAgentTaskResponseUrlResponse],
            error_mapper=get_agent_task_response_url_error_mapper,
            request_options=request_options,
        )

    async def list_antennas(
        self,
        ground_station_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAntennasResponse, ListAntennasErrorBody]:
        """Returns a list of antennas at a specified ground station.

        Args:
            ground_station_id: ID of a ground station.
            max_results: Maximum number of antennas returned.
            next_token: Next token returned in the request of a previous ListAntennas call. Used to get the next page of
                results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/groundstation/{groundStationId}/antenna"),
            path_params=[param[str]("groundStationId", ground_station_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAntennasResponse],
            error_mapper=list_antennas_error_mapper,
            request_options=request_options,
        )

    async def list_ground_station_reservations(
        self,
        ground_station_id: str,
        start_time: str,
        end_time: str,
        *,
        reservation_types: list[ReservationTypeListGroundStationReservationsOrStr] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGroundStationReservationsResponse, ListGroundStationReservationsErrorBody]:
        """Returns a list of reservations for a specified ground station.

        Args:
            ground_station_id: ID of a ground station.
            start_time: Start time of the reservation window in UTC.
            end_time: End time of the reservation window in UTC.
            reservation_types: Types of reservations to filter by.
            max_results: Maximum number of ground station reservations returned.
            next_token: Next token returned in the request of a previous ListGroundStationReservations call. Used to get
                the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/groundstation/{groundStationId}/reservation"),
            path_params=[param[str]("groundStationId", ground_station_id)],
            query_params=[
                param[str]("startTime", start_time),
                param[str]("endTime", end_time),
                param[list[ReservationTypeListGroundStationReservationsOrStr] | None](
                    "reservationTypes", reservation_types
                ),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListGroundStationReservationsResponse],
            error_mapper=list_ground_station_reservations_error_mapper,
            request_options=request_options,
        )
