# crossly.ShareImagesApi

All URIs are relative to *https://crossly.net/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_share_image_drop**](ShareImagesApi.md#get_share_image_drop) | **GET** /v1/share-images/drops/{id} | The share card (og:image) of one of yours: { kind, imageUrl, pageUrl, bucket, title, description }. The image changes only when its state bucket does (progress in tenths, tier reached, time left, sold out).
[**get_share_image_event**](ShareImagesApi.md#get_share_image_event) | **GET** /v1/share-images/events/{slug} | The share card (og:image) of one of yours: { kind, imageUrl, pageUrl, bucket, title, description }. The image changes only when its state bucket does (progress in tenths, tier reached, time left, sold out).
[**get_share_image_group_buy**](ShareImagesApi.md#get_share_image_group_buy) | **GET** /v1/share-images/group-buys/{id} | The share card (og:image) of one of yours: { kind, imageUrl, pageUrl, bucket, title, description }. The image changes only when its state bucket does (progress in tenths, tier reached, time left, sold out).
[**get_share_image_live_show**](ShareImagesApi.md#get_share_image_live_show) | **GET** /v1/share-images/live-shows/{id} | The share card (og:image) of one of yours: { kind, imageUrl, pageUrl, bucket, title, description }. The image changes only when its state bucket does (progress in tenths, tier reached, time left, sold out).


# **get_share_image_drop**
> ShareImageResponse get_share_image_drop(id)

The share card (og:image) of one of yours: { kind, imageUrl, pageUrl, bucket, title, description }. The image changes only when its state bucket does (progress in tenths, tier reached, time left, sold out).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import share_images_api
from crossly.model.common.error import Error
from crossly.model.common.share_image_response import ShareImageResponse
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
    api_instance = share_images_api.ShareImagesApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # The share card (og:image) of one of yours: { kind, imageUrl, pageUrl, bucket, title, description }. The image changes only when its state bucket does (progress in tenths, tier reached, time left, sold out).
        api_response = api_instance.get_share_image_drop(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ShareImagesApi->get_share_image_drop: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**ShareImageResponse**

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

# **get_share_image_event**
> ShareImageResponse get_share_image_event(slug)

The share card (og:image) of one of yours: { kind, imageUrl, pageUrl, bucket, title, description }. The image changes only when its state bucket does (progress in tenths, tier reached, time left, sold out).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import share_images_api
from crossly.model.common.error import Error
from crossly.model.common.share_image_response import ShareImageResponse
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
    api_instance = share_images_api.ShareImagesApi(api_client)
    slug = "slug_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # The share card (og:image) of one of yours: { kind, imageUrl, pageUrl, bucket, title, description }. The image changes only when its state bucket does (progress in tenths, tier reached, time left, sold out).
        api_response = api_instance.get_share_image_event(slug)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ShareImagesApi->get_share_image_event: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **slug** | **str**|  |

### Return type

**ShareImageResponse**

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

# **get_share_image_group_buy**
> ShareImageResponse get_share_image_group_buy(id)

The share card (og:image) of one of yours: { kind, imageUrl, pageUrl, bucket, title, description }. The image changes only when its state bucket does (progress in tenths, tier reached, time left, sold out).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import share_images_api
from crossly.model.common.error import Error
from crossly.model.common.share_image_response import ShareImageResponse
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
    api_instance = share_images_api.ShareImagesApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # The share card (og:image) of one of yours: { kind, imageUrl, pageUrl, bucket, title, description }. The image changes only when its state bucket does (progress in tenths, tier reached, time left, sold out).
        api_response = api_instance.get_share_image_group_buy(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ShareImagesApi->get_share_image_group_buy: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**ShareImageResponse**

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

# **get_share_image_live_show**
> ShareImageResponse get_share_image_live_show(id)

The share card (og:image) of one of yours: { kind, imageUrl, pageUrl, bucket, title, description }. The image changes only when its state bucket does (progress in tenths, tier reached, time left, sold out).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import share_images_api
from crossly.model.common.error import Error
from crossly.model.common.share_image_response import ShareImageResponse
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
    api_instance = share_images_api.ShareImagesApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # The share card (og:image) of one of yours: { kind, imageUrl, pageUrl, bucket, title, description }. The image changes only when its state bucket does (progress in tenths, tier reached, time left, sold out).
        api_response = api_instance.get_share_image_live_show(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ShareImagesApi->get_share_image_live_show: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**ShareImageResponse**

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

