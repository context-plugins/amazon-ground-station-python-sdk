<!-- Generated file — do not edit; regenerated with the SDK. -->

# Satellite — operations

Accessor: `client.satellite` · Source: `amazon_ground_station/apis/satellite.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.satellite.get_satellite

- **Route**: `GET /satellite/{satelliteId}`
- **Auth**: `sigv4`
- **Signature**: `def get_satellite(satellite_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `satellite_id`
- **Params**: `satellite_id` — path `satelliteId`
- **Returns (parsed)**: `GetSatelliteResponse`
- **Returns (raw)**: `ApiResult[GetSatelliteResponse, GetSatelliteErrorBody]`
- **Error**: `GetSatelliteErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [431] · `ResourceNotFoundException` [434] · `DependencyException` [531] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSatelliteResponse` | `amazon_ground_station/models/get_satellite_response.py` |
| `GetSatelliteErrorBody` | `amazon_ground_station/errors/get_satellite_error.py` |
| `InvalidParameterException` | `amazon_ground_station/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_ground_station/models/resource_not_found_exception.py` |
| `DependencyException` | `amazon_ground_station/models/dependency_exception.py` |

### client.satellite.list_satellites

- **Route**: `GET /satellite`
- **Auth**: `sigv4`
- **Signature**: `def list_satellites(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListSatellitesResponse`
- **Returns (raw)**: `ApiResult[ListSatellitesResponse, ListSatellitesErrorBody]`
- **Error**: `ListSatellitesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [431] · `ResourceNotFoundException` [434] · `DependencyException` [531] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListSatellitesResponse` | `amazon_ground_station/models/list_satellites_response.py` |
| `ListSatellitesErrorBody` | `amazon_ground_station/errors/list_satellites_error.py` |
| `InvalidParameterException` | `amazon_ground_station/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_ground_station/models/resource_not_found_exception.py` |
| `DependencyException` | `amazon_ground_station/models/dependency_exception.py` |

