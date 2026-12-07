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
from ..errors.cancel_contact_error import CancelContactErrorBody, cancel_contact_error_mapper
from ..errors.describe_contact_error import DescribeContactErrorBody, describe_contact_error_mapper
from ..errors.list_contacts_error import ListContactsErrorBody, list_contacts_error_mapper
from ..errors.reserve_contact_error import ReserveContactErrorBody, reserve_contact_error_mapper
from ..models.contact_id_response import ContactIdResponse
from ..models.contact_request import ContactRequest, ContactRequestDict
from ..models.contacts_request import ContactsRequest, ContactsRequestDict
from ..models.describe_contact_response import DescribeContactResponse
from ..models.list_contacts_response import ListContactsResponse
from ..server.server import Server


class Contact:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ContactWithRawResponse(client, server, auth)

    def cancel_contact(
        self, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ContactIdResponse:
        """Cancels or stops a contact with a specified contact ID based on its position in the contact lifecycle. For
        contacts that: Have yet to start, the contact will be cancelled. Have started but have yet to finish, the
        contact will be stopped.

        Args:
            contact_id: UUID of a contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(self._with_raw_response.cancel_contact(contact_id, request_options=request_options))

    def describe_contact(
        self, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeContactResponse:
        """Describes an existing contact.

        Args:
            contact_id: UUID of a contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(self._with_raw_response.describe_contact(contact_id, request_options=request_options))

    def list_contacts(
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
        return unwrap(self._with_raw_response.list_contacts(body=body, request_options=request_options))

    def reserve_contact(
        self,
        *,
        body: ContactRequest | ContactRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ContactIdResponse:
        """Reserves a contact using specified parameters.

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
        return unwrap(self._with_raw_response.reserve_contact(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ContactWithRawResponse:
        return self._with_raw_response


class AsyncContact:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncContactWithRawResponse(client, server, auth)

    async def cancel_contact(
        self, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ContactIdResponse:
        """Cancels or stops a contact with a specified contact ID based on its position in the contact lifecycle. For
        contacts that: Have yet to start, the contact will be cancelled. Have started but have yet to finish, the
        contact will be stopped.

        Args:
            contact_id: UUID of a contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(await self._with_raw_response.cancel_contact(contact_id, request_options=request_options))

    async def describe_contact(
        self, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeContactResponse:
        """Describes an existing contact.

        Args:
            contact_id: UUID of a contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyException InvalidParameterException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DependencyException | RawError``."""
        return unwrap(await self._with_raw_response.describe_contact(contact_id, request_options=request_options))

    async def list_contacts(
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
        return unwrap(await self._with_raw_response.list_contacts(body=body, request_options=request_options))

    async def reserve_contact(
        self,
        *,
        body: ContactRequest | ContactRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ContactIdResponse:
        """Reserves a contact using specified parameters.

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
        return unwrap(await self._with_raw_response.reserve_contact(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncContactWithRawResponse:
        return self._with_raw_response


class ContactWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_contact(
        self, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ContactIdResponse, CancelContactErrorBody]:
        """Cancels or stops a contact with a specified contact ID based on its position in the contact lifecycle. For
        contacts that: Have yet to start, the contact will be cancelled. Have started but have yet to finish, the
        contact will be stopped.

        Args:
            contact_id: UUID of a contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/contact/{contactId}"),
            path_params=[param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ContactIdResponse],
            error_mapper=cancel_contact_error_mapper,
            request_options=request_options,
        )

    def describe_contact(
        self, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeContactResponse, DescribeContactErrorBody]:
        """Describes an existing contact.

        Args:
            contact_id: UUID of a contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contact/{contactId}"),
            path_params=[param[str]("contactId", contact_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeContactResponse],
            error_mapper=describe_contact_error_mapper,
            request_options=request_options,
        )

    def list_contacts(
        self,
        *,
        body: ContactsRequest | ContactsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListContactsResponse, ListContactsErrorBody]:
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
            error_mapper=list_contacts_error_mapper,
            request_options=request_options,
        )

    def reserve_contact(
        self,
        *,
        body: ContactRequest | ContactRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ContactIdResponse, ReserveContactErrorBody]:
        """Reserves a contact using specified parameters.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactRequest | ContactRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ContactIdResponse],
            error_mapper=reserve_contact_error_mapper,
            request_options=request_options,
        )


class AsyncContactWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_contact(
        self, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ContactIdResponse, CancelContactErrorBody]:
        """Cancels or stops a contact with a specified contact ID based on its position in the contact lifecycle. For
        contacts that: Have yet to start, the contact will be cancelled. Have started but have yet to finish, the
        contact will be stopped.

        Args:
            contact_id: UUID of a contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/contact/{contactId}"),
            path_params=[param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ContactIdResponse],
            error_mapper=cancel_contact_error_mapper,
            request_options=request_options,
        )

    async def describe_contact(
        self, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeContactResponse, DescribeContactErrorBody]:
        """Describes an existing contact.

        Args:
            contact_id: UUID of a contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contact/{contactId}"),
            path_params=[param[str]("contactId", contact_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeContactResponse],
            error_mapper=describe_contact_error_mapper,
            request_options=request_options,
        )

    async def list_contacts(
        self,
        *,
        body: ContactsRequest | ContactsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListContactsResponse, ListContactsErrorBody]:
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
            error_mapper=list_contacts_error_mapper,
            request_options=request_options,
        )

    async def reserve_contact(
        self,
        *,
        body: ContactRequest | ContactRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ContactIdResponse, ReserveContactErrorBody]:
        """Reserves a contact using specified parameters.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactRequest | ContactRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ContactIdResponse],
            error_mapper=reserve_contact_error_mapper,
            request_options=request_options,
        )
