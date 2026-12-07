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
from ..errors.list_contacts2_error import ListContacts2ErrorBody, list_contacts2_error_mapper
from ..models.contacts_request import ContactsRequest, ContactsRequestDict
from ..models.list_contacts_response import ListContactsResponse
from ..server.server import Server


class Contacts:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ContactsWithRawResponse(client, server, auth)

    def list_contacts2(
        self,
        *,
        body: ContactsRequest | ContactsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListContactsResponse:
        """Returns a list of contacts. If statusList contains AVAILABLE, the request must include groundStation,
        missionprofileArn, and satelliteArn.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(self._with_raw_response.list_contacts2(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ContactsWithRawResponse:
        return self._with_raw_response


class AsyncContacts:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncContactsWithRawResponse(client, server, auth)

    async def list_contacts2(
        self,
        *,
        body: ContactsRequest | ContactsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListContactsResponse:
        """Returns a list of contacts. If statusList contains AVAILABLE, the request must include groundStation,
        missionprofileArn, and satelliteArn.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(await self._with_raw_response.list_contacts2(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncContactsWithRawResponse:
        return self._with_raw_response


class ContactsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_contacts2(
        self,
        *,
        body: ContactsRequest | ContactsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListContactsResponse, ListContacts2ErrorBody]:
        """Returns a list of contacts. If statusList contains AVAILABLE, the request must include groundStation,
        missionprofileArn, and satelliteArn.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contacts"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactsRequest | ContactsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListContactsResponse],
            error_mapper=list_contacts2_error_mapper,
            request_options=request_options,
        )


class AsyncContactsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_contacts2(
        self,
        *,
        body: ContactsRequest | ContactsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListContactsResponse, ListContacts2ErrorBody]:
        """Returns a list of contacts. If statusList contains AVAILABLE, the request must include groundStation,
        missionprofileArn, and satelliteArn.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contacts"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactsRequest | ContactsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListContactsResponse],
            error_mapper=list_contacts2_error_mapper,
            request_options=request_options,
        )
