<!-- Generated file — do not edit; regenerated with the SDK. -->

# Groundstation — operations

Accessor: `client.groundstation` · Source: `amazon_ground_station/apis/groundstation.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.groundstation.list_ground_stations

- **Route**: `GET /groundstation`
- **Auth**: `sigv4`
- **Signature**: `def list_ground_stations(*, satellite_id: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `satellite_id` — query `satelliteId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListGroundStationsResponse`
- **Returns (raw)**: `ApiResult[ListGroundStationsResponse, ListGroundStationsErrorBody]`
- **Error**: `ListGroundStationsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [431] · `ResourceNotFoundException` [434] · `DependencyException` [531] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListGroundStationsResponse` | `amazon_ground_station/models/list_ground_stations_response.py` |
| `ListGroundStationsErrorBody` | `amazon_ground_station/errors/list_ground_stations_error.py` |
| `InvalidParameterException` | `amazon_ground_station/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_ground_station/models/resource_not_found_exception.py` |
| `DependencyException` | `amazon_ground_station/models/dependency_exception.py` |

