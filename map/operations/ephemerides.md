<!-- Generated file — do not edit; regenerated with the SDK. -->

# Ephemerides — operations

Accessor: `client.ephemerides` · Source: `amazon_ground_station/apis/ephemerides.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.ephemerides.list_ephemerides

- **Route**: `POST /ephemerides`
- **Auth**: `sigv4`
- **Signature**: `def list_ephemerides(*, max_results: int | None = None, next_token: str | None = None, body: EphemeridesRequest | EphemeridesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken` · `body` — JSON body
- **Returns (parsed)**: `ListEphemeridesResponse`
- **Returns (raw)**: `ApiResult[ListEphemeridesResponse, ListEphemeridesErrorBody]`
- **Error**: `ListEphemeridesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [431] · `ResourceNotFoundException` [434] · `DependencyException` [531] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EphemeridesRequest` | `amazon_ground_station/models/ephemerides_request.py` |
| `EphemeridesRequestDict` | `amazon_ground_station/models/ephemerides_request.py` |
| `ListEphemeridesResponse` | `amazon_ground_station/models/list_ephemerides_response.py` |
| `ListEphemeridesErrorBody` | `amazon_ground_station/errors/list_ephemerides_error.py` |
| `InvalidParameterException` | `amazon_ground_station/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_ground_station/models/resource_not_found_exception.py` |
| `DependencyException` | `amazon_ground_station/models/dependency_exception.py` |

