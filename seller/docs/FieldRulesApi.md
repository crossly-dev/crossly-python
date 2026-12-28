# crossly.FieldRulesApi

All URIs are relative to *https://crossly.net/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_field_rule**](FieldRulesApi.md#create_field_rule) | **POST** /v1/field-rules | Create a per-channel field rule.
[**create_field_rule_preview**](FieldRulesApi.md#create_field_rule_preview) | **POST** /v1/field-rules/preview | Preview field-rule output for a listing on one channel.
[**create_field_rule_reorder**](FieldRulesApi.md#create_field_rule_reorder) | **POST** /v1/field-rules/reorder | Set the run order of several field rules.
[**delete_field_rule**](FieldRulesApi.md#delete_field_rule) | **DELETE** /v1/field-rules/{id} | Delete a field rule.
[**get_field_rule**](FieldRulesApi.md#get_field_rule) | **GET** /v1/field-rules/{id} | Get one field rule.
[**list_field_rules**](FieldRulesApi.md#list_field_rules) | **GET** /v1/field-rules | List the seller&#39;s per-channel field rules.
[**update_field_rule**](FieldRulesApi.md#update_field_rule) | **PATCH** /v1/field-rules/{id} | Update a field rule.


# **create_field_rule**
> ListFieldRulesItem create_field_rule(create_field_rule_request)

Create a per-channel field rule.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import field_rules_api
from crossly.model.field.list_field_rules_item import ListFieldRulesItem
from crossly.model.field.create_field_rule_request import CreateFieldRuleRequest
from crossly.model.common.error import Error
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = field_rules_api.FieldRulesApi(api_client)
    create_field_rule_request = CreateFieldRuleRequest(
        name="name_example",
        platform="platform_example",
        target="description",
        actions=[
            CreateFieldRuleRequestActionsItem(
                type="type_example",
                value="value_example",
                template="template_example",
                separator="separator_example",
                find="find_example",
                replace="replace_example",
                mode="literal",
                case_sensitive=True,
                pattern="pattern_example",
                group=3.14,
                on_no_match="clear",
                entries=[
                    {
                        "key": None,
                    },
                ],
                match="substring",
                fallback="fallback_example",
                max=3.14,
                ellipsis=True,
            ),
        ],
        account_slot=3.14,
        position=3.14,
        enabled=True,
        target_key="target_key_example",
        conditions=CreateFieldRuleRequestConditions(
            match="all",
            items=[
                CreateFieldRuleRequestConditionsItems(
                    field="condition",
                    op="in",
                    value=None,
                    value_max=3.14,
                ),
            ],
        ),
        stop_after=True,
    ) # CreateFieldRuleRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Create a per-channel field rule.
        api_response = api_instance.create_field_rule(create_field_rule_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FieldRulesApi->create_field_rule: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_field_rule_request** | **CreateFieldRuleRequest**|  |

### Return type

**ListFieldRulesItem**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_field_rule_preview**
> CreateFieldRulePreviewResponse create_field_rule_preview(create_field_rule_preview_request)

Preview field-rule output for a listing on one channel.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import field_rules_api
from crossly.model.common.error import Error
from crossly.model.field.create_field_rule_preview_response import CreateFieldRulePreviewResponse
from crossly.model.field.create_field_rule_preview_request import CreateFieldRulePreviewRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = field_rules_api.FieldRulesApi(api_client)
    create_field_rule_preview_request = CreateFieldRulePreviewRequest(
        platform="platform_example",
        account_slot=3.14,
        listing_id="listing_id_example",
        sample={
            "key": None,
        },
        rules=[
            CreateFieldRulePreviewRequestRules(
                name="name_example",
                platform="platform_example",
                target="description",
                actions=[
                    None,
                ],
                account_slot=3.14,
                position=3.14,
                enabled=True,
                target_key="target_key_example",
                conditions=CreateFieldRulePreviewRequestRulesConditions(
                    match="all",
                    items=[
                        {
                            "key": None,
                        },
                    ],
                ),
                stop_after=True,
            ),
        ],
    ) # CreateFieldRulePreviewRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Preview field-rule output for a listing on one channel.
        api_response = api_instance.create_field_rule_preview(create_field_rule_preview_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FieldRulesApi->create_field_rule_preview: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_field_rule_preview_request** | **CreateFieldRulePreviewRequest**|  |

### Return type

**CreateFieldRulePreviewResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_field_rule_reorder**
> OkResponse create_field_rule_reorder(create_field_rule_reorder_request)

Set the run order of several field rules.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import field_rules_api
from crossly.model.common.ok_response import OkResponse
from crossly.model.common.error import Error
from crossly.model.field.create_field_rule_reorder_request import CreateFieldRuleReorderRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = field_rules_api.FieldRulesApi(api_client)
    create_field_rule_reorder_request = CreateFieldRuleReorderRequest(
        order=[
            CreateFieldRuleReorderRequestOrder(
                id="id_example",
                position=3.14,
            ),
        ],
    ) # CreateFieldRuleReorderRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Set the run order of several field rules.
        api_response = api_instance.create_field_rule_reorder(create_field_rule_reorder_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FieldRulesApi->create_field_rule_reorder: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_field_rule_reorder_request** | **CreateFieldRuleReorderRequest**|  |

### Return type

**OkResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **delete_field_rule**
> OkResponse delete_field_rule(id)

Delete a field rule.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import field_rules_api
from crossly.model.common.ok_response import OkResponse
from crossly.model.common.error import Error
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = field_rules_api.FieldRulesApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Delete a field rule.
        api_response = api_instance.delete_field_rule(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FieldRulesApi->delete_field_rule: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**OkResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_field_rule**
> ListFieldRulesItem get_field_rule(id)

Get one field rule.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import field_rules_api
from crossly.model.field.list_field_rules_item import ListFieldRulesItem
from crossly.model.common.error import Error
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = field_rules_api.FieldRulesApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Get one field rule.
        api_response = api_instance.get_field_rule(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FieldRulesApi->get_field_rule: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**ListFieldRulesItem**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_field_rules**
> ListFieldRulesResponse list_field_rules()

List the seller's per-channel field rules.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import field_rules_api
from crossly.model.field.list_field_rules_response import ListFieldRulesResponse
from crossly.model.common.error import Error
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = field_rules_api.FieldRulesApi(api_client)
    platform = "platform_example" # str |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # List the seller's per-channel field rules.
        api_response = api_instance.list_field_rules(platform=platform)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FieldRulesApi->list_field_rules: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **platform** | **str**|  | [optional]

### Return type

**ListFieldRulesResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **update_field_rule**
> ListFieldRulesItem update_field_rule(id, update_field_rule_request)

Update a field rule.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import field_rules_api
from crossly.model.field.list_field_rules_item import ListFieldRulesItem
from crossly.model.field.update_field_rule_request import UpdateFieldRuleRequest
from crossly.model.common.error import Error
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = field_rules_api.FieldRulesApi(api_client)
    id = "id_example" # str | 
    update_field_rule_request = UpdateFieldRuleRequest(
        name="name_example",
        account_slot=3.14,
        position=3.14,
        enabled=True,
        target="description",
        target_key="target_key_example",
        conditions=CreateFieldRuleRequestConditions(
            match="all",
            items=[
                CreateFieldRuleRequestConditionsItems(
                    field="condition",
                    op="in",
                    value=None,
                    value_max=3.14,
                ),
            ],
        ),
        actions=[
            UpdateFieldRuleRequestActionsItem(
                type="type_example",
                value="value_example",
                template="template_example",
                separator="separator_example",
                find="find_example",
                replace="replace_example",
                mode="literal",
                case_sensitive=True,
                pattern="pattern_example",
                group=3.14,
                on_no_match="clear",
                entries=[
                    {
                        "key": None,
                    },
                ],
                match="substring",
                fallback="fallback_example",
                max=3.14,
                ellipsis=True,
            ),
        ],
        stop_after=True,
    ) # UpdateFieldRuleRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Update a field rule.
        api_response = api_instance.update_field_rule(id, update_field_rule_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FieldRulesApi->update_field_rule: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_field_rule_request** | **UpdateFieldRuleRequest**|  |

### Return type

**ListFieldRulesItem**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

