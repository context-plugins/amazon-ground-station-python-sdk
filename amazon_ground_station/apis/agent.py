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
from ..errors.get_agent_configuration_error import GetAgentConfigurationErrorBody, get_agent_configuration_error_mapper
from ..errors.register_agent_error import RegisterAgentErrorBody, register_agent_error_mapper
from ..errors.update_agent_status_error import UpdateAgentStatusErrorBody, update_agent_status_error_mapper
from ..models.agent_request import AgentRequest, AgentRequestDict
from ..models.agent_request_update_agent_status import AgentRequestUpdateAgentStatus, AgentRequestUpdateAgentStatusDict
from ..models.get_agent_configuration_response import GetAgentConfigurationResponse
from ..models.register_agent_response import RegisterAgentResponse
from ..models.update_agent_status_response import UpdateAgentStatusResponse
from ..server.server import Server


class Agent:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AgentWithRawResponse(client, server, auth)

    def get_agent_configuration(
        self, agent_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetAgentConfigurationResponse:
        """For use by AWS Ground Station Agent and shouldn't be called directly. Gets the latest configuration
        information for a registered agent.

        Args:
            agent_id: UUID of agent to get configuration information for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(self._with_raw_response.get_agent_configuration(agent_id, request_options=request_options))

    def register_agent(
        self,
        *,
        body: AgentRequest | AgentRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RegisterAgentResponse:
        """For use by AWS Ground Station Agent and shouldn't be called directly. Registers a new agent with AWS Ground
        Station.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(self._with_raw_response.register_agent(body=body, request_options=request_options))

    def update_agent_status(
        self,
        agent_id: str,
        *,
        body: AgentRequestUpdateAgentStatus | AgentRequestUpdateAgentStatusDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateAgentStatusResponse:
        """For use by AWS Ground Station Agent and shouldn't be called directly. Update the status of the agent.

        Args:
            agent_id: UUID of agent to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(self._with_raw_response.update_agent_status(agent_id, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AgentWithRawResponse:
        return self._with_raw_response


class AsyncAgent:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAgentWithRawResponse(client, server, auth)

    async def get_agent_configuration(
        self, agent_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetAgentConfigurationResponse:
        """For use by AWS Ground Station Agent and shouldn't be called directly. Gets the latest configuration
        information for a registered agent.

        Args:
            agent_id: UUID of agent to get configuration information for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(await self._with_raw_response.get_agent_configuration(agent_id, request_options=request_options))

    async def register_agent(
        self,
        *,
        body: AgentRequest | AgentRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RegisterAgentResponse:
        """For use by AWS Ground Station Agent and shouldn't be called directly. Registers a new agent with AWS Ground
        Station.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(await self._with_raw_response.register_agent(body=body, request_options=request_options))

    async def update_agent_status(
        self,
        agent_id: str,
        *,
        body: AgentRequestUpdateAgentStatus | AgentRequestUpdateAgentStatusDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateAgentStatusResponse:
        """For use by AWS Ground Station Agent and shouldn't be called directly. Update the status of the agent.

        Args:
            agent_id: UUID of agent to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_agent_status(agent_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncAgentWithRawResponse:
        return self._with_raw_response


class AgentWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_agent_configuration(
        self, agent_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetAgentConfigurationResponse, GetAgentConfigurationErrorBody]:
        """For use by AWS Ground Station Agent and shouldn't be called directly. Gets the latest configuration
        information for a registered agent.

        Args:
            agent_id: UUID of agent to get configuration information for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/agent/{agentId}/configuration"),
            path_params=[param[str]("agentId", agent_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAgentConfigurationResponse],
            error_mapper=get_agent_configuration_error_mapper,
            request_options=request_options,
        )

    def register_agent(
        self,
        *,
        body: AgentRequest | AgentRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterAgentResponse, RegisterAgentErrorBody]:
        """For use by AWS Ground Station Agent and shouldn't be called directly. Registers a new agent with AWS Ground
        Station.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/agent"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AgentRequest | AgentRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RegisterAgentResponse],
            error_mapper=register_agent_error_mapper,
            request_options=request_options,
        )

    def update_agent_status(
        self,
        agent_id: str,
        *,
        body: AgentRequestUpdateAgentStatus | AgentRequestUpdateAgentStatusDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAgentStatusResponse, UpdateAgentStatusErrorBody]:
        """For use by AWS Ground Station Agent and shouldn't be called directly. Update the status of the agent.

        Args:
            agent_id: UUID of agent to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/agent/{agentId}"),
            path_params=[param[str]("agentId", agent_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AgentRequestUpdateAgentStatus | AgentRequestUpdateAgentStatusDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateAgentStatusResponse],
            error_mapper=update_agent_status_error_mapper,
            request_options=request_options,
        )


class AsyncAgentWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_agent_configuration(
        self, agent_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetAgentConfigurationResponse, GetAgentConfigurationErrorBody]:
        """For use by AWS Ground Station Agent and shouldn't be called directly. Gets the latest configuration
        information for a registered agent.

        Args:
            agent_id: UUID of agent to get configuration information for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/agent/{agentId}/configuration"),
            path_params=[param[str]("agentId", agent_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAgentConfigurationResponse],
            error_mapper=get_agent_configuration_error_mapper,
            request_options=request_options,
        )

    async def register_agent(
        self,
        *,
        body: AgentRequest | AgentRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterAgentResponse, RegisterAgentErrorBody]:
        """For use by AWS Ground Station Agent and shouldn't be called directly. Registers a new agent with AWS Ground
        Station.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/agent"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AgentRequest | AgentRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RegisterAgentResponse],
            error_mapper=register_agent_error_mapper,
            request_options=request_options,
        )

    async def update_agent_status(
        self,
        agent_id: str,
        *,
        body: AgentRequestUpdateAgentStatus | AgentRequestUpdateAgentStatusDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAgentStatusResponse, UpdateAgentStatusErrorBody]:
        """For use by AWS Ground Station Agent and shouldn't be called directly. Update the status of the agent.

        Args:
            agent_id: UUID of agent to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/agent/{agentId}"),
            path_params=[param[str]("agentId", agent_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AgentRequestUpdateAgentStatus | AgentRequestUpdateAgentStatusDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateAgentStatusResponse],
            error_mapper=update_agent_status_error_mapper,
            request_options=request_options,
        )
