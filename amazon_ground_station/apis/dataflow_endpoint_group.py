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
from ..errors.create_dataflow_endpoint_group_error import (
    CreateDataflowEndpointGroupErrorBody,
    create_dataflow_endpoint_group_error_mapper,
)
from ..errors.delete_dataflow_endpoint_group_error import (
    DeleteDataflowEndpointGroupErrorBody,
    delete_dataflow_endpoint_group_error_mapper,
)
from ..errors.get_dataflow_endpoint_group_error import (
    GetDataflowEndpointGroupErrorBody,
    get_dataflow_endpoint_group_error_mapper,
)
from ..errors.list_dataflow_endpoint_groups_error import (
    ListDataflowEndpointGroupsErrorBody,
    list_dataflow_endpoint_groups_error_mapper,
)
from ..models.dataflow_endpoint_group_id_response import DataflowEndpointGroupIdResponse
from ..models.dataflow_endpoint_group_request import DataflowEndpointGroupRequest, DataflowEndpointGroupRequestDict
from ..models.get_dataflow_endpoint_group_response import GetDataflowEndpointGroupResponse
from ..models.list_dataflow_endpoint_groups_response import ListDataflowEndpointGroupsResponse
from ..server.server import Server


class DataflowEndpointGroup:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DataflowEndpointGroupWithRawResponse(client, server, auth)

    def create_dataflow_endpoint_group(
        self,
        *,
        body: DataflowEndpointGroupRequest | DataflowEndpointGroupRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DataflowEndpointGroupIdResponse:
        """Creates a DataflowEndpoint group containing the specified list of DataflowEndpoint objects. The name field in
        each endpoint is used in your mission profile DataflowEndpointConfig to specify which endpoints to use during a
        contact. When a contact uses multiple DataflowEndpointConfig objects, each Config must match a DataflowEndpoint
        in the same group.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(
            self._with_raw_response.create_dataflow_endpoint_group(body=body, request_options=request_options)
        )

    def delete_dataflow_endpoint_group(
        self, dataflow_endpoint_group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DataflowEndpointGroupIdResponse:
        """Deletes a dataflow endpoint group.

        Args:
            dataflow_endpoint_group_id: UUID of a dataflow endpoint group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_dataflow_endpoint_group(
                dataflow_endpoint_group_id, request_options=request_options
            ),
        )

    def get_dataflow_endpoint_group(
        self, dataflow_endpoint_group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetDataflowEndpointGroupResponse:
        """Returns the dataflow endpoint group.

        Args:
            dataflow_endpoint_group_id: UUID of a dataflow endpoint group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(
            self._with_raw_response.get_dataflow_endpoint_group(
                dataflow_endpoint_group_id, request_options=request_options
            ),
        )

    def list_dataflow_endpoint_groups(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDataflowEndpointGroupsResponse:
        """Returns a list of DataflowEndpoint groups.

        Args:
            max_results: Maximum number of dataflow endpoint groups returned.
            next_token: Next token returned in the request of a previous ListDataflowEndpointGroups call. Used to get
                the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(
            self._with_raw_response.list_dataflow_endpoint_groups(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> DataflowEndpointGroupWithRawResponse:
        return self._with_raw_response


class AsyncDataflowEndpointGroup:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDataflowEndpointGroupWithRawResponse(client, server, auth)

    async def create_dataflow_endpoint_group(
        self,
        *,
        body: DataflowEndpointGroupRequest | DataflowEndpointGroupRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DataflowEndpointGroupIdResponse:
        """Creates a DataflowEndpoint group containing the specified list of DataflowEndpoint objects. The name field in
        each endpoint is used in your mission profile DataflowEndpointConfig to specify which endpoints to use during a
        contact. When a contact uses multiple DataflowEndpointConfig objects, each Config must match a DataflowEndpoint
        in the same group.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_dataflow_endpoint_group(body=body, request_options=request_options)
        )

    async def delete_dataflow_endpoint_group(
        self, dataflow_endpoint_group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DataflowEndpointGroupIdResponse:
        """Deletes a dataflow endpoint group.

        Args:
            dataflow_endpoint_group_id: UUID of a dataflow endpoint group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_dataflow_endpoint_group(
                dataflow_endpoint_group_id, request_options=request_options
            ),
        )

    async def get_dataflow_endpoint_group(
        self, dataflow_endpoint_group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetDataflowEndpointGroupResponse:
        """Returns the dataflow endpoint group.

        Args:
            dataflow_endpoint_group_id: UUID of a dataflow endpoint group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_dataflow_endpoint_group(
                dataflow_endpoint_group_id, request_options=request_options
            ),
        )

    async def list_dataflow_endpoint_groups(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDataflowEndpointGroupsResponse:
        """Returns a list of DataflowEndpoint groups.

        Args:
            max_results: Maximum number of dataflow endpoint groups returned.
            next_token: Next token returned in the request of a previous ListDataflowEndpointGroups call. Used to get
                the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_dataflow_endpoint_groups(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDataflowEndpointGroupWithRawResponse:
        return self._with_raw_response


class DataflowEndpointGroupWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_dataflow_endpoint_group(
        self,
        *,
        body: DataflowEndpointGroupRequest | DataflowEndpointGroupRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DataflowEndpointGroupIdResponse, CreateDataflowEndpointGroupErrorBody]:
        """Creates a DataflowEndpoint group containing the specified list of DataflowEndpoint objects. The name field in
        each endpoint is used in your mission profile DataflowEndpointConfig to specify which endpoints to use during a
        contact. When a contact uses multiple DataflowEndpointConfig objects, each Config must match a DataflowEndpoint
        in the same group.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/dataflowEndpointGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DataflowEndpointGroupRequest | DataflowEndpointGroupRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DataflowEndpointGroupIdResponse],
            error_mapper=create_dataflow_endpoint_group_error_mapper,
            request_options=request_options,
        )

    def delete_dataflow_endpoint_group(
        self, dataflow_endpoint_group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DataflowEndpointGroupIdResponse, DeleteDataflowEndpointGroupErrorBody]:
        """Deletes a dataflow endpoint group.

        Args:
            dataflow_endpoint_group_id: UUID of a dataflow endpoint group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/dataflowEndpointGroup/{dataflowEndpointGroupId}"),
            path_params=[param[str]("dataflowEndpointGroupId", dataflow_endpoint_group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DataflowEndpointGroupIdResponse],
            error_mapper=delete_dataflow_endpoint_group_error_mapper,
            request_options=request_options,
        )

    def get_dataflow_endpoint_group(
        self, dataflow_endpoint_group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDataflowEndpointGroupResponse, GetDataflowEndpointGroupErrorBody]:
        """Returns the dataflow endpoint group.

        Args:
            dataflow_endpoint_group_id: UUID of a dataflow endpoint group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/dataflowEndpointGroup/{dataflowEndpointGroupId}"),
            path_params=[param[str]("dataflowEndpointGroupId", dataflow_endpoint_group_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDataflowEndpointGroupResponse],
            error_mapper=get_dataflow_endpoint_group_error_mapper,
            request_options=request_options,
        )

    def list_dataflow_endpoint_groups(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataflowEndpointGroupsResponse, ListDataflowEndpointGroupsErrorBody]:
        """Returns a list of DataflowEndpoint groups.

        Args:
            max_results: Maximum number of dataflow endpoint groups returned.
            next_token: Next token returned in the request of a previous ListDataflowEndpointGroups call. Used to get
                the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/dataflowEndpointGroup"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDataflowEndpointGroupsResponse],
            error_mapper=list_dataflow_endpoint_groups_error_mapper,
            request_options=request_options,
        )


class AsyncDataflowEndpointGroupWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_dataflow_endpoint_group(
        self,
        *,
        body: DataflowEndpointGroupRequest | DataflowEndpointGroupRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DataflowEndpointGroupIdResponse, CreateDataflowEndpointGroupErrorBody]:
        """Creates a DataflowEndpoint group containing the specified list of DataflowEndpoint objects. The name field in
        each endpoint is used in your mission profile DataflowEndpointConfig to specify which endpoints to use during a
        contact. When a contact uses multiple DataflowEndpointConfig objects, each Config must match a DataflowEndpoint
        in the same group.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/dataflowEndpointGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DataflowEndpointGroupRequest | DataflowEndpointGroupRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DataflowEndpointGroupIdResponse],
            error_mapper=create_dataflow_endpoint_group_error_mapper,
            request_options=request_options,
        )

    async def delete_dataflow_endpoint_group(
        self, dataflow_endpoint_group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DataflowEndpointGroupIdResponse, DeleteDataflowEndpointGroupErrorBody]:
        """Deletes a dataflow endpoint group.

        Args:
            dataflow_endpoint_group_id: UUID of a dataflow endpoint group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/dataflowEndpointGroup/{dataflowEndpointGroupId}"),
            path_params=[param[str]("dataflowEndpointGroupId", dataflow_endpoint_group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DataflowEndpointGroupIdResponse],
            error_mapper=delete_dataflow_endpoint_group_error_mapper,
            request_options=request_options,
        )

    async def get_dataflow_endpoint_group(
        self, dataflow_endpoint_group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDataflowEndpointGroupResponse, GetDataflowEndpointGroupErrorBody]:
        """Returns the dataflow endpoint group.

        Args:
            dataflow_endpoint_group_id: UUID of a dataflow endpoint group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/dataflowEndpointGroup/{dataflowEndpointGroupId}"),
            path_params=[param[str]("dataflowEndpointGroupId", dataflow_endpoint_group_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDataflowEndpointGroupResponse],
            error_mapper=get_dataflow_endpoint_group_error_mapper,
            request_options=request_options,
        )

    async def list_dataflow_endpoint_groups(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataflowEndpointGroupsResponse, ListDataflowEndpointGroupsErrorBody]:
        """Returns a list of DataflowEndpoint groups.

        Args:
            max_results: Maximum number of dataflow endpoint groups returned.
            next_token: Next token returned in the request of a previous ListDataflowEndpointGroups call. Used to get
                the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/dataflowEndpointGroup"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDataflowEndpointGroupsResponse],
            error_mapper=list_dataflow_endpoint_groups_error_mapper,
            request_options=request_options,
        )
