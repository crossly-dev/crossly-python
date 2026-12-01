# crossly.StoreSettingsApi

All URIs are relative to *https://crossly.net/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_store_setting_copy**](StoreSettingsApi.md#create_store_setting_copy) | **POST** /v1/store-settings/copy | Copy settings (policies, shipping, listing defaults, product feeds, …) from one of your stores to others.
[**create_store_setting_import**](StoreSettingsApi.md#create_store_setting_import) | **POST** /v1/store-settings/import | Import a settings file (from the export) into one of your stores.
[**create_store_setting_import_preview**](StoreSettingsApi.md#create_store_setting_import_preview) | **POST** /v1/store-settings/import/preview | Preview importing a settings file into one of your stores: per group, rows to add, overwrite, skip and remove.
[**get_store_setting_copy_preview**](StoreSettingsApi.md#get_store_setting_copy_preview) | **GET** /v1/store-settings/copy/preview | Preview copying settings from one of your stores to others: per store and group, rows to add, overwrite, skip and remove.
[**get_store_setting_export**](StoreSettingsApi.md#get_store_setting_export) | **GET** /v1/store-settings/export | Export one of your stores’ settings (policies, shipping, listing defaults, product feeds, …) as a JSON file.


# **create_store_setting_copy**
> CreateStoreSettingCopyResponse create_store_setting_copy(create_store_setting_copy_request)

Copy settings (policies, shipping, listing defaults, product feeds, …) from one of your stores to others.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import store_settings_api
from crossly.model.store.create_store_setting_copy_request import CreateStoreSettingCopyRequest
from crossly.model.common.error import Error
from crossly.model.store.create_store_setting_copy_response import CreateStoreSettingCopyResponse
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
    api_instance = store_settings_api.StoreSettingsApi(api_client)
    create_store_setting_copy_request = CreateStoreSettingCopyRequest(
        from_storefront_id="from_storefront_id_example",
        to_storefront_ids=[
            "to_storefront_ids_example",
        ],
        families=None,
        mode="merge",
    ) # CreateStoreSettingCopyRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Copy settings (policies, shipping, listing defaults, product feeds, …) from one of your stores to others.
        api_response = api_instance.create_store_setting_copy(create_store_setting_copy_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StoreSettingsApi->create_store_setting_copy: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_store_setting_copy_request** | **CreateStoreSettingCopyRequest**|  |

### Return type

**CreateStoreSettingCopyResponse**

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

# **create_store_setting_import**
> CreateStoreSettingImportResponse create_store_setting_import(create_store_setting_import_request)

Import a settings file (from the export) into one of your stores.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import store_settings_api
from crossly.model.store.create_store_setting_import_response import CreateStoreSettingImportResponse
from crossly.model.common.error import Error
from crossly.model.store.create_store_setting_import_request import CreateStoreSettingImportRequest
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
    api_instance = store_settings_api.StoreSettingsApi(api_client)
    create_store_setting_import_request = CreateStoreSettingImportRequest(
        storefront_id="storefront_id_example",
        document=CreateStoreSettingImportRequestDocument(
            format="crossly.store-settings",
            version=1,
            exported_at="exported_at_example",
            store=CreateStoreSettingImportRequestDocumentStore(
                name="name_example",
            ),
            families={},
        ),
        families=None,
        mode="merge",
    ) # CreateStoreSettingImportRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Import a settings file (from the export) into one of your stores.
        api_response = api_instance.create_store_setting_import(create_store_setting_import_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StoreSettingsApi->create_store_setting_import: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_store_setting_import_request** | **CreateStoreSettingImportRequest**|  |

### Return type

**CreateStoreSettingImportResponse**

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

# **create_store_setting_import_preview**
> CreateStoreSettingImportResponse create_store_setting_import_preview(create_store_setting_import_request)

Preview importing a settings file into one of your stores: per group, rows to add, overwrite, skip and remove.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import store_settings_api
from crossly.model.store.create_store_setting_import_response import CreateStoreSettingImportResponse
from crossly.model.common.error import Error
from crossly.model.store.create_store_setting_import_request import CreateStoreSettingImportRequest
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
    api_instance = store_settings_api.StoreSettingsApi(api_client)
    create_store_setting_import_request = CreateStoreSettingImportRequest(
        storefront_id="storefront_id_example",
        document=CreateStoreSettingImportRequestDocument(
            format="crossly.store-settings",
            version=1,
            exported_at="exported_at_example",
            store=CreateStoreSettingImportRequestDocumentStore(
                name="name_example",
            ),
            families={},
        ),
        families=None,
        mode="merge",
    ) # CreateStoreSettingImportRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Preview importing a settings file into one of your stores: per group, rows to add, overwrite, skip and remove.
        api_response = api_instance.create_store_setting_import_preview(create_store_setting_import_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StoreSettingsApi->create_store_setting_import_preview: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_store_setting_import_request** | **CreateStoreSettingImportRequest**|  |

### Return type

**CreateStoreSettingImportResponse**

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

# **get_store_setting_copy_preview**
> CreateStoreSettingCopyResponse get_store_setting_copy_preview(from_storefront_id, to_storefront_ids)

Preview copying settings from one of your stores to others: per store and group, rows to add, overwrite, skip and remove.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import store_settings_api
from crossly.model.common.error import Error
from crossly.model.store.create_store_setting_copy_response import CreateStoreSettingCopyResponse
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
    api_instance = store_settings_api.StoreSettingsApi(api_client)
    from_storefront_id = "fromStorefrontId_example" # str | 
    to_storefront_ids = "toStorefrontIds_example" # str | Target store ids, comma-separated (at most 50).
    families = "families_example" # str | Comma-separated groups, or 'all' (default). (optional)
    mode = "merge" # str |  (optional) if omitted the server will use the default value of "merge"

    # example passing only required values which don't have defaults set
    try:
        # Preview copying settings from one of your stores to others: per store and group, rows to add, overwrite, skip and remove.
        api_response = api_instance.get_store_setting_copy_preview(from_storefront_id, to_storefront_ids)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StoreSettingsApi->get_store_setting_copy_preview: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Preview copying settings from one of your stores to others: per store and group, rows to add, overwrite, skip and remove.
        api_response = api_instance.get_store_setting_copy_preview(from_storefront_id, to_storefront_ids, families=families, mode=mode)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StoreSettingsApi->get_store_setting_copy_preview: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **from_storefront_id** | **str**|  |
 **to_storefront_ids** | **str**| Target store ids, comma-separated (at most 50). |
 **families** | **str**| Comma-separated groups, or &#39;all&#39; (default). | [optional]
 **mode** | **str**|  | [optional] if omitted the server will use the default value of "merge"

### Return type

**CreateStoreSettingCopyResponse**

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

# **get_store_setting_export**
> GetStoreSettingExportResponse get_store_setting_export(storefront_id)

Export one of your stores’ settings (policies, shipping, listing defaults, product feeds, …) as a JSON file.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import store_settings_api
from crossly.model.store.get_store_setting_export_response import GetStoreSettingExportResponse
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
    api_instance = store_settings_api.StoreSettingsApi(api_client)
    storefront_id = "storefrontId_example" # str | 
    families = "families_example" # str | Comma-separated groups, or 'all' (default). (optional)

    # example passing only required values which don't have defaults set
    try:
        # Export one of your stores’ settings (policies, shipping, listing defaults, product feeds, …) as a JSON file.
        api_response = api_instance.get_store_setting_export(storefront_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StoreSettingsApi->get_store_setting_export: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Export one of your stores’ settings (policies, shipping, listing defaults, product feeds, …) as a JSON file.
        api_response = api_instance.get_store_setting_export(storefront_id, families=families)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StoreSettingsApi->get_store_setting_export: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **storefront_id** | **str**|  |
 **families** | **str**| Comma-separated groups, or &#39;all&#39; (default). | [optional]

### Return type

**GetStoreSettingExportResponse**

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

