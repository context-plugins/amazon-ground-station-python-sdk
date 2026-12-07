<!-- Generated file — do not edit; regenerated with the SDK. -->

# Contacts — operations

Accessor: `client.contacts` · Source: `amazon_ground_station/apis/contacts.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.contacts.list_contacts2

- **Route**: `POST /contacts`
- **Auth**: `sigv4`
- **Signature**: `def list_contacts2(*, body: ContactsRequest | ContactsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListContactsResponse`
- **Returns (raw)**: `ApiResult[ListContactsResponse, ListContacts2ErrorBody]`
- **Error**: `ListContacts2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [431] · `ResourceNotFoundException` [434] · `DependencyException` [531] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactsRequest` | `amazon_ground_station/models/contacts_request.py` |
| `ContactsRequestDict` | `amazon_ground_station/models/contacts_request.py` |
| `ListContactsResponse` | `amazon_ground_station/models/list_contacts_response.py` |
| `ListContacts2ErrorBody` | `amazon_ground_station/errors/list_contacts2_error.py` |
| `InvalidParameterException` | `amazon_ground_station/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_ground_station/models/resource_not_found_exception.py` |
| `DependencyException` | `amazon_ground_station/models/dependency_exception.py` |

