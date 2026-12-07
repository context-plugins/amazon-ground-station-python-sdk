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
from ..errors.describe_contact_version_error import (
    DescribeContactVersionErrorBody,
    describe_contact_version_error_mapper,
)
from ..errors.list_contact_versions_error import ListContactVersionsErrorBody, list_contact_versions_error_mapper
from ..errors.update_contact_error import UpdateContactErrorBody, update_contact_error_mapper
from ..models.contact_versions_request import ContactVersionsRequest, ContactVersionsRequestDict
from ..models.describe_contact_version_response import DescribeContactVersionResponse
from ..models.list_contact_versions_response import ListContactVersionsResponse
from ..models.update_contact_response import UpdateContactResponse
from ..server.server import Server


class Versions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = VersionsWithRawResponse(client, server, auth)

    def describe_contact_version(
        self, contact_id: str, version_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeContactVersionResponse:
        """Describes a specific version of a contact.

        Args:
            contact_id: UUID of a contact.
            version_id: Version ID of a contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_contact_version(contact_id, version_id, request_options=request_options)
        )

    def list_contact_versions(
        self,
        contact_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListContactVersionsResponse:
        """Returns a list of versions for a specified contact.

        Args:
            contact_id: UUID of a contact.
            max_results: Maximum number of contact versions returned.
            next_token: Next token returned in the request of a previous ListContactVersions call. Used to get the next
                page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(
            self._with_raw_response.list_contact_versions(
                contact_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_contact(
        self,
        contact_id: str,
        *,
        body: ContactVersionsRequest | ContactVersionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateContactResponse:
        """Updates a specific contact.

        Args:
            contact_id: UUID of a contact.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceLimitExceededException
                ResourceNotFoundException ``error`` is ``ResourceLimitExceededException | InvalidParameterException |
                ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(self._with_raw_response.update_contact(contact_id, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> VersionsWithRawResponse:
        return self._with_raw_response


class AsyncVersions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncVersionsWithRawResponse(client, server, auth)

    async def describe_contact_version(
        self, contact_id: str, version_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeContactVersionResponse:
        """Describes a specific version of a contact.

        Args:
            contact_id: UUID of a contact.
            version_id: Version ID of a contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_contact_version(
                contact_id, version_id, request_options=request_options
            ),
        )

    async def list_contact_versions(
        self,
        contact_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListContactVersionsResponse:
        """Returns a list of versions for a specified contact.

        Args:
            contact_id: UUID of a contact.
            max_results: Maximum number of contact versions returned.
            next_token: Next token returned in the request of a previous ListContactVersions call. Used to get the next
                page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_contact_versions(
                contact_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_contact(
        self,
        contact_id: str,
        *,
        body: ContactVersionsRequest | ContactVersionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateContactResponse:
        """Updates a specific contact.

        Args:
            contact_id: UUID of a contact.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceLimitExceededException
                ResourceNotFoundException ``error`` is ``ResourceLimitExceededException | InvalidParameterException |
                ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_contact(contact_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncVersionsWithRawResponse:
        return self._with_raw_response


class VersionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_contact_version(
        self, contact_id: str, version_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeContactVersionResponse, DescribeContactVersionErrorBody]:
        """Describes a specific version of a contact.

        Args:
            contact_id: UUID of a contact.
            version_id: Version ID of a contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contact/{contactId}/versions/{versionId}"),
            path_params=[param[str]("contactId", contact_id), param[int]("versionId", version_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeContactVersionResponse],
            error_mapper=describe_contact_version_error_mapper,
            request_options=request_options,
        )

    def list_contact_versions(
        self,
        contact_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListContactVersionsResponse, ListContactVersionsErrorBody]:
        """Returns a list of versions for a specified contact.

        Args:
            contact_id: UUID of a contact.
            max_results: Maximum number of contact versions returned.
            next_token: Next token returned in the request of a previous ListContactVersions call. Used to get the next
                page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contact/{contactId}/versions"),
            path_params=[param[str]("contactId", contact_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListContactVersionsResponse],
            error_mapper=list_contact_versions_error_mapper,
            request_options=request_options,
        )

    def update_contact(
        self,
        contact_id: str,
        *,
        body: ContactVersionsRequest | ContactVersionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateContactResponse, UpdateContactErrorBody]:
        """Updates a specific contact.

        Args:
            contact_id: UUID of a contact.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/{contactId}/versions"),
            path_params=[param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactVersionsRequest | ContactVersionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateContactResponse],
            error_mapper=update_contact_error_mapper,
            request_options=request_options,
        )


class AsyncVersionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_contact_version(
        self, contact_id: str, version_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeContactVersionResponse, DescribeContactVersionErrorBody]:
        """Describes a specific version of a contact.

        Args:
            contact_id: UUID of a contact.
            version_id: Version ID of a contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contact/{contactId}/versions/{versionId}"),
            path_params=[param[str]("contactId", contact_id), param[int]("versionId", version_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeContactVersionResponse],
            error_mapper=describe_contact_version_error_mapper,
            request_options=request_options,
        )

    async def list_contact_versions(
        self,
        contact_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListContactVersionsResponse, ListContactVersionsErrorBody]:
        """Returns a list of versions for a specified contact.

        Args:
            contact_id: UUID of a contact.
            max_results: Maximum number of contact versions returned.
            next_token: Next token returned in the request of a previous ListContactVersions call. Used to get the next
                page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contact/{contactId}/versions"),
            path_params=[param[str]("contactId", contact_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListContactVersionsResponse],
            error_mapper=list_contact_versions_error_mapper,
            request_options=request_options,
        )

    async def update_contact(
        self,
        contact_id: str,
        *,
        body: ContactVersionsRequest | ContactVersionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateContactResponse, UpdateContactErrorBody]:
        """Updates a specific contact.

        Args:
            contact_id: UUID of a contact.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/{contactId}/versions"),
            path_params=[param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactVersionsRequest | ContactVersionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateContactResponse],
            error_mapper=update_contact_error_mapper,
            request_options=request_options,
        )
