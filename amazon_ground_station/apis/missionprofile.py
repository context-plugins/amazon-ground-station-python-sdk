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
from ..errors.create_mission_profile_error import CreateMissionProfileErrorBody, create_mission_profile_error_mapper
from ..errors.delete_mission_profile_error import DeleteMissionProfileErrorBody, delete_mission_profile_error_mapper
from ..errors.get_mission_profile_error import GetMissionProfileErrorBody, get_mission_profile_error_mapper
from ..errors.list_mission_profiles_error import ListMissionProfilesErrorBody, list_mission_profiles_error_mapper
from ..errors.update_mission_profile_error import UpdateMissionProfileErrorBody, update_mission_profile_error_mapper
from ..models.get_mission_profile_response import GetMissionProfileResponse
from ..models.list_mission_profiles_response import ListMissionProfilesResponse
from ..models.mission_profile_id_response import MissionProfileIdResponse
from ..models.missionprofile_request import MissionprofileRequest, MissionprofileRequestDict
from ..models.missionprofile_request_update_mission_profile import (
    MissionprofileRequestUpdateMissionProfile,
    MissionprofileRequestUpdateMissionProfileDict,
)
from ..server.server import Server


class Missionprofile:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MissionprofileWithRawResponse(client, server, auth)

    def create_mission_profile(
        self,
        *,
        body: MissionprofileRequest | MissionprofileRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> MissionProfileIdResponse:
        """Creates a mission profile. dataflowEdges is a list of lists of strings. Each lower level list of strings has
        two elements: a from ARN and a to ARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(self._with_raw_response.create_mission_profile(body=body, request_options=request_options))

    def delete_mission_profile(
        self, mission_profile_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> MissionProfileIdResponse:
        """Deletes a mission profile.

        Args:
            mission_profile_id: UUID of a mission profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_mission_profile(mission_profile_id, request_options=request_options)
        )

    def get_mission_profile(
        self, mission_profile_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetMissionProfileResponse:
        """Returns a mission profile.

        Args:
            mission_profile_id: UUID of a mission profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(self._with_raw_response.get_mission_profile(mission_profile_id, request_options=request_options))

    def list_mission_profiles(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListMissionProfilesResponse:
        """Returns a list of mission profiles.

        Args:
            max_results: Maximum number of mission profiles returned.
            next_token: Next token returned in the request of a previous ListMissionProfiles call. Used to get the next
                page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(
            self._with_raw_response.list_mission_profiles(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_mission_profile(
        self,
        mission_profile_id: str,
        *,
        body: MissionprofileRequestUpdateMissionProfile | MissionprofileRequestUpdateMissionProfileDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> MissionProfileIdResponse:
        """Updates a mission profile. Updating a mission profile will not update the execution parameters for existing
        future contacts.

        Args:
            mission_profile_id: UUID of a mission profile.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(
            self._with_raw_response.update_mission_profile(
                mission_profile_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> MissionprofileWithRawResponse:
        return self._with_raw_response


class AsyncMissionprofile:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMissionprofileWithRawResponse(client, server, auth)

    async def create_mission_profile(
        self,
        *,
        body: MissionprofileRequest | MissionprofileRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> MissionProfileIdResponse:
        """Creates a mission profile. dataflowEdges is a list of lists of strings. Each lower level list of strings has
        two elements: a from ARN and a to ARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(await self._with_raw_response.create_mission_profile(body=body, request_options=request_options))

    async def delete_mission_profile(
        self, mission_profile_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> MissionProfileIdResponse:
        """Deletes a mission profile.

        Args:
            mission_profile_id: UUID of a mission profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_mission_profile(mission_profile_id, request_options=request_options)
        )

    async def get_mission_profile(
        self, mission_profile_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetMissionProfileResponse:
        """Returns a mission profile.

        Args:
            mission_profile_id: UUID of a mission profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_mission_profile(mission_profile_id, request_options=request_options)
        )

    async def list_mission_profiles(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListMissionProfilesResponse:
        """Returns a list of mission profiles.

        Args:
            max_results: Maximum number of mission profiles returned.
            next_token: Next token returned in the request of a previous ListMissionProfiles call. Used to get the next
                page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_mission_profiles(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_mission_profile(
        self,
        mission_profile_id: str,
        *,
        body: MissionprofileRequestUpdateMissionProfile | MissionprofileRequestUpdateMissionProfileDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> MissionProfileIdResponse:
        """Updates a mission profile. Updating a mission profile will not update the execution parameters for existing
        future contacts.

        Args:
            mission_profile_id: UUID of a mission profile.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_mission_profile(
                mission_profile_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncMissionprofileWithRawResponse:
        return self._with_raw_response


class MissionprofileWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_mission_profile(
        self,
        *,
        body: MissionprofileRequest | MissionprofileRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[MissionProfileIdResponse, CreateMissionProfileErrorBody]:
        """Creates a mission profile. dataflowEdges is a list of lists of strings. Each lower level list of strings has
        two elements: a from ARN and a to ARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/missionprofile"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MissionprofileRequest | MissionprofileRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[MissionProfileIdResponse],
            error_mapper=create_mission_profile_error_mapper,
            request_options=request_options,
        )

    def delete_mission_profile(
        self, mission_profile_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[MissionProfileIdResponse, DeleteMissionProfileErrorBody]:
        """Deletes a mission profile.

        Args:
            mission_profile_id: UUID of a mission profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/missionprofile/{missionProfileId}"),
            path_params=[param[str]("missionProfileId", mission_profile_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[MissionProfileIdResponse],
            error_mapper=delete_mission_profile_error_mapper,
            request_options=request_options,
        )

    def get_mission_profile(
        self, mission_profile_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetMissionProfileResponse, GetMissionProfileErrorBody]:
        """Returns a mission profile.

        Args:
            mission_profile_id: UUID of a mission profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/missionprofile/{missionProfileId}"),
            path_params=[param[str]("missionProfileId", mission_profile_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetMissionProfileResponse],
            error_mapper=get_mission_profile_error_mapper,
            request_options=request_options,
        )

    def list_mission_profiles(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMissionProfilesResponse, ListMissionProfilesErrorBody]:
        """Returns a list of mission profiles.

        Args:
            max_results: Maximum number of mission profiles returned.
            next_token: Next token returned in the request of a previous ListMissionProfiles call. Used to get the next
                page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/missionprofile"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListMissionProfilesResponse],
            error_mapper=list_mission_profiles_error_mapper,
            request_options=request_options,
        )

    def update_mission_profile(
        self,
        mission_profile_id: str,
        *,
        body: MissionprofileRequestUpdateMissionProfile | MissionprofileRequestUpdateMissionProfileDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[MissionProfileIdResponse, UpdateMissionProfileErrorBody]:
        """Updates a mission profile. Updating a mission profile will not update the execution parameters for existing
        future contacts.

        Args:
            mission_profile_id: UUID of a mission profile.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/missionprofile/{missionProfileId}"),
            path_params=[param[str]("missionProfileId", mission_profile_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                MissionprofileRequestUpdateMissionProfile | MissionprofileRequestUpdateMissionProfileDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[MissionProfileIdResponse],
            error_mapper=update_mission_profile_error_mapper,
            request_options=request_options,
        )


class AsyncMissionprofileWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_mission_profile(
        self,
        *,
        body: MissionprofileRequest | MissionprofileRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[MissionProfileIdResponse, CreateMissionProfileErrorBody]:
        """Creates a mission profile. dataflowEdges is a list of lists of strings. Each lower level list of strings has
        two elements: a from ARN and a to ARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/missionprofile"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MissionprofileRequest | MissionprofileRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[MissionProfileIdResponse],
            error_mapper=create_mission_profile_error_mapper,
            request_options=request_options,
        )

    async def delete_mission_profile(
        self, mission_profile_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[MissionProfileIdResponse, DeleteMissionProfileErrorBody]:
        """Deletes a mission profile.

        Args:
            mission_profile_id: UUID of a mission profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/missionprofile/{missionProfileId}"),
            path_params=[param[str]("missionProfileId", mission_profile_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[MissionProfileIdResponse],
            error_mapper=delete_mission_profile_error_mapper,
            request_options=request_options,
        )

    async def get_mission_profile(
        self, mission_profile_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetMissionProfileResponse, GetMissionProfileErrorBody]:
        """Returns a mission profile.

        Args:
            mission_profile_id: UUID of a mission profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/missionprofile/{missionProfileId}"),
            path_params=[param[str]("missionProfileId", mission_profile_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetMissionProfileResponse],
            error_mapper=get_mission_profile_error_mapper,
            request_options=request_options,
        )

    async def list_mission_profiles(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMissionProfilesResponse, ListMissionProfilesErrorBody]:
        """Returns a list of mission profiles.

        Args:
            max_results: Maximum number of mission profiles returned.
            next_token: Next token returned in the request of a previous ListMissionProfiles call. Used to get the next
                page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/missionprofile"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListMissionProfilesResponse],
            error_mapper=list_mission_profiles_error_mapper,
            request_options=request_options,
        )

    async def update_mission_profile(
        self,
        mission_profile_id: str,
        *,
        body: MissionprofileRequestUpdateMissionProfile | MissionprofileRequestUpdateMissionProfileDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[MissionProfileIdResponse, UpdateMissionProfileErrorBody]:
        """Updates a mission profile. Updating a mission profile will not update the execution parameters for existing
        future contacts.

        Args:
            mission_profile_id: UUID of a mission profile.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/missionprofile/{missionProfileId}"),
            path_params=[param[str]("missionProfileId", mission_profile_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                MissionprofileRequestUpdateMissionProfile | MissionprofileRequestUpdateMissionProfileDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[MissionProfileIdResponse],
            error_mapper=update_mission_profile_error_mapper,
            request_options=request_options,
        )
