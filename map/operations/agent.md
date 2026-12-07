<!-- Generated file — do not edit; regenerated with the SDK. -->

# Agent — operations

Accessor: `client.agent` · Source: `amazon_ground_station/apis/agent.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.agent.get_agent_configuration

- **Route**: `GET /agent/{agentId}/configuration`
- **Auth**: `sigv4`
- **Signature**: `def get_agent_configuration(agent_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_id`
- **Params**: `agent_id` — path `agentId`
- **Returns (parsed)**: `GetAgentConfigurationResponse`
- **Returns (raw)**: `ApiResult[GetAgentConfigurationResponse, GetAgentConfigurationErrorBody]`
- **Error**: `GetAgentConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [431] · `ResourceNotFoundException` [434] · `DependencyException` [531] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAgentConfigurationResponse` | `amazon_ground_station/models/get_agent_configuration_response.py` |
| `GetAgentConfigurationErrorBody` | `amazon_ground_station/errors/get_agent_configuration_error.py` |
| `InvalidParameterException` | `amazon_ground_station/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_ground_station/models/resource_not_found_exception.py` |
| `DependencyException` | `amazon_ground_station/models/dependency_exception.py` |

### client.agent.register_agent

- **Route**: `POST /agent`
- **Auth**: `sigv4`
- **Signature**: `def register_agent(*, body: AgentRequest | AgentRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `RegisterAgentResponse`
- **Returns (raw)**: `ApiResult[RegisterAgentResponse, RegisterAgentErrorBody]`
- **Error**: `RegisterAgentErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [431] · `ResourceNotFoundException` [434] · `DependencyException` [531] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AgentRequest` | `amazon_ground_station/models/agent_request.py` |
| `AgentRequestDict` | `amazon_ground_station/models/agent_request.py` |
| `RegisterAgentResponse` | `amazon_ground_station/models/register_agent_response.py` |
| `RegisterAgentErrorBody` | `amazon_ground_station/errors/register_agent_error.py` |
| `InvalidParameterException` | `amazon_ground_station/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_ground_station/models/resource_not_found_exception.py` |
| `DependencyException` | `amazon_ground_station/models/dependency_exception.py` |

### client.agent.update_agent_status

- **Route**: `PUT /agent/{agentId}`
- **Auth**: `sigv4`
- **Signature**: `def update_agent_status(agent_id: str, *, body: AgentRequestUpdateAgentStatus | AgentRequestUpdateAgentStatusDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_id`
- **Params**: `agent_id` — path `agentId` · `body` — JSON body
- **Returns (parsed)**: `UpdateAgentStatusResponse`
- **Returns (raw)**: `ApiResult[UpdateAgentStatusResponse, UpdateAgentStatusErrorBody]`
- **Error**: `UpdateAgentStatusErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [431] · `ResourceNotFoundException` [434] · `DependencyException` [531] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AgentRequestUpdateAgentStatus` | `amazon_ground_station/models/agent_request_update_agent_status.py` |
| `AgentRequestUpdateAgentStatusDict` | `amazon_ground_station/models/agent_request_update_agent_status.py` |
| `UpdateAgentStatusResponse` | `amazon_ground_station/models/update_agent_status_response.py` |
| `UpdateAgentStatusErrorBody` | `amazon_ground_station/errors/update_agent_status_error.py` |
| `InvalidParameterException` | `amazon_ground_station/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_ground_station/models/resource_not_found_exception.py` |
| `DependencyException` | `amazon_ground_station/models/dependency_exception.py` |

