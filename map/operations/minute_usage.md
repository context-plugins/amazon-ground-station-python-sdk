<!-- Generated file — do not edit; regenerated with the SDK. -->

# MinuteUsage — operations

Accessor: `client.minute_usage` · Source: `amazon_ground_station/apis/minute_usage.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.minute_usage.get_minute_usage

- **Route**: `POST /minute-usage`
- **Auth**: `sigv4`
- **Signature**: `def get_minute_usage(*, body: MinuteUsageRequest | MinuteUsageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetMinuteUsageResponse`
- **Returns (raw)**: `ApiResult[GetMinuteUsageResponse, GetMinuteUsageErrorBody]`
- **Error**: `GetMinuteUsageErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [431] · `ResourceNotFoundException` [434] · `DependencyException` [531] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MinuteUsageRequest` | `amazon_ground_station/models/minute_usage_request.py` |
| `MinuteUsageRequestDict` | `amazon_ground_station/models/minute_usage_request.py` |
| `GetMinuteUsageResponse` | `amazon_ground_station/models/get_minute_usage_response.py` |
| `GetMinuteUsageErrorBody` | `amazon_ground_station/errors/get_minute_usage_error.py` |
| `InvalidParameterException` | `amazon_ground_station/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_ground_station/models/resource_not_found_exception.py` |
| `DependencyException` | `amazon_ground_station/models/dependency_exception.py` |

