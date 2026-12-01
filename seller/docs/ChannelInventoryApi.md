# crossly.ChannelInventoryApi

All URIs are relative to *https://crossly.net/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**delete_channel_account_setting**](ChannelInventoryApi.md#delete_channel_account_setting) | **DELETE** /v1/channel-accounts/{accountId}/settings | Reset a platform account&#39;s settings in the store to the defaults (no cap, no buffer, sync on, end on sell-out, republish automatically).
[**delete_channel_inventory**](ChannelInventoryApi.md#delete_channel_inventory) | **DELETE** /v1/channel-inventory/{platform}/{slot} | Deprecated alias of DELETE /api/v1/channel-accounts/:accountId/settings (removed next release).
[**get_channel_account_default**](ChannelInventoryApi.md#get_channel_account_default) | **GET** /v1/channel-accounts/defaults | Get the store&#39;s channel defaults: stockPush (always | ask | never), what a manual stock edit does on every platform account without its own choice.
[**get_channel_account_setting**](ChannelInventoryApi.md#get_channel_account_setting) | **GET** /v1/channel-accounts/{accountId}/settings | Get one platform account&#39;s inventory and restock settings in the store.
[**get_channel_inventory**](ChannelInventoryApi.md#get_channel_inventory) | **GET** /v1/channel-inventory/{platform}/{slot} | Deprecated alias of GET /api/v1/channel-accounts/:accountId/settings (removed next release).
[**list_channel_accounts**](ChannelInventoryApi.md#list_channel_accounts) | **GET** /v1/channel-accounts | List every platform account of the store with its inventory and restock settings.
[**list_channel_inventory**](ChannelInventoryApi.md#list_channel_inventory) | **GET** /v1/channel-inventory | Deprecated alias of GET /api/v1/channel-accounts (removed next release).
[**update_channel_account_default**](ChannelInventoryApi.md#update_channel_account_default) | **PUT** /v1/channel-accounts/defaults | Set the store&#39;s channel defaults: stockPush (always | ask | never), what a manual stock edit does on every platform account without its own choice.
[**update_channel_account_setting**](ChannelInventoryApi.md#update_channel_account_setting) | **PUT** /v1/channel-accounts/{accountId}/settings | Set a platform account&#39;s quantity cap, buffer, sync toggle, out-of-stock action, exclusions, restock auto-republish and stockPush (always | ask | never; null &#x3D; the store default) in the store (merge write).
[**update_channel_inventory**](ChannelInventoryApi.md#update_channel_inventory) | **PUT** /v1/channel-inventory/{platform}/{slot} | Deprecated alias of PUT /api/v1/channel-accounts/:accountId/settings (removed next release).


# **delete_channel_account_setting**
> ListChannelAccountsItem delete_channel_account_setting(account_id)

Reset a platform account's settings in the store to the defaults (no cap, no buffer, sync on, end on sell-out, republish automatically).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import channel_inventory_api
from crossly.model.common.error import Error
from crossly.model.channel.list_channel_accounts_item import ListChannelAccountsItem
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
    api_instance = channel_inventory_api.ChannelInventoryApi(api_client)
    account_id = "accountId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Reset a platform account's settings in the store to the defaults (no cap, no buffer, sync on, end on sell-out, republish automatically).
        api_response = api_instance.delete_channel_account_setting(account_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ChannelInventoryApi->delete_channel_account_setting: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **account_id** | **str**|  |

### Return type

**ListChannelAccountsItem**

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

# **delete_channel_inventory**
> ListChannelAccountsItem delete_channel_inventory(platform, slot)

Deprecated alias of DELETE /api/v1/channel-accounts/:accountId/settings (removed next release).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import channel_inventory_api
from crossly.model.common.error import Error
from crossly.model.channel.list_channel_accounts_item import ListChannelAccountsItem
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
    api_instance = channel_inventory_api.ChannelInventoryApi(api_client)
    platform = "platform_example" # str | 
    slot = 1 # int | 

    # example passing only required values which don't have defaults set
    try:
        # Deprecated alias of DELETE /api/v1/channel-accounts/:accountId/settings (removed next release).
        api_response = api_instance.delete_channel_inventory(platform, slot)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ChannelInventoryApi->delete_channel_inventory: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **platform** | **str**|  |
 **slot** | **int**|  |

### Return type

**ListChannelAccountsItem**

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

# **get_channel_account_default**
> GetChannelAccountDefaultResponse get_channel_account_default()

Get the store's channel defaults: stockPush (always | ask | never), what a manual stock edit does on every platform account without its own choice.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import channel_inventory_api
from crossly.model.common.error import Error
from crossly.model.channel.get_channel_account_default_response import GetChannelAccountDefaultResponse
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
    api_instance = channel_inventory_api.ChannelInventoryApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Get the store's channel defaults: stockPush (always | ask | never), what a manual stock edit does on every platform account without its own choice.
        api_response = api_instance.get_channel_account_default()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ChannelInventoryApi->get_channel_account_default: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetChannelAccountDefaultResponse**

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

# **get_channel_account_setting**
> ListChannelAccountsItem get_channel_account_setting(account_id)

Get one platform account's inventory and restock settings in the store.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import channel_inventory_api
from crossly.model.common.error import Error
from crossly.model.channel.list_channel_accounts_item import ListChannelAccountsItem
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
    api_instance = channel_inventory_api.ChannelInventoryApi(api_client)
    account_id = "accountId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Get one platform account's inventory and restock settings in the store.
        api_response = api_instance.get_channel_account_setting(account_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ChannelInventoryApi->get_channel_account_setting: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **account_id** | **str**|  |

### Return type

**ListChannelAccountsItem**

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

# **get_channel_inventory**
> ListChannelAccountsItem get_channel_inventory(platform, slot)

Deprecated alias of GET /api/v1/channel-accounts/:accountId/settings (removed next release).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import channel_inventory_api
from crossly.model.common.error import Error
from crossly.model.channel.list_channel_accounts_item import ListChannelAccountsItem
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
    api_instance = channel_inventory_api.ChannelInventoryApi(api_client)
    platform = "platform_example" # str | 
    slot = 1 # int | 

    # example passing only required values which don't have defaults set
    try:
        # Deprecated alias of GET /api/v1/channel-accounts/:accountId/settings (removed next release).
        api_response = api_instance.get_channel_inventory(platform, slot)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ChannelInventoryApi->get_channel_inventory: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **platform** | **str**|  |
 **slot** | **int**|  |

### Return type

**ListChannelAccountsItem**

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

# **list_channel_accounts**
> ListChannelAccountsResponse list_channel_accounts()

List every platform account of the store with its inventory and restock settings.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import channel_inventory_api
from crossly.model.common.error import Error
from crossly.model.channel.list_channel_accounts_response import ListChannelAccountsResponse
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
    api_instance = channel_inventory_api.ChannelInventoryApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # List every platform account of the store with its inventory and restock settings.
        api_response = api_instance.list_channel_accounts()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ChannelInventoryApi->list_channel_accounts: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListChannelAccountsResponse**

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

# **list_channel_inventory**
> ListChannelAccountsResponse list_channel_inventory()

Deprecated alias of GET /api/v1/channel-accounts (removed next release).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import channel_inventory_api
from crossly.model.common.error import Error
from crossly.model.channel.list_channel_accounts_response import ListChannelAccountsResponse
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
    api_instance = channel_inventory_api.ChannelInventoryApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Deprecated alias of GET /api/v1/channel-accounts (removed next release).
        api_response = api_instance.list_channel_inventory()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ChannelInventoryApi->list_channel_inventory: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListChannelAccountsResponse**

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

# **update_channel_account_default**
> GetChannelAccountDefaultResponse update_channel_account_default(update_channel_account_default_request)

Set the store's channel defaults: stockPush (always | ask | never), what a manual stock edit does on every platform account without its own choice.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import channel_inventory_api
from crossly.model.common.error import Error
from crossly.model.channel.get_channel_account_default_response import GetChannelAccountDefaultResponse
from crossly.model.channel.update_channel_account_default_request import UpdateChannelAccountDefaultRequest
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
    api_instance = channel_inventory_api.ChannelInventoryApi(api_client)
    update_channel_account_default_request = UpdateChannelAccountDefaultRequest(
        stock_push="always",
    ) # UpdateChannelAccountDefaultRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Set the store's channel defaults: stockPush (always | ask | never), what a manual stock edit does on every platform account without its own choice.
        api_response = api_instance.update_channel_account_default(update_channel_account_default_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ChannelInventoryApi->update_channel_account_default: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_channel_account_default_request** | **UpdateChannelAccountDefaultRequest**|  |

### Return type

**GetChannelAccountDefaultResponse**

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

# **update_channel_account_setting**
> ListChannelAccountsItem update_channel_account_setting(account_id, update_channel_inventory_request)

Set a platform account's quantity cap, buffer, sync toggle, out-of-stock action, exclusions, restock auto-republish and stockPush (always | ask | never; null = the store default) in the store (merge write).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import channel_inventory_api
from crossly.model.channel.update_channel_inventory_request import UpdateChannelInventoryRequest
from crossly.model.common.error import Error
from crossly.model.channel.list_channel_accounts_item import ListChannelAccountsItem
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
    api_instance = channel_inventory_api.ChannelInventoryApi(api_client)
    account_id = "accountId_example" # str | 
    update_channel_inventory_request = UpdateChannelInventoryRequest(
        quantity_cap=3.14,
        quantity_buffer=3.14,
        sync_quantity=True,
        out_of_stock_action="delete",
        excluded_listing_ids=[
            "excluded_listing_ids_example",
        ],
        excluded_categories=[
            "excluded_categories_example",
        ],
        excluded_set_ids=[
            "excluded_set_ids_example",
        ],
        auto_republish=True,
        stock_push="always",
    ) # UpdateChannelInventoryRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Set a platform account's quantity cap, buffer, sync toggle, out-of-stock action, exclusions, restock auto-republish and stockPush (always | ask | never; null = the store default) in the store (merge write).
        api_response = api_instance.update_channel_account_setting(account_id, update_channel_inventory_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ChannelInventoryApi->update_channel_account_setting: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **account_id** | **str**|  |
 **update_channel_inventory_request** | **UpdateChannelInventoryRequest**|  |

### Return type

**ListChannelAccountsItem**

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

# **update_channel_inventory**
> ListChannelAccountsItem update_channel_inventory(platform, slot, update_channel_inventory_request)

Deprecated alias of PUT /api/v1/channel-accounts/:accountId/settings (removed next release).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import channel_inventory_api
from crossly.model.channel.update_channel_inventory_request import UpdateChannelInventoryRequest
from crossly.model.common.error import Error
from crossly.model.channel.list_channel_accounts_item import ListChannelAccountsItem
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
    api_instance = channel_inventory_api.ChannelInventoryApi(api_client)
    platform = "platform_example" # str | 
    slot = 1 # int | 
    update_channel_inventory_request = UpdateChannelInventoryRequest(
        quantity_cap=3.14,
        quantity_buffer=3.14,
        sync_quantity=True,
        out_of_stock_action="delete",
        excluded_listing_ids=[
            "excluded_listing_ids_example",
        ],
        excluded_categories=[
            "excluded_categories_example",
        ],
        excluded_set_ids=[
            "excluded_set_ids_example",
        ],
        auto_republish=True,
        stock_push="always",
    ) # UpdateChannelInventoryRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Deprecated alias of PUT /api/v1/channel-accounts/:accountId/settings (removed next release).
        api_response = api_instance.update_channel_inventory(platform, slot, update_channel_inventory_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ChannelInventoryApi->update_channel_inventory: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **platform** | **str**|  |
 **slot** | **int**|  |
 **update_channel_inventory_request** | **UpdateChannelInventoryRequest**|  |

### Return type

**ListChannelAccountsItem**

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

