# crossly.SkuPresetsApi

All URIs are relative to *https://crossly.net/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_sku_preset**](SkuPresetsApi.md#create_sku_preset) | **POST** /v1/sku-presets | Create a named SKU preset in the store (optionally the default).
[**create_sku_preset_preview**](SkuPresetsApi.md#create_sku_preset_preview) | **POST** /v1/sku-presets/preview | Generate a SKU from a saved preset (presetId) or an unsaved template, for the given listing fields (or a sample listing when fields is omitted). Nothing is written.
[**delete_sku_preset**](SkuPresetsApi.md#delete_sku_preset) | **DELETE** /v1/sku-presets/{id} | Delete a SKU preset of the store.
[**get_sku_preset**](SkuPresetsApi.md#get_sku_preset) | **GET** /v1/sku-presets/{id} | Get one SKU preset of the store.
[**list_sku_presets**](SkuPresetsApi.md#list_sku_presets) | **GET** /v1/sku-presets | List the store&#39;s SKU presets, which one is the default, and the template new listings auto-fill their SKU from (meta.autoFill).
[**update_sku_preset**](SkuPresetsApi.md#update_sku_preset) | **PATCH** /v1/sku-presets/{id} | Rename a SKU preset, change its template, or make it the store&#39;s default.
[**update_sku_preset_default**](SkuPresetsApi.md#update_sku_preset_default) | **PUT** /v1/sku-presets/default | Choose the store&#39;s default SKU preset, which auto-fills the SKU of new listings created without one. presetId null clears it (manual SKUs).


# **create_sku_preset**
> ListSkuPresetsItem create_sku_preset(create_sku_preset_request)

Create a named SKU preset in the store (optionally the default).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import sku_presets_api
from crossly.model.sku.list_sku_presets_item import ListSkuPresetsItem
from crossly.model.common.error import Error
from crossly.model.sku.create_sku_preset_request import CreateSkuPresetRequest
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
    api_instance = sku_presets_api.SkuPresetsApi(api_client)
    create_sku_preset_request = CreateSkuPresetRequest(
        name="name_example",
        template="template_example",
        is_default=True,
    ) # CreateSkuPresetRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Create a named SKU preset in the store (optionally the default).
        api_response = api_instance.create_sku_preset(create_sku_preset_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling SkuPresetsApi->create_sku_preset: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_sku_preset_request** | **CreateSkuPresetRequest**|  |

### Return type

**ListSkuPresetsItem**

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

# **create_sku_preset_preview**
> CreateSkuPresetPreviewResponse create_sku_preset_preview(create_sku_preset_preview_request)

Generate a SKU from a saved preset (presetId) or an unsaved template, for the given listing fields (or a sample listing when fields is omitted). Nothing is written.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import sku_presets_api
from crossly.model.sku.create_sku_preset_preview_response import CreateSkuPresetPreviewResponse
from crossly.model.sku.create_sku_preset_preview_request import CreateSkuPresetPreviewRequest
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
    api_instance = sku_presets_api.SkuPresetsApi(api_client)
    create_sku_preset_preview_request = CreateSkuPresetPreviewRequest(
        preset_id="preset_id_example",
        template="template_example",
        fields=CreateSkuPresetPreviewRequestFields(
            item_name="item_name_example",
            brand="brand_example",
            category="category_example",
            condition="condition_example",
            color="color_example",
            size="size_example",
            price=None,
            source="source_example",
            location_code="location_code_example",
        ),
    ) # CreateSkuPresetPreviewRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Generate a SKU from a saved preset (presetId) or an unsaved template, for the given listing fields (or a sample listing when fields is omitted). Nothing is written.
        api_response = api_instance.create_sku_preset_preview(create_sku_preset_preview_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling SkuPresetsApi->create_sku_preset_preview: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_sku_preset_preview_request** | **CreateSkuPresetPreviewRequest**|  |

### Return type

**CreateSkuPresetPreviewResponse**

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

# **delete_sku_preset**
> DeleteSkuPresetResponse delete_sku_preset(id)

Delete a SKU preset of the store.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import sku_presets_api
from crossly.model.sku.delete_sku_preset_response import DeleteSkuPresetResponse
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
    api_instance = sku_presets_api.SkuPresetsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Delete a SKU preset of the store.
        api_response = api_instance.delete_sku_preset(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling SkuPresetsApi->delete_sku_preset: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**DeleteSkuPresetResponse**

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

# **get_sku_preset**
> ListSkuPresetsItem get_sku_preset(id)

Get one SKU preset of the store.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import sku_presets_api
from crossly.model.sku.list_sku_presets_item import ListSkuPresetsItem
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
    api_instance = sku_presets_api.SkuPresetsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Get one SKU preset of the store.
        api_response = api_instance.get_sku_preset(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling SkuPresetsApi->get_sku_preset: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**ListSkuPresetsItem**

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

# **list_sku_presets**
> ListSkuPresetsResponse list_sku_presets()

List the store's SKU presets, which one is the default, and the template new listings auto-fill their SKU from (meta.autoFill).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import sku_presets_api
from crossly.model.sku.list_sku_presets_response import ListSkuPresetsResponse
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
    api_instance = sku_presets_api.SkuPresetsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # List the store's SKU presets, which one is the default, and the template new listings auto-fill their SKU from (meta.autoFill).
        api_response = api_instance.list_sku_presets()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling SkuPresetsApi->list_sku_presets: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListSkuPresetsResponse**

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

# **update_sku_preset**
> ListSkuPresetsItem update_sku_preset(id, update_sku_preset_request)

Rename a SKU preset, change its template, or make it the store's default.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import sku_presets_api
from crossly.model.sku.list_sku_presets_item import ListSkuPresetsItem
from crossly.model.common.error import Error
from crossly.model.sku.update_sku_preset_request import UpdateSkuPresetRequest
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
    api_instance = sku_presets_api.SkuPresetsApi(api_client)
    id = "id_example" # str | 
    update_sku_preset_request = UpdateSkuPresetRequest(
        name="name_example",
        template="template_example",
        is_default=True,
    ) # UpdateSkuPresetRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Rename a SKU preset, change its template, or make it the store's default.
        api_response = api_instance.update_sku_preset(id, update_sku_preset_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling SkuPresetsApi->update_sku_preset: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_sku_preset_request** | **UpdateSkuPresetRequest**|  |

### Return type

**ListSkuPresetsItem**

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

# **update_sku_preset_default**
> UpdateSkuPresetDefaultResponse update_sku_preset_default(update_sku_preset_default_request)

Choose the store's default SKU preset, which auto-fills the SKU of new listings created without one. presetId null clears it (manual SKUs).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import sku_presets_api
from crossly.model.sku.update_sku_preset_default_response import UpdateSkuPresetDefaultResponse
from crossly.model.common.error import Error
from crossly.model.sku.update_sku_preset_default_request import UpdateSkuPresetDefaultRequest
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
    api_instance = sku_presets_api.SkuPresetsApi(api_client)
    update_sku_preset_default_request = UpdateSkuPresetDefaultRequest(
        preset_id="preset_id_example",
    ) # UpdateSkuPresetDefaultRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Choose the store's default SKU preset, which auto-fills the SKU of new listings created without one. presetId null clears it (manual SKUs).
        api_response = api_instance.update_sku_preset_default(update_sku_preset_default_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling SkuPresetsApi->update_sku_preset_default: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_sku_preset_default_request** | **UpdateSkuPresetDefaultRequest**|  |

### Return type

**UpdateSkuPresetDefaultResponse**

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

