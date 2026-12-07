<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_ground_station/apis/operations.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.create_dataflow_endpoint_group_v2

- **Route**: `POST /dataflowEndpointGroupV2`
- **Auth**: `sigv4`
- **Signature**: `def create_dataflow_endpoint_group_v2(*, body: DataflowEndpointGroupV2Request | DataflowEndpointGroupV2RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateDataflowEndpointGroupV2Response`
- **Returns (raw)**: `ApiResult[CreateDataflowEndpointGroupV2Response, CreateDataflowEndpointGroupV2ErrorBody]`
- **Error**: `CreateDataflowEndpointGroupV2ErrorBody` — **Case A (typed)**
- **Error arms**: `ServiceQuotaExceededException` [402] · `InvalidParameterException` [431] · `ResourceNotFoundException` [434] · `DependencyException` [531] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DataflowEndpointGroupV2Request` | `amazon_ground_station/models/dataflow_endpoint_group_v2_request.py` |
| `DataflowEndpointGroupV2RequestDict` | `amazon_ground_station/models/dataflow_endpoint_group_v2_request.py` |
| `CreateDataflowEndpointGroupV2Response` | `amazon_ground_station/models/create_dataflow_endpoint_group_v2_response.py` |
| `CreateDataflowEndpointGroupV2ErrorBody` | `amazon_ground_station/errors/create_dataflow_endpoint_group_v2_error.py` |
| `ServiceQuotaExceededException` | `amazon_ground_station/models/service_quota_exceeded_exception.py` |
| `InvalidParameterException` | `amazon_ground_station/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_ground_station/models/resource_not_found_exception.py` |
| `DependencyException` | `amazon_ground_station/models/dependency_exception.py` |

### client.operations.get_agent_task_response_url

- **Route**: `GET /agentResponseUrl/{agentId}/{taskId}`
- **Auth**: `sigv4`
- **Signature**: `def get_agent_task_response_url(agent_id: str, task_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_id`, `task_id`
- **Params**: `agent_id` — path `agentId` · `task_id` — path `taskId`
- **Returns (parsed)**: `GetAgentTaskResponseUrlResponse`
- **Returns (raw)**: `ApiResult[GetAgentTaskResponseUrlResponse, GetAgentTaskResponseUrlErrorBody]`
- **Error**: `GetAgentTaskResponseUrlErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [431] · `ResourceNotFoundException` [434] · `DependencyException` [531] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAgentTaskResponseUrlResponse` | `amazon_ground_station/models/get_agent_task_response_url_response.py` |
| `GetAgentTaskResponseUrlErrorBody` | `amazon_ground_station/errors/get_agent_task_response_url_error.py` |
| `InvalidParameterException` | `amazon_ground_station/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_ground_station/models/resource_not_found_exception.py` |
| `DependencyException` | `amazon_ground_station/models/dependency_exception.py` |

### client.operations.list_antennas

- **Route**: `GET /groundstation/{groundStationId}/antenna`
- **Auth**: `sigv4`
- **Signature**: `def list_antennas(ground_station_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `ground_station_id`
- **Params**: `ground_station_id` — path `groundStationId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListAntennasResponse`
- **Returns (raw)**: `ApiResult[ListAntennasResponse, ListAntennasErrorBody]`
- **Error**: `ListAntennasErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [431] · `DependencyException` [531] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAntennasResponse` | `amazon_ground_station/models/list_antennas_response.py` |
| `ListAntennasErrorBody` | `amazon_ground_station/errors/list_antennas_error.py` |
| `InvalidParameterException` | `amazon_ground_station/models/invalid_parameter_exception.py` |
| `DependencyException` | `amazon_ground_station/models/dependency_exception.py` |

### client.operations.list_ground_station_reservations

- **Route**: `GET /groundstation/{groundStationId}/reservation`
- **Auth**: `sigv4`
- **Signature**: `def list_ground_station_reservations(ground_station_id: str, start_time: str, end_time: str, *, reservation_types: list[ReservationTypeListGroundStationReservationsOrStr] | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `ground_station_id`, `start_time`, `end_time`
- **Params**: `ground_station_id` — path `groundStationId` · `start_time` — query `startTime` · `end_time` — query `endTime` · `reservation_types` — query `reservationTypes` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListGroundStationReservationsResponse`
- **Returns (raw)**: `ApiResult[ListGroundStationReservationsResponse, ListGroundStationReservationsErrorBody]`
- **Error**: `ListGroundStationReservationsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [431] · `DependencyException` [531] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ReservationTypeListGroundStationReservationsOrStr` | `amazon_ground_station/models/enums/reservation_type_list_ground_station_reservations.py` |
| `ListGroundStationReservationsResponse` | `amazon_ground_station/models/list_ground_station_reservations_response.py` |
| `ListGroundStationReservationsErrorBody` | `amazon_ground_station/errors/list_ground_station_reservations_error.py` |
| `InvalidParameterException` | `amazon_ground_station/models/invalid_parameter_exception.py` |
| `DependencyException` | `amazon_ground_station/models/dependency_exception.py` |

