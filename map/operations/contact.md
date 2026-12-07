<!-- Generated file — do not edit; regenerated with the SDK. -->

# Contact — operations

Accessor: `client.contact` · Source: `amazon_ground_station/apis/contact.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.contact.cancel_contact

- **Route**: `DELETE /contact/{contactId}`
- **Auth**: `sigv4`
- **Signature**: `def cancel_contact(contact_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `contact_id`
- **Params**: `contact_id` — path `contactId`
- **Returns (parsed)**: `ContactIdResponse`
- **Returns (raw)**: `ApiResult[ContactIdResponse, CancelContactErrorBody]`
- **Error**: `CancelContactErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [431] · `ResourceNotFoundException` [434] · `DependencyException` [531] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactIdResponse` | `amazon_ground_station/models/contact_id_response.py` |
| `CancelContactErrorBody` | `amazon_ground_station/errors/cancel_contact_error.py` |
| `InvalidParameterException` | `amazon_ground_station/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_ground_station/models/resource_not_found_exception.py` |
| `DependencyException` | `amazon_ground_station/models/dependency_exception.py` |

### client.contact.describe_contact

- **Route**: `GET /contact/{contactId}`
- **Auth**: `sigv4`
- **Signature**: `def describe_contact(contact_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `contact_id`
- **Params**: `contact_id` — path `contactId`
- **Returns (parsed)**: `DescribeContactResponse`
- **Returns (raw)**: `ApiResult[DescribeContactResponse, DescribeContactErrorBody]`
- **Error**: `DescribeContactErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [431] · `ResourceNotFoundException` [434] · `DependencyException` [531] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeContactResponse` | `amazon_ground_station/models/describe_contact_response.py` |
| `DescribeContactErrorBody` | `amazon_ground_station/errors/describe_contact_error.py` |
| `InvalidParameterException` | `amazon_ground_station/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_ground_station/models/resource_not_found_exception.py` |
| `DependencyException` | `amazon_ground_station/models/dependency_exception.py` |

### client.contact.list_contacts

- **Route**: `POST /contacts`
- **Auth**: `sigv4`
- **Signature**: `def list_contacts(*, body: ContactsRequest | ContactsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListContactsResponse`
- **Returns (raw)**: `ApiResult[ListContactsResponse, ListContactsErrorBody]`
- **Error**: `ListContactsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [431] · `ResourceNotFoundException` [434] · `DependencyException` [531] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactsRequest` | `amazon_ground_station/models/contacts_request.py` |
| `ContactsRequestDict` | `amazon_ground_station/models/contacts_request.py` |
| `ListContactsResponse` | `amazon_ground_station/models/list_contacts_response.py` |
| `ListContactsErrorBody` | `amazon_ground_station/errors/list_contacts_error.py` |
| `InvalidParameterException` | `amazon_ground_station/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_ground_station/models/resource_not_found_exception.py` |
| `DependencyException` | `amazon_ground_station/models/dependency_exception.py` |

### client.contact.reserve_contact

- **Route**: `POST /contact`
- **Auth**: `sigv4`
- **Signature**: `def reserve_contact(*, body: ContactRequest | ContactRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ContactIdResponse`
- **Returns (raw)**: `ApiResult[ContactIdResponse, ReserveContactErrorBody]`
- **Error**: `ReserveContactErrorBody` — **Case A (typed)**
- **Error arms**: `ResourceLimitExceededException` [429] · `InvalidParameterException` [431] · `ResourceNotFoundException` [434] · `DependencyException` [531] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactRequest` | `amazon_ground_station/models/contact_request.py` |
| `ContactRequestDict` | `amazon_ground_station/models/contact_request.py` |
| `ContactIdResponse` | `amazon_ground_station/models/contact_id_response.py` |
| `ReserveContactErrorBody` | `amazon_ground_station/errors/reserve_contact_error.py` |
| `ResourceLimitExceededException` | `amazon_ground_station/models/resource_limit_exceeded_exception.py` |
| `InvalidParameterException` | `amazon_ground_station/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_ground_station/models/resource_not_found_exception.py` |
| `DependencyException` | `amazon_ground_station/models/dependency_exception.py` |

