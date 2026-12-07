# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AmazonGroundStationClient](amazon_ground_station/client.py)

## Agent

> Source: [Agent](amazon_ground_station/apis/agent.py)

<details>
<summary><code>def get_agent_configuration(agent_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetAgentConfigurationResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

For use by AWS Ground Station Agent and shouldn't be called directly. Gets the latest configuration information for a registered agent.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.agent.get_agent_configuration("some example string")
    # TODO: Handle 'response' of type GetAgentConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAgentConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.agent.get_agent_configuration("some example string")
    # TODO: Handle 'response' of type GetAgentConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAgentConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>agent_id</code> | <code>str</code> | UUID of agent to get configuration information for. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ground_station/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetAgentConfigurationResponse](amazon_ground_station/models/get_agent_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ground_station/core/exceptions.py)&#91;[GetAgentConfigurationErrorBody](amazon_ground_station/errors/get_agent_configuration_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 431 | <code>[InvalidParameterException](amazon_ground_station/models/invalid_parameter_exception.py)</code> |
| 434 | <code>[ResourceNotFoundException](amazon_ground_station/models/resource_not_found_exception.py)</code> |
| 531 | <code>[DependencyException](amazon_ground_station/models/dependency_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ground_station/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def register_agent(*, body: AgentRequest | AgentRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> RegisterAgentResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

For use by AWS Ground Station Agent and shouldn't be called directly. Registers a new agent with AWS Ground Station.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.agent.register_agent()
    # TODO: Handle 'response' of type RegisterAgentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RegisterAgentErrorBody
```

**Async**

```python
try:
    response = await async_client.agent.register_agent()
    # TODO: Handle 'response' of type RegisterAgentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RegisterAgentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AgentRequest](amazon_ground_station/models/agent_request.py) \| [AgentRequestDict](amazon_ground_station/models/agent_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ground_station/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[RegisterAgentResponse](amazon_ground_station/models/register_agent_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ground_station/core/exceptions.py)&#91;[RegisterAgentErrorBody](amazon_ground_station/errors/register_agent_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 431 | <code>[InvalidParameterException](amazon_ground_station/models/invalid_parameter_exception.py)</code> |
| 434 | <code>[ResourceNotFoundException](amazon_ground_station/models/resource_not_found_exception.py)</code> |
| 531 | <code>[DependencyException](amazon_ground_station/models/dependency_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ground_station/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_agent_status(agent_id: str, *, body: AgentRequestUpdateAgentStatus | AgentRequestUpdateAgentStatusDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateAgentStatusResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

For use by AWS Ground Station Agent and shouldn't be called directly. Update the status of the agent.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.agent.update_agent_status("some example string")
    # TODO: Handle 'response' of type UpdateAgentStatusResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAgentStatusErrorBody
```

**Async**

```python
try:
    response = await async_client.agent.update_agent_status("some example string")
    # TODO: Handle 'response' of type UpdateAgentStatusResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAgentStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>agent_id</code> | <code>str</code> | UUID of agent to update. |
| <code>body</code> | <code>[AgentRequestUpdateAgentStatus](amazon_ground_station/models/agent_request_update_agent_status.py) \| [AgentRequestUpdateAgentStatusDict](amazon_ground_station/models/agent_request_update_agent_status.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ground_station/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateAgentStatusResponse](amazon_ground_station/models/update_agent_status_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ground_station/core/exceptions.py)&#91;[UpdateAgentStatusErrorBody](amazon_ground_station/errors/update_agent_status_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 431 | <code>[InvalidParameterException](amazon_ground_station/models/invalid_parameter_exception.py)</code> |
| 434 | <code>[ResourceNotFoundException](amazon_ground_station/models/resource_not_found_exception.py)</code> |
| 531 | <code>[DependencyException](amazon_ground_station/models/dependency_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ground_station/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Config

> Source: [Config](amazon_ground_station/apis/config.py)

<details>
<summary><code>def create_config(*, body: ConfigRequest | ConfigRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ConfigIdResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a Config with the specified configData parameters. Only one type of configData can be specified.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.config.create_config()
    # TODO: Handle 'response' of type ConfigIdResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateConfigErrorBody
```

**Async**

```python
try:
    response = await async_client.config.create_config()
    # TODO: Handle 'response' of type ConfigIdResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateConfigErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ConfigRequest](amazon_ground_station/models/config_request.py) \| [ConfigRequestDict](amazon_ground_station/models/config_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ground_station/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ConfigIdResponse](amazon_ground_station/models/config_id_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ground_station/core/exceptions.py)&#91;[CreateConfigErrorBody](amazon_ground_station/errors/create_config_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 429 | <code>[ResourceLimitExceededException](amazon_ground_station/models/resource_limit_exceeded_exception.py)</code> |
| 431 | <code>[InvalidParameterException](amazon_ground_station/models/invalid_parameter_exception.py)</code> |
| 434 | <code>[ResourceNotFoundException](amazon_ground_station/models/resource_not_found_exception.py)</code> |
| 531 | <code>[DependencyException](amazon_ground_station/models/dependency_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ground_station/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_config(config_id: str, config_type: ConfigTypeVariantFzpmzjOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ConfigIdResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a Config.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.config.delete_config("some example string", ConfigTypeVariantFzpmzj.ANTENNA_DOWNLINK)
    # TODO: Handle 'response' of type ConfigIdResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteConfigErrorBody
```

**Async**

```python
try:
    response = await async_client.config.delete_config("some example string", ConfigTypeVariantFzpmzj.ANTENNA_DOWNLINK)
    # TODO: Handle 'response' of type ConfigIdResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteConfigErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>config_id</code> | <code>str</code> | UUID of a Config. |
| <code>config_type</code> | <code>[ConfigTypeVariantFzpmzjOrStr](amazon_ground_station/models/enums/config_type_variant_fzpmzj.py)</code> | Type of a Config. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ground_station/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ConfigIdResponse](amazon_ground_station/models/config_id_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ground_station/core/exceptions.py)&#91;[DeleteConfigErrorBody](amazon_ground_station/errors/delete_config_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 431 | <code>[InvalidParameterException](amazon_ground_station/models/invalid_parameter_exception.py)</code> |
| 434 | <code>[ResourceNotFoundException](amazon_ground_station/models/resource_not_found_exception.py)</code> |
| 531 | <code>[DependencyException](amazon_ground_station/models/dependency_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ground_station/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_config(config_id: str, config_type: ConfigTypeVariantFzpmzjOrStr, *, request_options: RequestOptionsOrDict | None = None) -> GetConfigResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns Config information. Only one Config response can be returned.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.config.get_config("some example string", ConfigTypeVariantFzpmzj.ANTENNA_DOWNLINK)
    # TODO: Handle 'response' of type GetConfigResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetConfigErrorBody
```

**Async**

```python
try:
    response = await async_client.config.get_config("some example string", ConfigTypeVariantFzpmzj.ANTENNA_DOWNLINK)
    # TODO: Handle 'response' of type GetConfigResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetConfigErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>config_id</code> | <code>str</code> | UUID of a Config. |
| <code>config_type</code> | <code>[ConfigTypeVariantFzpmzjOrStr](amazon_ground_station/models/enums/config_type_variant_fzpmzj.py)</code> | Type of a Config. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ground_station/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetConfigResponse](amazon_ground_station/models/get_config_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ground_station/core/exceptions.py)&#91;[GetConfigErrorBody](amazon_ground_station/errors/get_config_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 431 | <code>[InvalidParameterException](amazon_ground_station/models/invalid_parameter_exception.py)</code> |
| 434 | <code>[ResourceNotFoundException](amazon_ground_station/models/resource_not_found_exception.py)</code> |
| 531 | <code>[DependencyException](amazon_ground_station/models/dependency_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ground_station/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_configs(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListConfigsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of Config objects.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.config.list_configs()
    # TODO: Handle 'response' of type ListConfigsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListConfigsErrorBody
```

**Async**

```python
try:
    response = await async_client.config.list_configs()
    # TODO: Handle 'response' of type ListConfigsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListConfigsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | Maximum number of Configs returned.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Next token returned in the request of a previous ListConfigs call. Used to get the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ground_station/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListConfigsResponse](amazon_ground_station/models/list_configs_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ground_station/core/exceptions.py)&#91;[ListConfigsErrorBody](amazon_ground_station/errors/list_configs_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 431 | <code>[InvalidParameterException](amazon_ground_station/models/invalid_parameter_exception.py)</code> |
| 434 | <code>[ResourceNotFoundException](amazon_ground_station/models/resource_not_found_exception.py)</code> |
| 531 | <code>[DependencyException](amazon_ground_station/models/dependency_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ground_station/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_config(config_id: str, config_type: ConfigTypeVariantFzpmzjOrStr, *, body: ConfigRequestUpdateConfig | ConfigRequestUpdateConfigDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ConfigIdResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the Config used when scheduling contacts. Updating a Config will not update the execution parameters for existing future contacts scheduled with this Config.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.config.update_config("some example string", ConfigTypeVariantFzpmzj.ANTENNA_DOWNLINK)
    # TODO: Handle 'response' of type ConfigIdResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateConfigErrorBody
```

**Async**

```python
try:
    response = await async_client.config.update_config("some example string", ConfigTypeVariantFzpmzj.ANTENNA_DOWNLINK)
    # TODO: Handle 'response' of type ConfigIdResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateConfigErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>config_id</code> | <code>str</code> | UUID of a Config. |
| <code>config_type</code> | <code>[ConfigTypeVariantFzpmzjOrStr](amazon_ground_station/models/enums/config_type_variant_fzpmzj.py)</code> | Type of a Config. |
| <code>body</code> | <code>[ConfigRequestUpdateConfig](amazon_ground_station/models/config_request_update_config.py) \| [ConfigRequestUpdateConfigDict](amazon_ground_station/models/config_request_update_config.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ground_station/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ConfigIdResponse](amazon_ground_station/models/config_id_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ground_station/core/exceptions.py)&#91;[UpdateConfigErrorBody](amazon_ground_station/errors/update_config_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 431 | <code>[InvalidParameterException](amazon_ground_station/models/invalid_parameter_exception.py)</code> |
| 434 | <code>[ResourceNotFoundException](amazon_ground_station/models/resource_not_found_exception.py)</code> |
| 531 | <code>[DependencyException](amazon_ground_station/models/dependency_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ground_station/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Contact

> Source: [Contact](amazon_ground_station/apis/contact.py)

<details>
<summary><code>def cancel_contact(contact_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ContactIdResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels or stops a contact with a specified contact ID based on its position in the contact lifecycle. For contacts that: Have yet to start, the contact will be cancelled. Have started but have yet to finish, the contact will be stopped.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.contact.cancel_contact("some example string")
    # TODO: Handle 'response' of type ContactIdResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CancelContactErrorBody
```

**Async**

```python
try:
    response = await async_client.contact.cancel_contact("some example string")
    # TODO: Handle 'response' of type ContactIdResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CancelContactErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>contact_id</code> | <code>str</code> | UUID of a contact. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ground_station/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ContactIdResponse](amazon_ground_station/models/contact_id_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ground_station/core/exceptions.py)&#91;[CancelContactErrorBody](amazon_ground_station/errors/cancel_contact_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 431 | <code>[InvalidParameterException](amazon_ground_station/models/invalid_parameter_exception.py)</code> |
| 434 | <code>[ResourceNotFoundException](amazon_ground_station/models/resource_not_found_exception.py)</code> |
| 531 | <code>[DependencyException](amazon_ground_station/models/dependency_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ground_station/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_contact(contact_id: str, *, request_options: RequestOptionsOrDict | None = None) -> DescribeContactResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes an existing contact.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.contact.describe_contact("some example string")
    # TODO: Handle 'response' of type DescribeContactResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeContactErrorBody
```

**Async**

```python
try:
    response = await async_client.contact.describe_contact("some example string")
    # TODO: Handle 'response' of type DescribeContactResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeContactErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>contact_id</code> | <code>str</code> | UUID of a contact. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ground_station/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DescribeContactResponse](amazon_ground_station/models/describe_contact_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ground_station/core/exceptions.py)&#91;[DescribeContactErrorBody](amazon_ground_station/errors/describe_contact_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 431 | <code>[InvalidParameterException](amazon_ground_station/models/invalid_parameter_exception.py)</code> |
| 434 | <code>[ResourceNotFoundException](amazon_ground_station/models/resource_not_found_exception.py)</code> |
| 531 | <code>[DependencyException](amazon_ground_station/models/dependency_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ground_station/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_contacts(*, body: ContactsRequest | ContactsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListContactsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of contacts. If statusList contains AVAILABLE, the request must include groundStation, missionprofileArn, and satelliteArn.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.contact.list_contacts()
    # TODO: Handle 'response' of type ListContactsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListContactsErrorBody
```

**Async**

```python
try:
    response = await async_client.contact.list_contacts()
    # TODO: Handle 'response' of type ListContactsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListContactsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ContactsRequest](amazon_ground_station/models/contacts_request.py) \| [ContactsRequestDict](amazon_ground_station/models/contacts_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ground_station/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListContactsResponse](amazon_ground_station/models/list_contacts_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ground_station/core/exceptions.py)&#91;[ListContactsErrorBody](amazon_ground_station/errors/list_contacts_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 431 | <code>[InvalidParameterException](amazon_ground_station/models/invalid_parameter_exception.py)</code> |
| 434 | <code>[ResourceNotFoundException](amazon_ground_station/models/resource_not_found_exception.py)</code> |
| 531 | <code>[DependencyException](amazon_ground_station/models/dependency_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ground_station/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reserve_contact(*, body: ContactRequest | ContactRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ContactIdResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Reserves a contact using specified parameters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.contact.reserve_contact()
    # TODO: Handle 'response' of type ContactIdResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ReserveContactErrorBody
```

**Async**

```python
try:
    response = await async_client.contact.reserve_contact()
    # TODO: Handle 'response' of type ContactIdResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ReserveContactErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ContactRequest](amazon_ground_station/models/contact_request.py) \| [ContactRequestDict](amazon_ground_station/models/contact_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ground_station/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ContactIdResponse](amazon_ground_station/models/contact_id_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ground_station/core/exceptions.py)&#91;[ReserveContactErrorBody](amazon_ground_station/errors/reserve_contact_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 429 | <code>[ResourceLimitExceededException](amazon_ground_station/models/resource_limit_exceeded_exception.py)</code> |
| 431 | <code>[InvalidParameterException](amazon_ground_station/models/invalid_parameter_exception.py)</code> |
| 434 | <code>[ResourceNotFoundException](amazon_ground_station/models/resource_not_found_exception.py)</code> |
| 531 | <code>[DependencyException](amazon_ground_station/models/dependency_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ground_station/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Contacts

> Source: [Contacts](amazon_ground_station/apis/contacts.py)

<details>
<summary><code>def list_contacts2(*, body: ContactsRequest | ContactsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListContactsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of contacts. If statusList contains AVAILABLE, the request must include groundStation, missionprofileArn, and satelliteArn.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.contacts.list_contacts2()
    # TODO: Handle 'response' of type ListContactsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListContacts2ErrorBody
```

**Async**

```python
try:
    response = await async_client.contacts.list_contacts2()
    # TODO: Handle 'response' of type ListContactsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListContacts2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ContactsRequest](amazon_ground_station/models/contacts_request.py) \| [ContactsRequestDict](amazon_ground_station/models/contacts_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ground_station/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListContactsResponse](amazon_ground_station/models/list_contacts_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ground_station/core/exceptions.py)&#91;[ListContacts2ErrorBody](amazon_ground_station/errors/list_contacts2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 431 | <code>[InvalidParameterException](amazon_ground_station/models/invalid_parameter_exception.py)</code> |
| 434 | <code>[ResourceNotFoundException](amazon_ground_station/models/resource_not_found_exception.py)</code> |
| 531 | <code>[DependencyException](amazon_ground_station/models/dependency_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ground_station/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DataflowEndpointGroup

> Source: [DataflowEndpointGroup](amazon_ground_station/apis/dataflow_endpoint_group.py)

<details>
<summary><code>def create_dataflow_endpoint_group(*, body: DataflowEndpointGroupRequest | DataflowEndpointGroupRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DataflowEndpointGroupIdResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a DataflowEndpoint group containing the specified list of DataflowEndpoint objects. The name field in each endpoint is used in your mission profile DataflowEndpointConfig to specify which endpoints to use during a contact. When a contact uses multiple DataflowEndpointConfig objects, each Config must match a DataflowEndpoint in the same group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.dataflow_endpoint_group.create_dataflow_endpoint_group()
    # TODO: Handle 'response' of type DataflowEndpointGroupIdResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDataflowEndpointGroupErrorBody
```

**Async**

```python
try:
    response = await async_client.dataflow_endpoint_group.create_dataflow_endpoint_group()
    # TODO: Handle 'response' of type DataflowEndpointGroupIdResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDataflowEndpointGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DataflowEndpointGroupRequest](amazon_ground_station/models/dataflow_endpoint_group_request.py) \| [DataflowEndpointGroupRequestDict](amazon_ground_station/models/dataflow_endpoint_group_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ground_station/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DataflowEndpointGroupIdResponse](amazon_ground_station/models/dataflow_endpoint_group_id_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ground_station/core/exceptions.py)&#91;[CreateDataflowEndpointGroupErrorBody](amazon_ground_station/errors/create_dataflow_endpoint_group_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 431 | <code>[InvalidParameterException](amazon_ground_station/models/invalid_parameter_exception.py)</code> |
| 434 | <code>[ResourceNotFoundException](amazon_ground_station/models/resource_not_found_exception.py)</code> |
| 531 | <code>[DependencyException](amazon_ground_station/models/dependency_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ground_station/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_dataflow_endpoint_group(dataflow_endpoint_group_id: str, *, request_options: RequestOptionsOrDict | None = None) -> DataflowEndpointGroupIdResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a dataflow endpoint group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.dataflow_endpoint_group.delete_dataflow_endpoint_group("some example string")
    # TODO: Handle 'response' of type DataflowEndpointGroupIdResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDataflowEndpointGroupErrorBody
```

**Async**

```python
try:
    response = await async_client.dataflow_endpoint_group.delete_dataflow_endpoint_group("some example string")
    # TODO: Handle 'response' of type DataflowEndpointGroupIdResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDataflowEndpointGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>dataflow_endpoint_group_id</code> | <code>str</code> | UUID of a dataflow endpoint group. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ground_station/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DataflowEndpointGroupIdResponse](amazon_ground_station/models/dataflow_endpoint_group_id_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ground_station/core/exceptions.py)&#91;[DeleteDataflowEndpointGroupErrorBody](amazon_ground_station/errors/delete_dataflow_endpoint_group_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 431 | <code>[InvalidParameterException](amazon_ground_station/models/invalid_parameter_exception.py)</code> |
| 434 | <code>[ResourceNotFoundException](amazon_ground_station/models/resource_not_found_exception.py)</code> |
| 531 | <code>[DependencyException](amazon_ground_station/models/dependency_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ground_station/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_dataflow_endpoint_group(dataflow_endpoint_group_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetDataflowEndpointGroupResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the dataflow endpoint group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.dataflow_endpoint_group.get_dataflow_endpoint_group("some example string")
    # TODO: Handle 'response' of type GetDataflowEndpointGroupResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDataflowEndpointGroupErrorBody
```

**Async**

```python
try:
    response = await async_client.dataflow_endpoint_group.get_dataflow_endpoint_group("some example string")
    # TODO: Handle 'response' of type GetDataflowEndpointGroupResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDataflowEndpointGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>dataflow_endpoint_group_id</code> | <code>str</code> | UUID of a dataflow endpoint group. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ground_station/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetDataflowEndpointGroupResponse](amazon_ground_station/models/get_dataflow_endpoint_group_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ground_station/core/exceptions.py)&#91;[GetDataflowEndpointGroupErrorBody](amazon_ground_station/errors/get_dataflow_endpoint_group_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 431 | <code>[InvalidParameterException](amazon_ground_station/models/invalid_parameter_exception.py)</code> |
| 434 | <code>[ResourceNotFoundException](amazon_ground_station/models/resource_not_found_exception.py)</code> |
| 531 | <code>[DependencyException](amazon_ground_station/models/dependency_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ground_station/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_dataflow_endpoint_groups(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListDataflowEndpointGroupsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of DataflowEndpoint groups.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.dataflow_endpoint_group.list_dataflow_endpoint_groups()
    # TODO: Handle 'response' of type ListDataflowEndpointGroupsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDataflowEndpointGroupsErrorBody
```

**Async**

```python
try:
    response = await async_client.dataflow_endpoint_group.list_dataflow_endpoint_groups()
    # TODO: Handle 'response' of type ListDataflowEndpointGroupsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDataflowEndpointGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | Maximum number of dataflow endpoint groups returned.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Next token returned in the request of a previous ListDataflowEndpointGroups call. Used to get the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ground_station/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListDataflowEndpointGroupsResponse](amazon_ground_station/models/list_dataflow_endpoint_groups_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ground_station/core/exceptions.py)&#91;[ListDataflowEndpointGroupsErrorBody](amazon_ground_station/errors/list_dataflow_endpoint_groups_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 431 | <code>[InvalidParameterException](amazon_ground_station/models/invalid_parameter_exception.py)</code> |
| 434 | <code>[ResourceNotFoundException](amazon_ground_station/models/resource_not_found_exception.py)</code> |
| 531 | <code>[DependencyException](amazon_ground_station/models/dependency_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ground_station/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Ephemerides

> Source: [Ephemerides](amazon_ground_station/apis/ephemerides.py)

<details>
<summary><code>def list_ephemerides(*, max_results: int | None = None, next_token: str | None = None, body: EphemeridesRequest | EphemeridesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListEphemeridesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List your existing ephemerides.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.ephemerides.list_ephemerides()
    # TODO: Handle 'response' of type ListEphemeridesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListEphemeridesErrorBody
```

**Async**

```python
try:
    response = await async_client.ephemerides.list_ephemerides()
    # TODO: Handle 'response' of type ListEphemeridesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListEphemeridesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | Maximum number of ephemerides to return.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Pagination token.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[EphemeridesRequest](amazon_ground_station/models/ephemerides_request.py) \| [EphemeridesRequestDict](amazon_ground_station/models/ephemerides_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ground_station/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListEphemeridesResponse](amazon_ground_station/models/list_ephemerides_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ground_station/core/exceptions.py)&#91;[ListEphemeridesErrorBody](amazon_ground_station/errors/list_ephemerides_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 431 | <code>[InvalidParameterException](amazon_ground_station/models/invalid_parameter_exception.py)</code> |
| 434 | <code>[ResourceNotFoundException](amazon_ground_station/models/resource_not_found_exception.py)</code> |
| 531 | <code>[DependencyException](amazon_ground_station/models/dependency_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ground_station/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Ephemeris

> Source: [Ephemeris](amazon_ground_station/apis/ephemeris.py)

<details>
<summary><code>def create_ephemeris(*, body: EphemerisRequest | EphemerisRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> EphemerisIdResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create an ephemeris with your specified EphemerisData.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.ephemeris.create_ephemeris()
    # TODO: Handle 'response' of type EphemerisIdResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateEphemerisErrorBody
```

**Async**

```python
try:
    response = await async_client.ephemeris.create_ephemeris()
    # TODO: Handle 'response' of type EphemerisIdResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateEphemerisErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[EphemerisRequest](amazon_ground_station/models/ephemeris_request.py) \| [EphemerisRequestDict](amazon_ground_station/models/ephemeris_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ground_station/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[EphemerisIdResponse](amazon_ground_station/models/ephemeris_id_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ground_station/core/exceptions.py)&#91;[CreateEphemerisErrorBody](amazon_ground_station/errors/create_ephemeris_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 431 | <code>[InvalidParameterException](amazon_ground_station/models/invalid_parameter_exception.py)</code> |
| 434 | <code>[ResourceNotFoundException](amazon_ground_station/models/resource_not_found_exception.py)</code> |
| 531 | <code>[DependencyException](amazon_ground_station/models/dependency_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ground_station/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_ephemeris(ephemeris_id: str, *, request_options: RequestOptionsOrDict | None = None) -> EphemerisIdResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete an ephemeris.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.ephemeris.delete_ephemeris("some example string")
    # TODO: Handle 'response' of type EphemerisIdResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteEphemerisErrorBody
```

**Async**

```python
try:
    response = await async_client.ephemeris.delete_ephemeris("some example string")
    # TODO: Handle 'response' of type EphemerisIdResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteEphemerisErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>ephemeris_id</code> | <code>str</code> | The AWS Ground Station ephemeris ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ground_station/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[EphemerisIdResponse](amazon_ground_station/models/ephemeris_id_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ground_station/core/exceptions.py)&#91;[DeleteEphemerisErrorBody](amazon_ground_station/errors/delete_ephemeris_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 409 | <code>[ResourceInUseException](amazon_ground_station/models/resource_in_use_exception.py)</code> |
| 431 | <code>[InvalidParameterException](amazon_ground_station/models/invalid_parameter_exception.py)</code> |
| 434 | <code>[ResourceNotFoundException](amazon_ground_station/models/resource_not_found_exception.py)</code> |
| 531 | <code>[DependencyException](amazon_ground_station/models/dependency_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ground_station/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_ephemeris(ephemeris_id: str, *, request_options: RequestOptionsOrDict | None = None) -> DescribeEphemerisResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve information about an existing ephemeris.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.ephemeris.describe_ephemeris("some example string")
    # TODO: Handle 'response' of type DescribeEphemerisResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeEphemerisErrorBody
```

**Async**

```python
try:
    response = await async_client.ephemeris.describe_ephemeris("some example string")
    # TODO: Handle 'response' of type DescribeEphemerisResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeEphemerisErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>ephemeris_id</code> | <code>str</code> | The AWS Ground Station ephemeris ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ground_station/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DescribeEphemerisResponse](amazon_ground_station/models/describe_ephemeris_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ground_station/core/exceptions.py)&#91;[DescribeEphemerisErrorBody](amazon_ground_station/errors/describe_ephemeris_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 431 | <code>[InvalidParameterException](amazon_ground_station/models/invalid_parameter_exception.py)</code> |
| 434 | <code>[ResourceNotFoundException](amazon_ground_station/models/resource_not_found_exception.py)</code> |
| 531 | <code>[DependencyException](amazon_ground_station/models/dependency_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ground_station/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_ephemeris(ephemeris_id: str, *, body: EphemerisRequestUpdateEphemeris | EphemerisRequestUpdateEphemerisDict | None = None, request_options: RequestOptionsOrDict | None = None) -> EphemerisIdResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update an existing ephemeris.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.ephemeris.update_ephemeris("some example string")
    # TODO: Handle 'response' of type EphemerisIdResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateEphemerisErrorBody
```

**Async**

```python
try:
    response = await async_client.ephemeris.update_ephemeris("some example string")
    # TODO: Handle 'response' of type EphemerisIdResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateEphemerisErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>ephemeris_id</code> | <code>str</code> | The AWS Ground Station ephemeris ID. |
| <code>body</code> | <code>[EphemerisRequestUpdateEphemeris](amazon_ground_station/models/ephemeris_request_update_ephemeris.py) \| [EphemerisRequestUpdateEphemerisDict](amazon_ground_station/models/ephemeris_request_update_ephemeris.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ground_station/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[EphemerisIdResponse](amazon_ground_station/models/ephemeris_id_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ground_station/core/exceptions.py)&#91;[UpdateEphemerisErrorBody](amazon_ground_station/errors/update_ephemeris_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 431 | <code>[InvalidParameterException](amazon_ground_station/models/invalid_parameter_exception.py)</code> |
| 434 | <code>[ResourceNotFoundException](amazon_ground_station/models/resource_not_found_exception.py)</code> |
| 531 | <code>[DependencyException](amazon_ground_station/models/dependency_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ground_station/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Groundstation

> Source: [Groundstation](amazon_ground_station/apis/groundstation.py)

<details>
<summary><code>def list_ground_stations(*, satellite_id: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListGroundStationsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of ground stations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.groundstation.list_ground_stations()
    # TODO: Handle 'response' of type ListGroundStationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListGroundStationsErrorBody
```

**Async**

```python
try:
    response = await async_client.groundstation.list_ground_stations()
    # TODO: Handle 'response' of type ListGroundStationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListGroundStationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>satellite_id</code> | <code>str \| None</code> | Satellite ID to retrieve on-boarded ground stations.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | Maximum number of ground stations returned.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Next token that can be supplied in the next call to get the next page of ground stations.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ground_station/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListGroundStationsResponse](amazon_ground_station/models/list_ground_stations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ground_station/core/exceptions.py)&#91;[ListGroundStationsErrorBody](amazon_ground_station/errors/list_ground_stations_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 431 | <code>[InvalidParameterException](amazon_ground_station/models/invalid_parameter_exception.py)</code> |
| 434 | <code>[ResourceNotFoundException](amazon_ground_station/models/resource_not_found_exception.py)</code> |
| 531 | <code>[DependencyException](amazon_ground_station/models/dependency_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ground_station/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## MinuteUsage

> Source: [MinuteUsage](amazon_ground_station/apis/minute_usage.py)

<details>
<summary><code>def get_minute_usage(*, body: MinuteUsageRequest | MinuteUsageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetMinuteUsageResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the number of reserved minutes used by account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.minute_usage.get_minute_usage()
    # TODO: Handle 'response' of type GetMinuteUsageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMinuteUsageErrorBody
```

**Async**

```python
try:
    response = await async_client.minute_usage.get_minute_usage()
    # TODO: Handle 'response' of type GetMinuteUsageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMinuteUsageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[MinuteUsageRequest](amazon_ground_station/models/minute_usage_request.py) \| [MinuteUsageRequestDict](amazon_ground_station/models/minute_usage_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ground_station/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetMinuteUsageResponse](amazon_ground_station/models/get_minute_usage_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ground_station/core/exceptions.py)&#91;[GetMinuteUsageErrorBody](amazon_ground_station/errors/get_minute_usage_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 431 | <code>[InvalidParameterException](amazon_ground_station/models/invalid_parameter_exception.py)</code> |
| 434 | <code>[ResourceNotFoundException](amazon_ground_station/models/resource_not_found_exception.py)</code> |
| 531 | <code>[DependencyException](amazon_ground_station/models/dependency_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ground_station/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Missionprofile

> Source: [Missionprofile](amazon_ground_station/apis/missionprofile.py)

<details>
<summary><code>def create_mission_profile(*, body: MissionprofileRequest | MissionprofileRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> MissionProfileIdResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a mission profile. dataflowEdges is a list of lists of strings. Each lower level list of strings has two elements: a from ARN and a to ARN.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.missionprofile.create_mission_profile()
    # TODO: Handle 'response' of type MissionProfileIdResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateMissionProfileErrorBody
```

**Async**

```python
try:
    response = await async_client.missionprofile.create_mission_profile()
    # TODO: Handle 'response' of type MissionProfileIdResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateMissionProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[MissionprofileRequest](amazon_ground_station/models/missionprofile_request.py) \| [MissionprofileRequestDict](amazon_ground_station/models/missionprofile_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ground_station/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[MissionProfileIdResponse](amazon_ground_station/models/mission_profile_id_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ground_station/core/exceptions.py)&#91;[CreateMissionProfileErrorBody](amazon_ground_station/errors/create_mission_profile_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 431 | <code>[InvalidParameterException](amazon_ground_station/models/invalid_parameter_exception.py)</code> |
| 434 | <code>[ResourceNotFoundException](amazon_ground_station/models/resource_not_found_exception.py)</code> |
| 531 | <code>[DependencyException](amazon_ground_station/models/dependency_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ground_station/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_mission_profile(mission_profile_id: str, *, request_options: RequestOptionsOrDict | None = None) -> MissionProfileIdResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a mission profile.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.missionprofile.delete_mission_profile("some example string")
    # TODO: Handle 'response' of type MissionProfileIdResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteMissionProfileErrorBody
```

**Async**

```python
try:
    response = await async_client.missionprofile.delete_mission_profile("some example string")
    # TODO: Handle 'response' of type MissionProfileIdResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteMissionProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>mission_profile_id</code> | <code>str</code> | UUID of a mission profile. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ground_station/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[MissionProfileIdResponse](amazon_ground_station/models/mission_profile_id_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ground_station/core/exceptions.py)&#91;[DeleteMissionProfileErrorBody](amazon_ground_station/errors/delete_mission_profile_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 431 | <code>[InvalidParameterException](amazon_ground_station/models/invalid_parameter_exception.py)</code> |
| 434 | <code>[ResourceNotFoundException](amazon_ground_station/models/resource_not_found_exception.py)</code> |
| 531 | <code>[DependencyException](amazon_ground_station/models/dependency_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ground_station/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_mission_profile(mission_profile_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetMissionProfileResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a mission profile.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.missionprofile.get_mission_profile("some example string")
    # TODO: Handle 'response' of type GetMissionProfileResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMissionProfileErrorBody
```

**Async**

```python
try:
    response = await async_client.missionprofile.get_mission_profile("some example string")
    # TODO: Handle 'response' of type GetMissionProfileResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMissionProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>mission_profile_id</code> | <code>str</code> | UUID of a mission profile. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ground_station/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetMissionProfileResponse](amazon_ground_station/models/get_mission_profile_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ground_station/core/exceptions.py)&#91;[GetMissionProfileErrorBody](amazon_ground_station/errors/get_mission_profile_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 431 | <code>[InvalidParameterException](amazon_ground_station/models/invalid_parameter_exception.py)</code> |
| 434 | <code>[ResourceNotFoundException](amazon_ground_station/models/resource_not_found_exception.py)</code> |
| 531 | <code>[DependencyException](amazon_ground_station/models/dependency_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ground_station/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_mission_profiles(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListMissionProfilesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of mission profiles.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.missionprofile.list_mission_profiles()
    # TODO: Handle 'response' of type ListMissionProfilesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListMissionProfilesErrorBody
```

**Async**

```python
try:
    response = await async_client.missionprofile.list_mission_profiles()
    # TODO: Handle 'response' of type ListMissionProfilesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListMissionProfilesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | Maximum number of mission profiles returned.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Next token returned in the request of a previous ListMissionProfiles call. Used to get the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ground_station/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListMissionProfilesResponse](amazon_ground_station/models/list_mission_profiles_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ground_station/core/exceptions.py)&#91;[ListMissionProfilesErrorBody](amazon_ground_station/errors/list_mission_profiles_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 431 | <code>[InvalidParameterException](amazon_ground_station/models/invalid_parameter_exception.py)</code> |
| 434 | <code>[ResourceNotFoundException](amazon_ground_station/models/resource_not_found_exception.py)</code> |
| 531 | <code>[DependencyException](amazon_ground_station/models/dependency_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ground_station/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_mission_profile(mission_profile_id: str, *, body: MissionprofileRequestUpdateMissionProfile | MissionprofileRequestUpdateMissionProfileDict | None = None, request_options: RequestOptionsOrDict | None = None) -> MissionProfileIdResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a mission profile. Updating a mission profile will not update the execution parameters for existing future contacts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.missionprofile.update_mission_profile("some example string")
    # TODO: Handle 'response' of type MissionProfileIdResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateMissionProfileErrorBody
```

**Async**

```python
try:
    response = await async_client.missionprofile.update_mission_profile("some example string")
    # TODO: Handle 'response' of type MissionProfileIdResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateMissionProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>mission_profile_id</code> | <code>str</code> | UUID of a mission profile. |
| <code>body</code> | <code>[MissionprofileRequestUpdateMissionProfile](amazon_ground_station/models/missionprofile_request_update_mission_profile.py) \| [MissionprofileRequestUpdateMissionProfileDict](amazon_ground_station/models/missionprofile_request_update_mission_profile.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ground_station/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[MissionProfileIdResponse](amazon_ground_station/models/mission_profile_id_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ground_station/core/exceptions.py)&#91;[UpdateMissionProfileErrorBody](amazon_ground_station/errors/update_mission_profile_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 431 | <code>[InvalidParameterException](amazon_ground_station/models/invalid_parameter_exception.py)</code> |
| 434 | <code>[ResourceNotFoundException](amazon_ground_station/models/resource_not_found_exception.py)</code> |
| 531 | <code>[DependencyException](amazon_ground_station/models/dependency_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ground_station/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_ground_station/apis/operations.py)

<details>
<summary><code>def create_dataflow_endpoint_group_v2(*, body: DataflowEndpointGroupV2Request | DataflowEndpointGroupV2RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateDataflowEndpointGroupV2Response</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a DataflowEndpoint group containing the specified list of Ground Station Agent based endpoints. The name field in each endpoint is used in your mission profile DataflowEndpointConfig to specify which endpoints to use during a contact. When a contact uses multiple DataflowEndpointConfig objects, each Config must match a DataflowEndpoint in the same group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.create_dataflow_endpoint_group_v2()
    # TODO: Handle 'response' of type CreateDataflowEndpointGroupV2Response
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDataflowEndpointGroupV2ErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.create_dataflow_endpoint_group_v2()
    # TODO: Handle 'response' of type CreateDataflowEndpointGroupV2Response
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDataflowEndpointGroupV2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DataflowEndpointGroupV2Request](amazon_ground_station/models/dataflow_endpoint_group_v2_request.py) \| [DataflowEndpointGroupV2RequestDict](amazon_ground_station/models/dataflow_endpoint_group_v2_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ground_station/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateDataflowEndpointGroupV2Response](amazon_ground_station/models/create_dataflow_endpoint_group_v2_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ground_station/core/exceptions.py)&#91;[CreateDataflowEndpointGroupV2ErrorBody](amazon_ground_station/errors/create_dataflow_endpoint_group_v2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 402 | <code>[ServiceQuotaExceededException](amazon_ground_station/models/service_quota_exceeded_exception.py)</code> |
| 431 | <code>[InvalidParameterException](amazon_ground_station/models/invalid_parameter_exception.py)</code> |
| 434 | <code>[ResourceNotFoundException](amazon_ground_station/models/resource_not_found_exception.py)</code> |
| 531 | <code>[DependencyException](amazon_ground_station/models/dependency_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ground_station/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_agent_task_response_url(agent_id: str, task_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetAgentTaskResponseUrlResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

For use by AWS Ground Station Agent and shouldn't be called directly. Gets a presigned URL for uploading agent task response logs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.get_agent_task_response_url("some example string", "some example string")
    # TODO: Handle 'response' of type GetAgentTaskResponseUrlResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAgentTaskResponseUrlErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_agent_task_response_url("some example string", "some example string")
    # TODO: Handle 'response' of type GetAgentTaskResponseUrlResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAgentTaskResponseUrlErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>agent_id</code> | <code>str</code> | UUID of agent requesting the response URL. |
| <code>task_id</code> | <code>str</code> | GUID of the agent task for which the response URL is being requested. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ground_station/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetAgentTaskResponseUrlResponse](amazon_ground_station/models/get_agent_task_response_url_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ground_station/core/exceptions.py)&#91;[GetAgentTaskResponseUrlErrorBody](amazon_ground_station/errors/get_agent_task_response_url_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 431 | <code>[InvalidParameterException](amazon_ground_station/models/invalid_parameter_exception.py)</code> |
| 434 | <code>[ResourceNotFoundException](amazon_ground_station/models/resource_not_found_exception.py)</code> |
| 531 | <code>[DependencyException](amazon_ground_station/models/dependency_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ground_station/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_antennas(ground_station_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListAntennasResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of antennas at a specified ground station.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.list_antennas("some example string")
    # TODO: Handle 'response' of type ListAntennasResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAntennasErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_antennas("some example string")
    # TODO: Handle 'response' of type ListAntennasResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAntennasErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>ground_station_id</code> | <code>str</code> | ID of a ground station. |
| <code>max_results</code> | <code>int \| None</code> | Maximum number of antennas returned.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Next token returned in the request of a previous ListAntennas call. Used to get the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ground_station/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListAntennasResponse](amazon_ground_station/models/list_antennas_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ground_station/core/exceptions.py)&#91;[ListAntennasErrorBody](amazon_ground_station/errors/list_antennas_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 431 | <code>[InvalidParameterException](amazon_ground_station/models/invalid_parameter_exception.py)</code> |
| 531 | <code>[DependencyException](amazon_ground_station/models/dependency_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ground_station/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_ground_station_reservations(ground_station_id: str, start_time: str, end_time: str, *, reservation_types: list[ReservationTypeListGroundStationReservationsOrStr] | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListGroundStationReservationsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of reservations for a specified ground station.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.list_ground_station_reservations(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type ListGroundStationReservationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListGroundStationReservationsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_ground_station_reservations(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type ListGroundStationReservationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListGroundStationReservationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>ground_station_id</code> | <code>str</code> | ID of a ground station. |
| <code>start_time</code> | <code>str</code> | Start time of the reservation window in UTC. |
| <code>end_time</code> | <code>str</code> | End time of the reservation window in UTC. |
| <code>reservation_types</code> | <code>list&#91;[ReservationTypeListGroundStationReservationsOrStr](amazon_ground_station/models/enums/reservation_type_list_ground_station_reservations.py)&#93; \| None</code> | Types of reservations to filter by.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | Maximum number of ground station reservations returned.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Next token returned in the request of a previous ListGroundStationReservations call. Used to get the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ground_station/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListGroundStationReservationsResponse](amazon_ground_station/models/list_ground_station_reservations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ground_station/core/exceptions.py)&#91;[ListGroundStationReservationsErrorBody](amazon_ground_station/errors/list_ground_station_reservations_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 431 | <code>[InvalidParameterException](amazon_ground_station/models/invalid_parameter_exception.py)</code> |
| 531 | <code>[DependencyException](amazon_ground_station/models/dependency_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ground_station/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Satellite

> Source: [Satellite](amazon_ground_station/apis/satellite.py)

<details>
<summary><code>def get_satellite(satellite_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetSatelliteResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a satellite.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.satellite.get_satellite("some example string")
    # TODO: Handle 'response' of type GetSatelliteResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSatelliteErrorBody
```

**Async**

```python
try:
    response = await async_client.satellite.get_satellite("some example string")
    # TODO: Handle 'response' of type GetSatelliteResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSatelliteErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>satellite_id</code> | <code>str</code> | UUID of a satellite. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ground_station/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetSatelliteResponse](amazon_ground_station/models/get_satellite_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ground_station/core/exceptions.py)&#91;[GetSatelliteErrorBody](amazon_ground_station/errors/get_satellite_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 431 | <code>[InvalidParameterException](amazon_ground_station/models/invalid_parameter_exception.py)</code> |
| 434 | <code>[ResourceNotFoundException](amazon_ground_station/models/resource_not_found_exception.py)</code> |
| 531 | <code>[DependencyException](amazon_ground_station/models/dependency_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ground_station/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_satellites(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListSatellitesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of satellites.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.satellite.list_satellites()
    # TODO: Handle 'response' of type ListSatellitesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSatellitesErrorBody
```

**Async**

```python
try:
    response = await async_client.satellite.list_satellites()
    # TODO: Handle 'response' of type ListSatellitesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSatellitesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | Maximum number of satellites returned.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Next token that can be supplied in the next call to get the next page of satellites.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ground_station/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListSatellitesResponse](amazon_ground_station/models/list_satellites_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ground_station/core/exceptions.py)&#91;[ListSatellitesErrorBody](amazon_ground_station/errors/list_satellites_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 431 | <code>[InvalidParameterException](amazon_ground_station/models/invalid_parameter_exception.py)</code> |
| 434 | <code>[ResourceNotFoundException](amazon_ground_station/models/resource_not_found_exception.py)</code> |
| 531 | <code>[DependencyException](amazon_ground_station/models/dependency_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ground_station/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_ground_station/apis/tags.py)

<details>
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ListTagsForResourceResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of tags for a specified resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | ARN of a resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ground_station/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListTagsForResourceResponse](amazon_ground_station/models/list_tags_for_resource_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ground_station/core/exceptions.py)&#91;[ListTagsForResourceErrorBody](amazon_ground_station/errors/list_tags_for_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 431 | <code>[InvalidParameterException](amazon_ground_station/models/invalid_parameter_exception.py)</code> |
| 434 | <code>[ResourceNotFoundException](amazon_ground_station/models/resource_not_found_exception.py)</code> |
| 531 | <code>[DependencyException](amazon_ground_station/models/dependency_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ground_station/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Assigns a tag to a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.tag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.tag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | ARN of a resource tag. |
| <code>body</code> | <code>[TagsRequest](amazon_ground_station/models/tags_request.py) \| [TagsRequestDict](amazon_ground_station/models/tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ground_station/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_ground_station/core/exceptions.py)&#91;[TagResourceErrorBody](amazon_ground_station/errors/tag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 431 | <code>[InvalidParameterException](amazon_ground_station/models/invalid_parameter_exception.py)</code> |
| 434 | <code>[ResourceNotFoundException](amazon_ground_station/models/resource_not_found_exception.py)</code> |
| 531 | <code>[DependencyException](amazon_ground_station/models/dependency_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ground_station/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deassigns a resource tag.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | ARN of a resource. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | Keys of a resource tag. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ground_station/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_ground_station/core/exceptions.py)&#91;[UntagResourceErrorBody](amazon_ground_station/errors/untag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 431 | <code>[InvalidParameterException](amazon_ground_station/models/invalid_parameter_exception.py)</code> |
| 434 | <code>[ResourceNotFoundException](amazon_ground_station/models/resource_not_found_exception.py)</code> |
| 531 | <code>[DependencyException](amazon_ground_station/models/dependency_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ground_station/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Versions

> Source: [Versions](amazon_ground_station/apis/versions.py)

<details>
<summary><code>def describe_contact_version(contact_id: str, version_id: int, *, request_options: RequestOptionsOrDict | None = None) -> DescribeContactVersionResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes a specific version of a contact.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.versions.describe_contact_version("some example string", 1)
    # TODO: Handle 'response' of type DescribeContactVersionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeContactVersionErrorBody
```

**Async**

```python
try:
    response = await async_client.versions.describe_contact_version("some example string", 1)
    # TODO: Handle 'response' of type DescribeContactVersionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeContactVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>contact_id</code> | <code>str</code> | UUID of a contact. |
| <code>version_id</code> | <code>int</code> | Version ID of a contact. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ground_station/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DescribeContactVersionResponse](amazon_ground_station/models/describe_contact_version_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ground_station/core/exceptions.py)&#91;[DescribeContactVersionErrorBody](amazon_ground_station/errors/describe_contact_version_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 431 | <code>[InvalidParameterException](amazon_ground_station/models/invalid_parameter_exception.py)</code> |
| 434 | <code>[ResourceNotFoundException](amazon_ground_station/models/resource_not_found_exception.py)</code> |
| 531 | <code>[DependencyException](amazon_ground_station/models/dependency_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ground_station/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_contact_versions(contact_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListContactVersionsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of versions for a specified contact.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.versions.list_contact_versions("some example string")
    # TODO: Handle 'response' of type ListContactVersionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListContactVersionsErrorBody
```

**Async**

```python
try:
    response = await async_client.versions.list_contact_versions("some example string")
    # TODO: Handle 'response' of type ListContactVersionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListContactVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>contact_id</code> | <code>str</code> | UUID of a contact. |
| <code>max_results</code> | <code>int \| None</code> | Maximum number of contact versions returned.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Next token returned in the request of a previous ListContactVersions call. Used to get the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ground_station/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListContactVersionsResponse](amazon_ground_station/models/list_contact_versions_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ground_station/core/exceptions.py)&#91;[ListContactVersionsErrorBody](amazon_ground_station/errors/list_contact_versions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 431 | <code>[InvalidParameterException](amazon_ground_station/models/invalid_parameter_exception.py)</code> |
| 434 | <code>[ResourceNotFoundException](amazon_ground_station/models/resource_not_found_exception.py)</code> |
| 531 | <code>[DependencyException](amazon_ground_station/models/dependency_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ground_station/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_contact(contact_id: str, *, body: ContactVersionsRequest | ContactVersionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateContactResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a specific contact.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.versions.update_contact("some example string")
    # TODO: Handle 'response' of type UpdateContactResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateContactErrorBody
```

**Async**

```python
try:
    response = await async_client.versions.update_contact("some example string")
    # TODO: Handle 'response' of type UpdateContactResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateContactErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>contact_id</code> | <code>str</code> | UUID of a contact. |
| <code>body</code> | <code>[ContactVersionsRequest](amazon_ground_station/models/contact_versions_request.py) \| [ContactVersionsRequestDict](amazon_ground_station/models/contact_versions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ground_station/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateContactResponse](amazon_ground_station/models/update_contact_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ground_station/core/exceptions.py)&#91;[UpdateContactErrorBody](amazon_ground_station/errors/update_contact_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 429 | <code>[ResourceLimitExceededException](amazon_ground_station/models/resource_limit_exceeded_exception.py)</code> |
| 431 | <code>[InvalidParameterException](amazon_ground_station/models/invalid_parameter_exception.py)</code> |
| 434 | <code>[ResourceNotFoundException](amazon_ground_station/models/resource_not_found_exception.py)</code> |
| 531 | <code>[DependencyException](amazon_ground_station/models/dependency_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ground_station/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

