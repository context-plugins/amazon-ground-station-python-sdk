<!-- Generated file — do not edit; regenerated with the SDK. -->

# DataflowEndpointGroup — operations

Accessor: `client.dataflow_endpoint_group` · Source: `amazon_ground_station/apis/dataflow_endpoint_group.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.dataflow_endpoint_group.create_dataflow_endpoint_group

- **Route**: `POST /dataflowEndpointGroup`
- **Auth**: `sigv4`
- **Signature**: `def create_dataflow_endpoint_group(*, body: DataflowEndpointGroupRequest | DataflowEndpointGroupRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DataflowEndpointGroupIdResponse`
- **Returns (raw)**: `ApiResult[DataflowEndpointGroupIdResponse, CreateDataflowEndpointGroupErrorBody]`
- **Error**: `CreateDataflowEndpointGroupErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [431] · `ResourceNotFoundException` [434] · `DependencyException` [531] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DataflowEndpointGroupRequest` | `amazon_ground_station/models/dataflow_endpoint_group_request.py` |
| `DataflowEndpointGroupRequestDict` | `amazon_ground_station/models/dataflow_endpoint_group_request.py` |
| `DataflowEndpointGroupIdResponse` | `amazon_ground_station/models/dataflow_endpoint_group_id_response.py` |
| `CreateDataflowEndpointGroupErrorBody` | `amazon_ground_station/errors/create_dataflow_endpoint_group_error.py` |
| `InvalidParameterException` | `amazon_ground_station/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_ground_station/models/resource_not_found_exception.py` |
| `DependencyException` | `amazon_ground_station/models/dependency_exception.py` |

### client.dataflow_endpoint_group.delete_dataflow_endpoint_group

- **Route**: `DELETE /dataflowEndpointGroup/{dataflowEndpointGroupId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_dataflow_endpoint_group(dataflow_endpoint_group_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `dataflow_endpoint_group_id`
- **Params**: `dataflow_endpoint_group_id` — path `dataflowEndpointGroupId`
- **Returns (parsed)**: `DataflowEndpointGroupIdResponse`
- **Returns (raw)**: `ApiResult[DataflowEndpointGroupIdResponse, DeleteDataflowEndpointGroupErrorBody]`
- **Error**: `DeleteDataflowEndpointGroupErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [431] · `ResourceNotFoundException` [434] · `DependencyException` [531] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DataflowEndpointGroupIdResponse` | `amazon_ground_station/models/dataflow_endpoint_group_id_response.py` |
| `DeleteDataflowEndpointGroupErrorBody` | `amazon_ground_station/errors/delete_dataflow_endpoint_group_error.py` |
| `InvalidParameterException` | `amazon_ground_station/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_ground_station/models/resource_not_found_exception.py` |
| `DependencyException` | `amazon_ground_station/models/dependency_exception.py` |

### client.dataflow_endpoint_group.get_dataflow_endpoint_group

- **Route**: `GET /dataflowEndpointGroup/{dataflowEndpointGroupId}`
- **Auth**: `sigv4`
- **Signature**: `def get_dataflow_endpoint_group(dataflow_endpoint_group_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `dataflow_endpoint_group_id`
- **Params**: `dataflow_endpoint_group_id` — path `dataflowEndpointGroupId`
- **Returns (parsed)**: `GetDataflowEndpointGroupResponse`
- **Returns (raw)**: `ApiResult[GetDataflowEndpointGroupResponse, GetDataflowEndpointGroupErrorBody]`
- **Error**: `GetDataflowEndpointGroupErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [431] · `ResourceNotFoundException` [434] · `DependencyException` [531] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDataflowEndpointGroupResponse` | `amazon_ground_station/models/get_dataflow_endpoint_group_response.py` |
| `GetDataflowEndpointGroupErrorBody` | `amazon_ground_station/errors/get_dataflow_endpoint_group_error.py` |
| `InvalidParameterException` | `amazon_ground_station/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_ground_station/models/resource_not_found_exception.py` |
| `DependencyException` | `amazon_ground_station/models/dependency_exception.py` |

### client.dataflow_endpoint_group.list_dataflow_endpoint_groups

- **Route**: `GET /dataflowEndpointGroup`
- **Auth**: `sigv4`
- **Signature**: `def list_dataflow_endpoint_groups(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListDataflowEndpointGroupsResponse`
- **Returns (raw)**: `ApiResult[ListDataflowEndpointGroupsResponse, ListDataflowEndpointGroupsErrorBody]`
- **Error**: `ListDataflowEndpointGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [431] · `ResourceNotFoundException` [434] · `DependencyException` [531] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListDataflowEndpointGroupsResponse` | `amazon_ground_station/models/list_dataflow_endpoint_groups_response.py` |
| `ListDataflowEndpointGroupsErrorBody` | `amazon_ground_station/errors/list_dataflow_endpoint_groups_error.py` |
| `InvalidParameterException` | `amazon_ground_station/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_ground_station/models/resource_not_found_exception.py` |
| `DependencyException` | `amazon_ground_station/models/dependency_exception.py` |

