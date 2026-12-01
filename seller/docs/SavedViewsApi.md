# crossly.SavedViewsApi

All URIs are relative to *https://crossly.net/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_saved_view**](SavedViewsApi.md#create_saved_view) | **POST** /v1/saved-views | Create a saved view in the store (private or shared, optionally pinned).
[**delete_saved_view**](SavedViewsApi.md#delete_saved_view) | **DELETE** /v1/saved-views/{id} | Delete a saved view.
[**list_saved_views**](SavedViewsApi.md#list_saved_views) | **GET** /v1/saved-views | List the seller&#39;s saved views in the store (private ones of the caller + the store&#39;s shared ones).
[**update_saved_view**](SavedViewsApi.md#update_saved_view) | **PATCH** /v1/saved-views/{id} | Update a saved view, or set it as your default.


# **create_saved_view**
> ListSavedViewsItem create_saved_view(create_saved_view_request)

Create a saved view in the store (private or shared, optionally pinned).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import saved_views_api
from crossly.model.saved.create_saved_view_request import CreateSavedViewRequest
from crossly.model.common.error import Error
from crossly.model.saved.list_saved_views_item import ListSavedViewsItem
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
    api_instance = saved_views_api.SavedViewsApi(api_client)
    create_saved_view_request = CreateSavedViewRequest(
        resource="sales",
        name="name_example",
        filters={
            "key": None,
        },
        view_mode="view_mode_example",
        layout=CreateSavedViewRequestLayout(
            columns=[
                "columns_example",
            ],
            photo=True,
            density="compact",
            mobile_meta=[
                CreateSavedViewRequestLayoutMobileMetaItem("updated_at"),
            ],
        ),
        is_default=True,
        visibility="private",
        pinned=True,
    ) # CreateSavedViewRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Create a saved view in the store (private or shared, optionally pinned).
        api_response = api_instance.create_saved_view(create_saved_view_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling SavedViewsApi->create_saved_view: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_saved_view_request** | **CreateSavedViewRequest**|  |

### Return type

**ListSavedViewsItem**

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

# **delete_saved_view**
> OkResponse delete_saved_view(id)

Delete a saved view.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import saved_views_api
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
    api_instance = saved_views_api.SavedViewsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Delete a saved view.
        api_response = api_instance.delete_saved_view(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling SavedViewsApi->delete_saved_view: %s\n" % e)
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

# **list_saved_views**
> ListSavedViewsResponse list_saved_views()

List the seller's saved views in the store (private ones of the caller + the store's shared ones).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import saved_views_api
from crossly.model.saved.list_saved_views_response import ListSavedViewsResponse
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
    api_instance = saved_views_api.SavedViewsApi(api_client)
    resource = "resource_example" # str |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # List the seller's saved views in the store (private ones of the caller + the store's shared ones).
        api_response = api_instance.list_saved_views(resource=resource)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling SavedViewsApi->list_saved_views: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **resource** | **str**|  | [optional]

### Return type

**ListSavedViewsResponse**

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

# **update_saved_view**
> ListSavedViewsItem update_saved_view(id, update_saved_view_request)

Update a saved view, or set it as your default.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import saved_views_api
from crossly.model.saved.update_saved_view_request import UpdateSavedViewRequest
from crossly.model.common.error import Error
from crossly.model.saved.list_saved_views_item import ListSavedViewsItem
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
    api_instance = saved_views_api.SavedViewsApi(api_client)
    id = "id_example" # str | 
    update_saved_view_request = UpdateSavedViewRequest(
        name="name_example",
        filters={
            "key": None,
        },
        view_mode="view_mode_example",
        layout=CreateSavedViewRequestLayout(
            columns=[
                "columns_example",
            ],
            photo=True,
            density="compact",
            mobile_meta=[
                CreateSavedViewRequestLayoutMobileMetaItem("updated_at"),
            ],
        ),
        is_default=True,
        visibility="private",
        pinned=True,
        sort_order=3.14,
    ) # UpdateSavedViewRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Update a saved view, or set it as your default.
        api_response = api_instance.update_saved_view(id, update_saved_view_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling SavedViewsApi->update_saved_view: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_saved_view_request** | **UpdateSavedViewRequest**|  |

### Return type

**ListSavedViewsItem**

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

