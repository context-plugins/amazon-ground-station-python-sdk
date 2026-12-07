<!-- Generated file — do not edit; regenerated with the SDK. -->

# Missionprofile — operations

Accessor: `client.missionprofile` · Source: `amazon_ground_station/apis/missionprofile.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.missionprofile.create_mission_profile

- **Route**: `POST /missionprofile`
- **Auth**: `sigv4`
- **Signature**: `def create_mission_profile(*, body: MissionprofileRequest | MissionprofileRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `MissionProfileIdResponse`
- **Returns (raw)**: `ApiResult[MissionProfileIdResponse, CreateMissionProfileErrorBody]`
- **Error**: `CreateMissionProfileErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [431] · `ResourceNotFoundException` [434] · `DependencyException` [531] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MissionprofileRequest` | `amazon_ground_station/models/missionprofile_request.py` |
| `MissionprofileRequestDict` | `amazon_ground_station/models/missionprofile_request.py` |
| `MissionProfileIdResponse` | `amazon_ground_station/models/mission_profile_id_response.py` |
| `CreateMissionProfileErrorBody` | `amazon_ground_station/errors/create_mission_profile_error.py` |
| `InvalidParameterException` | `amazon_ground_station/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_ground_station/models/resource_not_found_exception.py` |
| `DependencyException` | `amazon_ground_station/models/dependency_exception.py` |

### client.missionprofile.delete_mission_profile

- **Route**: `DELETE /missionprofile/{missionProfileId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_mission_profile(mission_profile_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `mission_profile_id`
- **Params**: `mission_profile_id` — path `missionProfileId`
- **Returns (parsed)**: `MissionProfileIdResponse`
- **Returns (raw)**: `ApiResult[MissionProfileIdResponse, DeleteMissionProfileErrorBody]`
- **Error**: `DeleteMissionProfileErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [431] · `ResourceNotFoundException` [434] · `DependencyException` [531] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MissionProfileIdResponse` | `amazon_ground_station/models/mission_profile_id_response.py` |
| `DeleteMissionProfileErrorBody` | `amazon_ground_station/errors/delete_mission_profile_error.py` |
| `InvalidParameterException` | `amazon_ground_station/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_ground_station/models/resource_not_found_exception.py` |
| `DependencyException` | `amazon_ground_station/models/dependency_exception.py` |

### client.missionprofile.get_mission_profile

- **Route**: `GET /missionprofile/{missionProfileId}`
- **Auth**: `sigv4`
- **Signature**: `def get_mission_profile(mission_profile_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `mission_profile_id`
- **Params**: `mission_profile_id` — path `missionProfileId`
- **Returns (parsed)**: `GetMissionProfileResponse`
- **Returns (raw)**: `ApiResult[GetMissionProfileResponse, GetMissionProfileErrorBody]`
- **Error**: `GetMissionProfileErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [431] · `ResourceNotFoundException` [434] · `DependencyException` [531] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetMissionProfileResponse` | `amazon_ground_station/models/get_mission_profile_response.py` |
| `GetMissionProfileErrorBody` | `amazon_ground_station/errors/get_mission_profile_error.py` |
| `InvalidParameterException` | `amazon_ground_station/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_ground_station/models/resource_not_found_exception.py` |
| `DependencyException` | `amazon_ground_station/models/dependency_exception.py` |

### client.missionprofile.list_mission_profiles

- **Route**: `GET /missionprofile`
- **Auth**: `sigv4`
- **Signature**: `def list_mission_profiles(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListMissionProfilesResponse`
- **Returns (raw)**: `ApiResult[ListMissionProfilesResponse, ListMissionProfilesErrorBody]`
- **Error**: `ListMissionProfilesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [431] · `ResourceNotFoundException` [434] · `DependencyException` [531] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListMissionProfilesResponse` | `amazon_ground_station/models/list_mission_profiles_response.py` |
| `ListMissionProfilesErrorBody` | `amazon_ground_station/errors/list_mission_profiles_error.py` |
| `InvalidParameterException` | `amazon_ground_station/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_ground_station/models/resource_not_found_exception.py` |
| `DependencyException` | `amazon_ground_station/models/dependency_exception.py` |

### client.missionprofile.update_mission_profile

- **Route**: `PUT /missionprofile/{missionProfileId}`
- **Auth**: `sigv4`
- **Signature**: `def update_mission_profile(mission_profile_id: str, *, body: MissionprofileRequestUpdateMissionProfile | MissionprofileRequestUpdateMissionProfileDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `mission_profile_id`
- **Params**: `mission_profile_id` — path `missionProfileId` · `body` — JSON body
- **Returns (parsed)**: `MissionProfileIdResponse`
- **Returns (raw)**: `ApiResult[MissionProfileIdResponse, UpdateMissionProfileErrorBody]`
- **Error**: `UpdateMissionProfileErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [431] · `ResourceNotFoundException` [434] · `DependencyException` [531] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MissionprofileRequestUpdateMissionProfile` | `amazon_ground_station/models/missionprofile_request_update_mission_profile.py` |
| `MissionprofileRequestUpdateMissionProfileDict` | `amazon_ground_station/models/missionprofile_request_update_mission_profile.py` |
| `MissionProfileIdResponse` | `amazon_ground_station/models/mission_profile_id_response.py` |
| `UpdateMissionProfileErrorBody` | `amazon_ground_station/errors/update_mission_profile_error.py` |
| `InvalidParameterException` | `amazon_ground_station/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_ground_station/models/resource_not_found_exception.py` |
| `DependencyException` | `amazon_ground_station/models/dependency_exception.py` |

