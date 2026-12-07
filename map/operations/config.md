<!-- Generated file — do not edit; regenerated with the SDK. -->

# Config — operations

Accessor: `client.config` · Source: `amazon_ground_station/apis/config.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.config.create_config

- **Route**: `POST /config`
- **Auth**: `sigv4`
- **Signature**: `def create_config(*, body: ConfigRequest | ConfigRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ConfigIdResponse`
- **Returns (raw)**: `ApiResult[ConfigIdResponse, CreateConfigErrorBody]`
- **Error**: `CreateConfigErrorBody` — **Case A (typed)**
- **Error arms**: `ResourceLimitExceededException` [429] · `InvalidParameterException` [431] · `ResourceNotFoundException` [434] · `DependencyException` [531] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ConfigRequest` | `amazon_ground_station/models/config_request.py` |
| `ConfigRequestDict` | `amazon_ground_station/models/config_request.py` |
| `ConfigIdResponse` | `amazon_ground_station/models/config_id_response.py` |
| `CreateConfigErrorBody` | `amazon_ground_station/errors/create_config_error.py` |
| `ResourceLimitExceededException` | `amazon_ground_station/models/resource_limit_exceeded_exception.py` |
| `InvalidParameterException` | `amazon_ground_station/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_ground_station/models/resource_not_found_exception.py` |
| `DependencyException` | `amazon_ground_station/models/dependency_exception.py` |

### client.config.delete_config

- **Route**: `DELETE /config/{configType}/{configId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_config(config_id: str, config_type: ConfigTypeVariantFzpmzjOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `config_id`, `config_type`
- **Params**: `config_id` — path `configId` · `config_type` — path `configType`
- **Returns (parsed)**: `ConfigIdResponse`
- **Returns (raw)**: `ApiResult[ConfigIdResponse, DeleteConfigErrorBody]`
- **Error**: `DeleteConfigErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [431] · `ResourceNotFoundException` [434] · `DependencyException` [531] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ConfigTypeVariantFzpmzjOrStr` | `amazon_ground_station/models/enums/config_type_variant_fzpmzj.py` |
| `ConfigIdResponse` | `amazon_ground_station/models/config_id_response.py` |
| `DeleteConfigErrorBody` | `amazon_ground_station/errors/delete_config_error.py` |
| `InvalidParameterException` | `amazon_ground_station/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_ground_station/models/resource_not_found_exception.py` |
| `DependencyException` | `amazon_ground_station/models/dependency_exception.py` |

### client.config.get_config

- **Route**: `GET /config/{configType}/{configId}`
- **Auth**: `sigv4`
- **Signature**: `def get_config(config_id: str, config_type: ConfigTypeVariantFzpmzjOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `config_id`, `config_type`
- **Params**: `config_id` — path `configId` · `config_type` — path `configType`
- **Returns (parsed)**: `GetConfigResponse`
- **Returns (raw)**: `ApiResult[GetConfigResponse, GetConfigErrorBody]`
- **Error**: `GetConfigErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [431] · `ResourceNotFoundException` [434] · `DependencyException` [531] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ConfigTypeVariantFzpmzjOrStr` | `amazon_ground_station/models/enums/config_type_variant_fzpmzj.py` |
| `GetConfigResponse` | `amazon_ground_station/models/get_config_response.py` |
| `GetConfigErrorBody` | `amazon_ground_station/errors/get_config_error.py` |
| `InvalidParameterException` | `amazon_ground_station/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_ground_station/models/resource_not_found_exception.py` |
| `DependencyException` | `amazon_ground_station/models/dependency_exception.py` |

### client.config.list_configs

- **Route**: `GET /config`
- **Auth**: `sigv4`
- **Signature**: `def list_configs(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListConfigsResponse`
- **Returns (raw)**: `ApiResult[ListConfigsResponse, ListConfigsErrorBody]`
- **Error**: `ListConfigsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [431] · `ResourceNotFoundException` [434] · `DependencyException` [531] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListConfigsResponse` | `amazon_ground_station/models/list_configs_response.py` |
| `ListConfigsErrorBody` | `amazon_ground_station/errors/list_configs_error.py` |
| `InvalidParameterException` | `amazon_ground_station/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_ground_station/models/resource_not_found_exception.py` |
| `DependencyException` | `amazon_ground_station/models/dependency_exception.py` |

### client.config.update_config

- **Route**: `PUT /config/{configType}/{configId}`
- **Auth**: `sigv4`
- **Signature**: `def update_config(config_id: str, config_type: ConfigTypeVariantFzpmzjOrStr, *, body: ConfigRequestUpdateConfig | ConfigRequestUpdateConfigDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `config_id`, `config_type`
- **Params**: `config_id` — path `configId` · `config_type` — path `configType` · `body` — JSON body
- **Returns (parsed)**: `ConfigIdResponse`
- **Returns (raw)**: `ApiResult[ConfigIdResponse, UpdateConfigErrorBody]`
- **Error**: `UpdateConfigErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [431] · `ResourceNotFoundException` [434] · `DependencyException` [531] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ConfigTypeVariantFzpmzjOrStr` | `amazon_ground_station/models/enums/config_type_variant_fzpmzj.py` |
| `ConfigRequestUpdateConfig` | `amazon_ground_station/models/config_request_update_config.py` |
| `ConfigRequestUpdateConfigDict` | `amazon_ground_station/models/config_request_update_config.py` |
| `ConfigIdResponse` | `amazon_ground_station/models/config_id_response.py` |
| `UpdateConfigErrorBody` | `amazon_ground_station/errors/update_config_error.py` |
| `InvalidParameterException` | `amazon_ground_station/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_ground_station/models/resource_not_found_exception.py` |
| `DependencyException` | `amazon_ground_station/models/dependency_exception.py` |

