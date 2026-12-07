<!-- Generated file — do not edit; regenerated with the SDK. -->

# Versions — operations

Accessor: `client.versions` · Source: `amazon_ground_station/apis/versions.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.versions.describe_contact_version

- **Route**: `GET /contact/{contactId}/versions/{versionId}`
- **Auth**: `sigv4`
- **Signature**: `def describe_contact_version(contact_id: str, version_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `contact_id`, `version_id`
- **Params**: `contact_id` — path `contactId` · `version_id` — path `versionId`
- **Returns (parsed)**: `DescribeContactVersionResponse`
- **Returns (raw)**: `ApiResult[DescribeContactVersionResponse, DescribeContactVersionErrorBody]`
- **Error**: `DescribeContactVersionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [431] · `ResourceNotFoundException` [434] · `DependencyException` [531] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeContactVersionResponse` | `amazon_ground_station/models/describe_contact_version_response.py` |
| `DescribeContactVersionErrorBody` | `amazon_ground_station/errors/describe_contact_version_error.py` |
| `InvalidParameterException` | `amazon_ground_station/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_ground_station/models/resource_not_found_exception.py` |
| `DependencyException` | `amazon_ground_station/models/dependency_exception.py` |

### client.versions.list_contact_versions

- **Route**: `GET /contact/{contactId}/versions`
- **Auth**: `sigv4`
- **Signature**: `def list_contact_versions(contact_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `contact_id`
- **Params**: `contact_id` — path `contactId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListContactVersionsResponse`
- **Returns (raw)**: `ApiResult[ListContactVersionsResponse, ListContactVersionsErrorBody]`
- **Error**: `ListContactVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [431] · `ResourceNotFoundException` [434] · `DependencyException` [531] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListContactVersionsResponse` | `amazon_ground_station/models/list_contact_versions_response.py` |
| `ListContactVersionsErrorBody` | `amazon_ground_station/errors/list_contact_versions_error.py` |
| `InvalidParameterException` | `amazon_ground_station/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_ground_station/models/resource_not_found_exception.py` |
| `DependencyException` | `amazon_ground_station/models/dependency_exception.py` |

### client.versions.update_contact

- **Route**: `POST /contact/{contactId}/versions`
- **Auth**: `sigv4`
- **Signature**: `def update_contact(contact_id: str, *, body: ContactVersionsRequest | ContactVersionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `contact_id`
- **Params**: `contact_id` — path `contactId` · `body` — JSON body
- **Returns (parsed)**: `UpdateContactResponse`
- **Returns (raw)**: `ApiResult[UpdateContactResponse, UpdateContactErrorBody]`
- **Error**: `UpdateContactErrorBody` — **Case A (typed)**
- **Error arms**: `ResourceLimitExceededException` [429] · `InvalidParameterException` [431] · `ResourceNotFoundException` [434] · `DependencyException` [531] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactVersionsRequest` | `amazon_ground_station/models/contact_versions_request.py` |
| `ContactVersionsRequestDict` | `amazon_ground_station/models/contact_versions_request.py` |
| `UpdateContactResponse` | `amazon_ground_station/models/update_contact_response.py` |
| `UpdateContactErrorBody` | `amazon_ground_station/errors/update_contact_error.py` |
| `ResourceLimitExceededException` | `amazon_ground_station/models/resource_limit_exceeded_exception.py` |
| `InvalidParameterException` | `amazon_ground_station/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_ground_station/models/resource_not_found_exception.py` |
| `DependencyException` | `amazon_ground_station/models/dependency_exception.py` |

