<!-- Generated file — do not edit; regenerated with the SDK. -->

# Ephemeris — operations

Accessor: `client.ephemeris` · Source: `amazon_ground_station/apis/ephemeris.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.ephemeris.create_ephemeris

- **Route**: `POST /ephemeris`
- **Auth**: `sigv4`
- **Signature**: `def create_ephemeris(*, body: EphemerisRequest | EphemerisRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `EphemerisIdResponse`
- **Returns (raw)**: `ApiResult[EphemerisIdResponse, CreateEphemerisErrorBody]`
- **Error**: `CreateEphemerisErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [431] · `ResourceNotFoundException` [434] · `DependencyException` [531] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EphemerisRequest` | `amazon_ground_station/models/ephemeris_request.py` |
| `EphemerisRequestDict` | `amazon_ground_station/models/ephemeris_request.py` |
| `EphemerisIdResponse` | `amazon_ground_station/models/ephemeris_id_response.py` |
| `CreateEphemerisErrorBody` | `amazon_ground_station/errors/create_ephemeris_error.py` |
| `InvalidParameterException` | `amazon_ground_station/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_ground_station/models/resource_not_found_exception.py` |
| `DependencyException` | `amazon_ground_station/models/dependency_exception.py` |

### client.ephemeris.delete_ephemeris

- **Route**: `DELETE /ephemeris/{ephemerisId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_ephemeris(ephemeris_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `ephemeris_id`
- **Params**: `ephemeris_id` — path `ephemerisId`
- **Returns (parsed)**: `EphemerisIdResponse`
- **Returns (raw)**: `ApiResult[EphemerisIdResponse, DeleteEphemerisErrorBody]`
- **Error**: `DeleteEphemerisErrorBody` — **Case A (typed)**
- **Error arms**: `ResourceInUseException` [409] · `InvalidParameterException` [431] · `ResourceNotFoundException` [434] · `DependencyException` [531] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EphemerisIdResponse` | `amazon_ground_station/models/ephemeris_id_response.py` |
| `DeleteEphemerisErrorBody` | `amazon_ground_station/errors/delete_ephemeris_error.py` |
| `ResourceInUseException` | `amazon_ground_station/models/resource_in_use_exception.py` |
| `InvalidParameterException` | `amazon_ground_station/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_ground_station/models/resource_not_found_exception.py` |
| `DependencyException` | `amazon_ground_station/models/dependency_exception.py` |

### client.ephemeris.describe_ephemeris

- **Route**: `GET /ephemeris/{ephemerisId}`
- **Auth**: `sigv4`
- **Signature**: `def describe_ephemeris(ephemeris_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `ephemeris_id`
- **Params**: `ephemeris_id` — path `ephemerisId`
- **Returns (parsed)**: `DescribeEphemerisResponse`
- **Returns (raw)**: `ApiResult[DescribeEphemerisResponse, DescribeEphemerisErrorBody]`
- **Error**: `DescribeEphemerisErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [431] · `ResourceNotFoundException` [434] · `DependencyException` [531] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeEphemerisResponse` | `amazon_ground_station/models/describe_ephemeris_response.py` |
| `DescribeEphemerisErrorBody` | `amazon_ground_station/errors/describe_ephemeris_error.py` |
| `InvalidParameterException` | `amazon_ground_station/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_ground_station/models/resource_not_found_exception.py` |
| `DependencyException` | `amazon_ground_station/models/dependency_exception.py` |

### client.ephemeris.update_ephemeris

- **Route**: `PUT /ephemeris/{ephemerisId}`
- **Auth**: `sigv4`
- **Signature**: `def update_ephemeris(ephemeris_id: str, *, body: EphemerisRequestUpdateEphemeris | EphemerisRequestUpdateEphemerisDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `ephemeris_id`
- **Params**: `ephemeris_id` — path `ephemerisId` · `body` — JSON body
- **Returns (parsed)**: `EphemerisIdResponse`
- **Returns (raw)**: `ApiResult[EphemerisIdResponse, UpdateEphemerisErrorBody]`
- **Error**: `UpdateEphemerisErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [431] · `ResourceNotFoundException` [434] · `DependencyException` [531] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EphemerisRequestUpdateEphemeris` | `amazon_ground_station/models/ephemeris_request_update_ephemeris.py` |
| `EphemerisRequestUpdateEphemerisDict` | `amazon_ground_station/models/ephemeris_request_update_ephemeris.py` |
| `EphemerisIdResponse` | `amazon_ground_station/models/ephemeris_id_response.py` |
| `UpdateEphemerisErrorBody` | `amazon_ground_station/errors/update_ephemeris_error.py` |
| `InvalidParameterException` | `amazon_ground_station/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_ground_station/models/resource_not_found_exception.py` |
| `DependencyException` | `amazon_ground_station/models/dependency_exception.py` |

