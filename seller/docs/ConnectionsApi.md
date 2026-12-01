# crossly.ConnectionsApi

All URIs are relative to *https://crossly.net/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**delete_device**](ConnectionsApi.md#delete_device) | **DELETE** /v1/devices/{id} | Unpair a machine. Its access ends at once and any waiting print job is cancelled.
[**get_connection_health**](ConnectionsApi.md#get_connection_health) | **GET** /v1/connection-health | Health of each connected marketplace account, with a plain-English diagnosis.
[**get_device_overview**](ConnectionsApi.md#get_device_overview) | **GET** /v1/devices/overview | Everything Crossly runs on: the browser extension, paired computers, the seller app and print agents.
[**get_device_setting**](ConnectionsApi.md#get_device_setting) | **GET** /v1/devices/{id}/settings | A paired computer&#39;s own controls: keep-warm accounts, backups, printing defaults.
[**list_device_activity**](ConnectionsApi.md#list_device_activity) | **GET** /v1/devices/{id}/activity | What a paired computer did: keep-warm visits, backups and print jobs, newest first.
[**list_devices**](ConnectionsApi.md#list_devices) | **GET** /v1/devices | Machines paired to this account, and what each can do.
[**update_device**](ConnectionsApi.md#update_device) | **PATCH** /v1/devices/{id} | Rename a paired machine.
[**update_device_setting**](ConnectionsApi.md#update_device_setting) | **PATCH** /v1/devices/{id}/settings | Change a paired computer&#39;s controls. Any subset; null resets a field to Crossly&#39;s default.


# **delete_device**
> DeleteDeviceResponse delete_device(id)

Unpair a machine. Its access ends at once and any waiting print job is cancelled.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import connections_api
from crossly.model.common.error import Error
from crossly.model.device.delete_device_response import DeleteDeviceResponse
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
    api_instance = connections_api.ConnectionsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Unpair a machine. Its access ends at once and any waiting print job is cancelled.
        api_response = api_instance.delete_device(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ConnectionsApi->delete_device: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**DeleteDeviceResponse**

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

# **get_connection_health**
> GetConnectionHealthResponse get_connection_health()

Health of each connected marketplace account, with a plain-English diagnosis.

One entry per ACCOUNT, not per platform — a healthy slot 1 must not speak for a dead slot 2. States that were never measured are reported as \"unknown\" rather than as failures.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import connections_api
from crossly.model.connection.get_connection_health_response import GetConnectionHealthResponse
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
    api_instance = connections_api.ConnectionsApi(api_client)
    include_unconnected = True # bool |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Health of each connected marketplace account, with a plain-English diagnosis.
        api_response = api_instance.get_connection_health(include_unconnected=include_unconnected)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ConnectionsApi->get_connection_health: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **include_unconnected** | **bool**|  | [optional]

### Return type

**GetConnectionHealthResponse**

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

# **get_device_overview**
> GetDeviceOverviewResponse get_device_overview()

Everything Crossly runs on: the browser extension, paired computers, the seller app and print agents.

extension: the newest release, whether a browser is talking to Crossly now, each browser profile with its last heartbeat and build, and the cookie accounts the extension keeps signed in. desktop: the paired computers. phones: the seller-app sign-ins (null when they could not be read) and the phones with alerts on. print: the paired computers that can print.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import connections_api
from crossly.model.common.error import Error
from crossly.model.device.get_device_overview_response import GetDeviceOverviewResponse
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
    api_instance = connections_api.ConnectionsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Everything Crossly runs on: the browser extension, paired computers, the seller app and print agents.
        api_response = api_instance.get_device_overview()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ConnectionsApi->get_device_overview: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetDeviceOverviewResponse**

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

# **get_device_setting**
> GetDeviceSettingResponse get_device_setting(id)

A paired computer's own controls: keep-warm accounts, backups, printing defaults.

Also returns what each control may choose from: the connected accounts the computer can keep signed in, its printers, the label sizes it can print, and Crossly’s defaults. A null setting follows the default.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import connections_api
from crossly.model.common.error import Error
from crossly.model.device.get_device_setting_response import GetDeviceSettingResponse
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
    api_instance = connections_api.ConnectionsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # A paired computer's own controls: keep-warm accounts, backups, printing defaults.
        api_response = api_instance.get_device_setting(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ConnectionsApi->get_device_setting: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetDeviceSettingResponse**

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

# **list_device_activity**
> ListDeviceActivityResponse list_device_activity(id)

What a paired computer did: keep-warm visits, backups and print jobs, newest first.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import connections_api
from crossly.model.common.error import Error
from crossly.model.device.list_device_activity_response import ListDeviceActivityResponse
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
    api_instance = connections_api.ConnectionsApi(api_client)
    id = "id_example" # str | 
    kind = "keep_warm" # str |  (optional)
    limit = 1 # int |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # What a paired computer did: keep-warm visits, backups and print jobs, newest first.
        api_response = api_instance.list_device_activity(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ConnectionsApi->list_device_activity: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # What a paired computer did: keep-warm visits, backups and print jobs, newest first.
        api_response = api_instance.list_device_activity(id, kind=kind, limit=limit)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ConnectionsApi->list_device_activity: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **kind** | **str**|  | [optional]
 **limit** | **int**|  | [optional]

### Return type

**ListDeviceActivityResponse**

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

# **list_devices**
> ListDevicesResponse list_devices()

Machines paired to this account, and what each can do.

Capabilities are what the machine DECLARED it can do at pairing — print, scan_watch, browser, cookie_jar, proxy_bind, scale. A machine only declares \"scale\" when one actually answered, never on the assumption that one might.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import connections_api
from crossly.model.common.error import Error
from crossly.model.device.list_devices_response import ListDevicesResponse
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
    api_instance = connections_api.ConnectionsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Machines paired to this account, and what each can do.
        api_response = api_instance.list_devices()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ConnectionsApi->list_devices: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListDevicesResponse**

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

# **update_device**
> UpdateDeviceResponse update_device(id, update_device_request)

Rename a paired machine.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import connections_api
from crossly.model.device.update_device_response import UpdateDeviceResponse
from crossly.model.common.error import Error
from crossly.model.device.update_device_request import UpdateDeviceRequest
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
    api_instance = connections_api.ConnectionsApi(api_client)
    id = "id_example" # str | 
    update_device_request = UpdateDeviceRequest(
        name="name_example",
    ) # UpdateDeviceRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Rename a paired machine.
        api_response = api_instance.update_device(id, update_device_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ConnectionsApi->update_device: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_device_request** | **UpdateDeviceRequest**|  |

### Return type

**UpdateDeviceResponse**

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

# **update_device_setting**
> UpdateDeviceSettingResponse update_device_setting(id, update_device_setting_request)

Change a paired computer's controls. Any subset; null resets a field to Crossly's default.

keepWarmAccountIds: null = every eligible connected account, [] = none. The computer picks the change up on its next policy refresh (within the hour); print defaults apply to the next job queued.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import connections_api
from crossly.model.device.update_device_setting_response import UpdateDeviceSettingResponse
from crossly.model.common.error import Error
from crossly.model.device.update_device_setting_request import UpdateDeviceSettingRequest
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
    api_instance = connections_api.ConnectionsApi(api_client)
    id = "id_example" # str | 
    update_device_setting_request = UpdateDeviceSettingRequest(
        keep_warm_account_ids=[
            "keep_warm_account_ids_example",
        ],
        backup_schedule="off",
        backup_retention=1,
        default_label_printer="default_label_printer_example",
        default_label_size="4x6",
    ) # UpdateDeviceSettingRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Change a paired computer's controls. Any subset; null resets a field to Crossly's default.
        api_response = api_instance.update_device_setting(id, update_device_setting_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ConnectionsApi->update_device_setting: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_device_setting_request** | **UpdateDeviceSettingRequest**|  |

### Return type

**UpdateDeviceSettingResponse**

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

