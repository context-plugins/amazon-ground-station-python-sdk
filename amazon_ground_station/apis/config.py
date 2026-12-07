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
from ..errors.create_config_error import CreateConfigErrorBody, create_config_error_mapper
from ..errors.delete_config_error import DeleteConfigErrorBody, delete_config_error_mapper
from ..errors.get_config_error import GetConfigErrorBody, get_config_error_mapper
from ..errors.list_configs_error import ListConfigsErrorBody, list_configs_error_mapper
from ..errors.update_config_error import UpdateConfigErrorBody, update_config_error_mapper
from ..models.config_id_response import ConfigIdResponse
from ..models.config_request import ConfigRequest, ConfigRequestDict
from ..models.config_request_update_config import ConfigRequestUpdateConfig, ConfigRequestUpdateConfigDict
from ..models.enums.config_type_variant_fzpmzj import ConfigTypeVariantFzpmzjOrStr
from ..models.get_config_response import GetConfigResponse
from ..models.list_configs_response import ListConfigsResponse
from ..server.server import Server


class Config:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ConfigWithRawResponse(client, server, auth)

    def create_config(
        self,
        *,
        body: ConfigRequest | ConfigRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ConfigIdResponse:
        """Creates a Config with the specified configData parameters. Only one type of configData can be specified.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceLimitExceededException
                ResourceNotFoundException ``error`` is ``ResourceLimitExceededException | InvalidParameterException |
                ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(self._with_raw_response.create_config(body=body, request_options=request_options))

    def delete_config(
        self,
        config_id: str,
        config_type: ConfigTypeVariantFzpmzjOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ConfigIdResponse:
        """Deletes a Config.

        Args:
            config_id: UUID of a Config.
            config_type: Type of a Config.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(self._with_raw_response.delete_config(config_id, config_type, request_options=request_options))

    def get_config(
        self,
        config_id: str,
        config_type: ConfigTypeVariantFzpmzjOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetConfigResponse:
        """Returns Config information. Only one Config response can be returned.

        Args:
            config_id: UUID of a Config.
            config_type: Type of a Config.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(self._with_raw_response.get_config(config_id, config_type, request_options=request_options))

    def list_configs(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListConfigsResponse:
        """Returns a list of Config objects.

        Args:
            max_results: Maximum number of Configs returned.
            next_token: Next token returned in the request of a previous ListConfigs call. Used to get the next page of
                results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(
            self._with_raw_response.list_configs(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_config(
        self,
        config_id: str,
        config_type: ConfigTypeVariantFzpmzjOrStr,
        *,
        body: ConfigRequestUpdateConfig | ConfigRequestUpdateConfigDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ConfigIdResponse:
        """Updates the Config used when scheduling contacts. Updating a Config will not update the execution parameters
        for existing future contacts scheduled with this Config.

        Args:
            config_id: UUID of a Config.
            config_type: Type of a Config.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(
            self._with_raw_response.update_config(config_id, config_type, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ConfigWithRawResponse:
        return self._with_raw_response


class AsyncConfig:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncConfigWithRawResponse(client, server, auth)

    async def create_config(
        self,
        *,
        body: ConfigRequest | ConfigRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ConfigIdResponse:
        """Creates a Config with the specified configData parameters. Only one type of configData can be specified.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceLimitExceededException
                ResourceNotFoundException ``error`` is ``ResourceLimitExceededException | InvalidParameterException |
                ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(await self._with_raw_response.create_config(body=body, request_options=request_options))

    async def delete_config(
        self,
        config_id: str,
        config_type: ConfigTypeVariantFzpmzjOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ConfigIdResponse:
        """Deletes a Config.

        Args:
            config_id: UUID of a Config.
            config_type: Type of a Config.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_config(config_id, config_type, request_options=request_options)
        )

    async def get_config(
        self,
        config_id: str,
        config_type: ConfigTypeVariantFzpmzjOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetConfigResponse:
        """Returns Config information. Only one Config response can be returned.

        Args:
            config_id: UUID of a Config.
            config_type: Type of a Config.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(await self._with_raw_response.get_config(config_id, config_type, request_options=request_options))

    async def list_configs(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListConfigsResponse:
        """Returns a list of Config objects.

        Args:
            max_results: Maximum number of Configs returned.
            next_token: Next token returned in the request of a previous ListConfigs call. Used to get the next page of
                results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_configs(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_config(
        self,
        config_id: str,
        config_type: ConfigTypeVariantFzpmzjOrStr,
        *,
        body: ConfigRequestUpdateConfig | ConfigRequestUpdateConfigDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ConfigIdResponse:
        """Updates the Config used when scheduling contacts. Updating a Config will not update the execution parameters
        for existing future contacts scheduled with this Config.

        Args:
            config_id: UUID of a Config.
            config_type: Type of a Config.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_config(
                config_id, config_type, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncConfigWithRawResponse:
        return self._with_raw_response


class ConfigWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_config(
        self,
        *,
        body: ConfigRequest | ConfigRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ConfigIdResponse, CreateConfigErrorBody]:
        """Creates a Config with the specified configData parameters. Only one type of configData can be specified.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/config"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ConfigRequest | ConfigRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ConfigIdResponse],
            error_mapper=create_config_error_mapper,
            request_options=request_options,
        )

    def delete_config(
        self,
        config_id: str,
        config_type: ConfigTypeVariantFzpmzjOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ConfigIdResponse, DeleteConfigErrorBody]:
        """Deletes a Config.

        Args:
            config_id: UUID of a Config.
            config_type: Type of a Config.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/config/{configType}/{configId}"),
            path_params=[
                param[str]("configId", config_id),
                param[ConfigTypeVariantFzpmzjOrStr]("configType", config_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ConfigIdResponse],
            error_mapper=delete_config_error_mapper,
            request_options=request_options,
        )

    def get_config(
        self,
        config_id: str,
        config_type: ConfigTypeVariantFzpmzjOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetConfigResponse, GetConfigErrorBody]:
        """Returns Config information. Only one Config response can be returned.

        Args:
            config_id: UUID of a Config.
            config_type: Type of a Config.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/config/{configType}/{configId}"),
            path_params=[
                param[str]("configId", config_id),
                param[ConfigTypeVariantFzpmzjOrStr]("configType", config_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetConfigResponse],
            error_mapper=get_config_error_mapper,
            request_options=request_options,
        )

    def list_configs(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListConfigsResponse, ListConfigsErrorBody]:
        """Returns a list of Config objects.

        Args:
            max_results: Maximum number of Configs returned.
            next_token: Next token returned in the request of a previous ListConfigs call. Used to get the next page of
                results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/config"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListConfigsResponse],
            error_mapper=list_configs_error_mapper,
            request_options=request_options,
        )

    def update_config(
        self,
        config_id: str,
        config_type: ConfigTypeVariantFzpmzjOrStr,
        *,
        body: ConfigRequestUpdateConfig | ConfigRequestUpdateConfigDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ConfigIdResponse, UpdateConfigErrorBody]:
        """Updates the Config used when scheduling contacts. Updating a Config will not update the execution parameters
        for existing future contacts scheduled with this Config.

        Args:
            config_id: UUID of a Config.
            config_type: Type of a Config.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/config/{configType}/{configId}"),
            path_params=[
                param[str]("configId", config_id),
                param[ConfigTypeVariantFzpmzjOrStr]("configType", config_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ConfigRequestUpdateConfig | ConfigRequestUpdateConfigDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ConfigIdResponse],
            error_mapper=update_config_error_mapper,
            request_options=request_options,
        )


class AsyncConfigWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_config(
        self,
        *,
        body: ConfigRequest | ConfigRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ConfigIdResponse, CreateConfigErrorBody]:
        """Creates a Config with the specified configData parameters. Only one type of configData can be specified.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/config"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ConfigRequest | ConfigRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ConfigIdResponse],
            error_mapper=create_config_error_mapper,
            request_options=request_options,
        )

    async def delete_config(
        self,
        config_id: str,
        config_type: ConfigTypeVariantFzpmzjOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ConfigIdResponse, DeleteConfigErrorBody]:
        """Deletes a Config.

        Args:
            config_id: UUID of a Config.
            config_type: Type of a Config.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/config/{configType}/{configId}"),
            path_params=[
                param[str]("configId", config_id),
                param[ConfigTypeVariantFzpmzjOrStr]("configType", config_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ConfigIdResponse],
            error_mapper=delete_config_error_mapper,
            request_options=request_options,
        )

    async def get_config(
        self,
        config_id: str,
        config_type: ConfigTypeVariantFzpmzjOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetConfigResponse, GetConfigErrorBody]:
        """Returns Config information. Only one Config response can be returned.

        Args:
            config_id: UUID of a Config.
            config_type: Type of a Config.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/config/{configType}/{configId}"),
            path_params=[
                param[str]("configId", config_id),
                param[ConfigTypeVariantFzpmzjOrStr]("configType", config_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetConfigResponse],
            error_mapper=get_config_error_mapper,
            request_options=request_options,
        )

    async def list_configs(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListConfigsResponse, ListConfigsErrorBody]:
        """Returns a list of Config objects.

        Args:
            max_results: Maximum number of Configs returned.
            next_token: Next token returned in the request of a previous ListConfigs call. Used to get the next page of
                results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/config"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListConfigsResponse],
            error_mapper=list_configs_error_mapper,
            request_options=request_options,
        )

    async def update_config(
        self,
        config_id: str,
        config_type: ConfigTypeVariantFzpmzjOrStr,
        *,
        body: ConfigRequestUpdateConfig | ConfigRequestUpdateConfigDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ConfigIdResponse, UpdateConfigErrorBody]:
        """Updates the Config used when scheduling contacts. Updating a Config will not update the execution parameters
        for existing future contacts scheduled with this Config.

        Args:
            config_id: UUID of a Config.
            config_type: Type of a Config.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/config/{configType}/{configId}"),
            path_params=[
                param[str]("configId", config_id),
                param[ConfigTypeVariantFzpmzjOrStr]("configType", config_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ConfigRequestUpdateConfig | ConfigRequestUpdateConfigDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ConfigIdResponse],
            error_mapper=update_config_error_mapper,
            request_options=request_options,
        )
