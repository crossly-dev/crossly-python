# crossly.ProductFeedsApi

All URIs are relative to *https://crossly.net/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_product_feed**](ProductFeedsApi.md#create_product_feed) | **POST** /v1/product-feeds | Create a hosted product feed in the store for a channel. Returns its secret URL.
[**create_product_feed_copy**](ProductFeedsApi.md#create_product_feed_copy) | **POST** /v1/product-feeds/{id}/copy | Copy the feed’s settings to other stores as new feeds, each with its own URL.
[**create_product_feed_refresh**](ProductFeedsApi.md#create_product_feed_refresh) | **POST** /v1/product-feeds/{id}/refresh | Drop a scheduled feed’s stored copy so the next fetch builds it fresh.
[**create_product_feed_revoke_previous**](ProductFeedsApi.md#create_product_feed_revoke_previous) | **POST** /v1/product-feeds/{id}/revoke-previous | End a rotation’s grace window now: the previous URL stops answering.
[**create_product_feed_rotate**](ProductFeedsApi.md#create_product_feed_rotate) | **POST** /v1/product-feeds/{id}/rotate | Give the feed a new secret URL. The old URL keeps answering for graceHours (default: the feed’s setting; 0 &#x3D; stops at once).
[**delete_product_feed**](ProductFeedsApi.md#delete_product_feed) | **DELETE** /v1/product-feeds/{id} | Delete a feed. Its URL stops answering immediately.
[**delete_product_feed_item**](ProductFeedsApi.md#delete_product_feed_item) | **DELETE** /v1/product-feeds/{id}/items/{listingId} | Remove one listing’s override from this feed.
[**get_product_feed**](ProductFeedsApi.md#get_product_feed) | **GET** /v1/product-feeds/{id} | One feed: its settings, URLs, store and domain, and when it was last fetched and by whom.
[**get_product_feed_fetch**](ProductFeedsApi.md#get_product_feed_fetch) | **GET** /v1/product-feeds/{id}/fetches | Who fetched the feed and when (90 days): the channel, status, served from copy or live, item count, size.
[**get_product_feed_issue**](ProductFeedsApi.md#get_product_feed_issue) | **GET** /v1/product-feeds/{id}/issues | The feed’s flagged items one page at a time, by issue code and severity. Pass nextCursor back as after.
[**get_product_feed_item**](ProductFeedsApi.md#get_product_feed_item) | **GET** /v1/product-feeds/{id}/items | The feed’s per-item overrides (title, GTIN, category, custom labels… for this feed only).
[**get_product_feed_preview**](ProductFeedsApi.md#get_product_feed_preview) | **GET** /v1/product-feeds/{id}/preview | A page of the feed exactly as the channel reads it: every column per item, and the raw document text.
[**get_product_feed_report**](ProductFeedsApi.md#get_product_feed_report) | **GET** /v1/product-feeds/{id}/report | Validate a feed: counts per issue, items with errors (held back) and warnings (sent, limited reach), sample items, store domain and currency.
[**list_product_feeds**](ProductFeedsApi.md#list_product_feeds) | **GET** /v1/product-feeds | List the store’s hosted product feeds (Google, Meta, TikTok, Pinterest, Bing, Snapchat, RSS/Atom, JSON, CSV) with their URLs and last-fetch stats.
[**update_product_feed**](ProductFeedsApi.md#update_product_feed) | **PATCH** /v1/product-feeds/{id} | Edit a feed: name, format, on/paused, which listings (filters), field mapping, currency and region, images, UTM, refresh schedule.
[**update_product_feed_item**](ProductFeedsApi.md#update_product_feed_item) | **PUT** /v1/product-feeds/{id}/items/{listingId} | Set one listing’s override in this feed (the listing itself is unchanged). All fields empty removes it.


# **create_product_feed**
> ListProductFeedsItem create_product_feed(create_product_feed_request)

Create a hosted product feed in the store for a channel. Returns its secret URL.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import product_feeds_api
from crossly.model.product.list_product_feeds_item import ListProductFeedsItem
from crossly.model.common.error import Error
from crossly.model.product.create_product_feed_request import CreateProductFeedRequest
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
    api_instance = product_feeds_api.ProductFeedsApi(api_client)
    create_product_feed_request = CreateProductFeedRequest(
        channel="json",
        name="name_example",
        format="json",
        enabled=True,
        filters=CreateProductFeedRequestFilters(
            include_categories=[
                "include_categories_example",
            ],
            exclude_categories=[
                "exclude_categories_example",
            ],
            include_brands=[
                "include_brands_example",
            ],
            exclude_brands=[
                "exclude_brands_example",
            ],
            include_tags=[
                "include_tags_example",
            ],
            exclude_tags=[
                "exclude_tags_example",
            ],
            include_listing_ids=[
                "include_listing_ids_example",
            ],
            exclude_listing_ids=[
                "exclude_listing_ids_example",
            ],
            min_price=3.14,
            max_price=3.14,
            include_out_of_stock=True,
            min_quantity=3.14,
            statuses=[
                CreateProductFeedRequestFiltersStatusesItem("out_of_stock"),
            ],
            conditions=[
                CreateProductFeedRequestFiltersConditionsItem("new"),
            ],
            on_platforms=[
                "on_platforms_example",
            ],
            not_on_platforms=[
                "not_on_platforms_example",
            ],
            listed_within_days=3.14,
        ),
        settings=CreateProductFeedRequestSettings(
            fallback_brand="fallback_brand_example",
            id_prefix="id_prefix_example",
            field_map={
                "key": None,
            },
            default_google_category="default_google_category_example",
            columns=[
                "columns_example",
            ],
            currency="currency_example",
            target_country="target_country_example",
            language="language_example",
            shipping=[
                ListProductFeedsItemSettingsShipping(
                    country="country_example",
                    region="region_example",
                    service="service_example",
                    price=3.14,
                ),
            ],
            images=CreateProductFeedRequestSettingsImages(
                primary_index=3.14,
                max_additional=3.14,
                skip_videos=True,
            ),
            utm=CreateProductFeedRequestSettingsUtm(
                enabled=True,
                source="source_example",
                medium="medium_example",
                campaign="campaign_example",
                content="content_example",
                term="term_example",
            ),
            refresh=CreateProductFeedRequestSettingsRefresh(
                mode="mode_example",
                every_hours=None,
            ),
            rotation_grace_hours=3.14,
        ),
    ) # CreateProductFeedRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Create a hosted product feed in the store for a channel. Returns its secret URL.
        api_response = api_instance.create_product_feed(create_product_feed_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ProductFeedsApi->create_product_feed: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_product_feed_request** | **CreateProductFeedRequest**|  |

### Return type

**ListProductFeedsItem**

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

# **create_product_feed_copy**
> CreateProductFeedCopyResponse create_product_feed_copy(id, create_product_feed_copy_request)

Copy the feed’s settings to other stores as new feeds, each with its own URL.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import product_feeds_api
from crossly.model.product.create_product_feed_copy_request import CreateProductFeedCopyRequest
from crossly.model.common.error import Error
from crossly.model.product.create_product_feed_copy_response import CreateProductFeedCopyResponse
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
    api_instance = product_feeds_api.ProductFeedsApi(api_client)
    id = "id_example" # str | 
    create_product_feed_copy_request = CreateProductFeedCopyRequest(
        storefront_ids=[
            "storefront_ids_example",
        ],
    ) # CreateProductFeedCopyRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Copy the feed’s settings to other stores as new feeds, each with its own URL.
        api_response = api_instance.create_product_feed_copy(id, create_product_feed_copy_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ProductFeedsApi->create_product_feed_copy: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_product_feed_copy_request** | **CreateProductFeedCopyRequest**|  |

### Return type

**CreateProductFeedCopyResponse**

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

# **create_product_feed_refresh**
> ListProductFeedsItem create_product_feed_refresh(id)

Drop a scheduled feed’s stored copy so the next fetch builds it fresh.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import product_feeds_api
from crossly.model.product.list_product_feeds_item import ListProductFeedsItem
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
    api_instance = product_feeds_api.ProductFeedsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Drop a scheduled feed’s stored copy so the next fetch builds it fresh.
        api_response = api_instance.create_product_feed_refresh(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ProductFeedsApi->create_product_feed_refresh: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**ListProductFeedsItem**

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

# **create_product_feed_revoke_previous**
> ListProductFeedsItem create_product_feed_revoke_previous(id)

End a rotation’s grace window now: the previous URL stops answering.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import product_feeds_api
from crossly.model.product.list_product_feeds_item import ListProductFeedsItem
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
    api_instance = product_feeds_api.ProductFeedsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # End a rotation’s grace window now: the previous URL stops answering.
        api_response = api_instance.create_product_feed_revoke_previous(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ProductFeedsApi->create_product_feed_revoke_previous: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**ListProductFeedsItem**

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

# **create_product_feed_rotate**
> ListProductFeedsItem create_product_feed_rotate(id)

Give the feed a new secret URL. The old URL keeps answering for graceHours (default: the feed’s setting; 0 = stops at once).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import product_feeds_api
from crossly.model.product.create_product_feed_rotate_request import CreateProductFeedRotateRequest
from crossly.model.product.list_product_feeds_item import ListProductFeedsItem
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
    api_instance = product_feeds_api.ProductFeedsApi(api_client)
    id = "id_example" # str | 
    create_product_feed_rotate_request = CreateProductFeedRotateRequest(
        grace_hours=3.14,
    ) # CreateProductFeedRotateRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Give the feed a new secret URL. The old URL keeps answering for graceHours (default: the feed’s setting; 0 = stops at once).
        api_response = api_instance.create_product_feed_rotate(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ProductFeedsApi->create_product_feed_rotate: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Give the feed a new secret URL. The old URL keeps answering for graceHours (default: the feed’s setting; 0 = stops at once).
        api_response = api_instance.create_product_feed_rotate(id, create_product_feed_rotate_request=create_product_feed_rotate_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ProductFeedsApi->create_product_feed_rotate: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_product_feed_rotate_request** | **CreateProductFeedRotateRequest**|  | [optional]

### Return type

**ListProductFeedsItem**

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

# **delete_product_feed**
> OkResponse delete_product_feed(id)

Delete a feed. Its URL stops answering immediately.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import product_feeds_api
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
    api_instance = product_feeds_api.ProductFeedsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Delete a feed. Its URL stops answering immediately.
        api_response = api_instance.delete_product_feed(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ProductFeedsApi->delete_product_feed: %s\n" % e)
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

# **delete_product_feed_item**
> OkResponse delete_product_feed_item(id, listing_id)

Remove one listing’s override from this feed.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import product_feeds_api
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
    api_instance = product_feeds_api.ProductFeedsApi(api_client)
    id = "id_example" # str | 
    listing_id = "listingId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Remove one listing’s override from this feed.
        api_response = api_instance.delete_product_feed_item(id, listing_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ProductFeedsApi->delete_product_feed_item: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **listing_id** | **str**|  |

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

# **get_product_feed**
> GetProductFeedResponse get_product_feed(id)

One feed: its settings, URLs, store and domain, and when it was last fetched and by whom.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import product_feeds_api
from crossly.model.product.get_product_feed_response import GetProductFeedResponse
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
    api_instance = product_feeds_api.ProductFeedsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # One feed: its settings, URLs, store and domain, and when it was last fetched and by whom.
        api_response = api_instance.get_product_feed(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ProductFeedsApi->get_product_feed: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetProductFeedResponse**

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

# **get_product_feed_fetch**
> GetProductFeedFetchResponse get_product_feed_fetch(id)

Who fetched the feed and when (90 days): the channel, status, served from copy or live, item count, size.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import product_feeds_api
from crossly.model.common.error import Error
from crossly.model.product.get_product_feed_fetch_response import GetProductFeedFetchResponse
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
    api_instance = product_feeds_api.ProductFeedsApi(api_client)
    id = "id_example" # str | 
    before = dateutil_parser('1970-01-01T00:00:00.00Z') # datetime |  (optional)
    limit = 1 # int |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Who fetched the feed and when (90 days): the channel, status, served from copy or live, item count, size.
        api_response = api_instance.get_product_feed_fetch(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ProductFeedsApi->get_product_feed_fetch: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Who fetched the feed and when (90 days): the channel, status, served from copy or live, item count, size.
        api_response = api_instance.get_product_feed_fetch(id, before=before, limit=limit)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ProductFeedsApi->get_product_feed_fetch: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **before** | **datetime**|  | [optional]
 **limit** | **int**|  | [optional]

### Return type

**GetProductFeedFetchResponse**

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

# **get_product_feed_issue**
> GetProductFeedIssueResponse get_product_feed_issue(id)

The feed’s flagged items one page at a time, by issue code and severity. Pass nextCursor back as after.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import product_feeds_api
from crossly.model.product.get_product_feed_issue_response import GetProductFeedIssueResponse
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
    api_instance = product_feeds_api.ProductFeedsApi(api_client)
    id = "id_example" # str | 
    code = "code_example" # str |  (optional)
    severity = "error" # str |  (optional)
    after = "after_example" # str |  (optional)
    limit = 1 # int |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # The feed’s flagged items one page at a time, by issue code and severity. Pass nextCursor back as after.
        api_response = api_instance.get_product_feed_issue(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ProductFeedsApi->get_product_feed_issue: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # The feed’s flagged items one page at a time, by issue code and severity. Pass nextCursor back as after.
        api_response = api_instance.get_product_feed_issue(id, code=code, severity=severity, after=after, limit=limit)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ProductFeedsApi->get_product_feed_issue: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **code** | **str**|  | [optional]
 **severity** | **str**|  | [optional]
 **after** | **str**|  | [optional]
 **limit** | **int**|  | [optional]

### Return type

**GetProductFeedIssueResponse**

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

# **get_product_feed_item**
> GetProductFeedItemResponse get_product_feed_item(id)

The feed’s per-item overrides (title, GTIN, category, custom labels… for this feed only).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import product_feeds_api
from crossly.model.product.get_product_feed_item_response import GetProductFeedItemResponse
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
    api_instance = product_feeds_api.ProductFeedsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # The feed’s per-item overrides (title, GTIN, category, custom labels… for this feed only).
        api_response = api_instance.get_product_feed_item(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ProductFeedsApi->get_product_feed_item: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetProductFeedItemResponse**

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

# **get_product_feed_preview**
> GetProductFeedPreviewResponse get_product_feed_preview(id)

A page of the feed exactly as the channel reads it: every column per item, and the raw document text.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import product_feeds_api
from crossly.model.common.error import Error
from crossly.model.product.get_product_feed_preview_response import GetProductFeedPreviewResponse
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
    api_instance = product_feeds_api.ProductFeedsApi(api_client)
    id = "id_example" # str | 
    format = "xml" # str |  (optional)
    after = "after_example" # str |  (optional)
    limit = 1 # int |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # A page of the feed exactly as the channel reads it: every column per item, and the raw document text.
        api_response = api_instance.get_product_feed_preview(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ProductFeedsApi->get_product_feed_preview: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # A page of the feed exactly as the channel reads it: every column per item, and the raw document text.
        api_response = api_instance.get_product_feed_preview(id, format=format, after=after, limit=limit)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ProductFeedsApi->get_product_feed_preview: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **format** | **str**|  | [optional]
 **after** | **str**|  | [optional]
 **limit** | **int**|  | [optional]

### Return type

**GetProductFeedPreviewResponse**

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

# **get_product_feed_report**
> GetProductFeedReportResponse get_product_feed_report(id)

Validate a feed: counts per issue, items with errors (held back) and warnings (sent, limited reach), sample items, store domain and currency.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import product_feeds_api
from crossly.model.product.get_product_feed_report_response import GetProductFeedReportResponse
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
    api_instance = product_feeds_api.ProductFeedsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Validate a feed: counts per issue, items with errors (held back) and warnings (sent, limited reach), sample items, store domain and currency.
        api_response = api_instance.get_product_feed_report(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ProductFeedsApi->get_product_feed_report: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetProductFeedReportResponse**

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

# **list_product_feeds**
> ListProductFeedsResponse list_product_feeds()

List the store’s hosted product feeds (Google, Meta, TikTok, Pinterest, Bing, Snapchat, RSS/Atom, JSON, CSV) with their URLs and last-fetch stats.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import product_feeds_api
from crossly.model.common.error import Error
from crossly.model.product.list_product_feeds_response import ListProductFeedsResponse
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
    api_instance = product_feeds_api.ProductFeedsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # List the store’s hosted product feeds (Google, Meta, TikTok, Pinterest, Bing, Snapchat, RSS/Atom, JSON, CSV) with their URLs and last-fetch stats.
        api_response = api_instance.list_product_feeds()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ProductFeedsApi->list_product_feeds: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListProductFeedsResponse**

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

# **update_product_feed**
> ListProductFeedsItem update_product_feed(id, update_product_feed_request)

Edit a feed: name, format, on/paused, which listings (filters), field mapping, currency and region, images, UTM, refresh schedule.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import product_feeds_api
from crossly.model.product.update_product_feed_request import UpdateProductFeedRequest
from crossly.model.product.list_product_feeds_item import ListProductFeedsItem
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
    api_instance = product_feeds_api.ProductFeedsApi(api_client)
    id = "id_example" # str | 
    update_product_feed_request = UpdateProductFeedRequest(
        name="name_example",
        format="json",
        enabled=True,
        filters=CreateProductFeedRequestFilters(
            include_categories=[
                "include_categories_example",
            ],
            exclude_categories=[
                "exclude_categories_example",
            ],
            include_brands=[
                "include_brands_example",
            ],
            exclude_brands=[
                "exclude_brands_example",
            ],
            include_tags=[
                "include_tags_example",
            ],
            exclude_tags=[
                "exclude_tags_example",
            ],
            include_listing_ids=[
                "include_listing_ids_example",
            ],
            exclude_listing_ids=[
                "exclude_listing_ids_example",
            ],
            min_price=3.14,
            max_price=3.14,
            include_out_of_stock=True,
            min_quantity=3.14,
            statuses=[
                CreateProductFeedRequestFiltersStatusesItem("out_of_stock"),
            ],
            conditions=[
                CreateProductFeedRequestFiltersConditionsItem("new"),
            ],
            on_platforms=[
                "on_platforms_example",
            ],
            not_on_platforms=[
                "not_on_platforms_example",
            ],
            listed_within_days=3.14,
        ),
        settings=CreateProductFeedRequestSettings(
            fallback_brand="fallback_brand_example",
            id_prefix="id_prefix_example",
            field_map={
                "key": None,
            },
            default_google_category="default_google_category_example",
            columns=[
                "columns_example",
            ],
            currency="currency_example",
            target_country="target_country_example",
            language="language_example",
            shipping=[
                ListProductFeedsItemSettingsShipping(
                    country="country_example",
                    region="region_example",
                    service="service_example",
                    price=3.14,
                ),
            ],
            images=CreateProductFeedRequestSettingsImages(
                primary_index=3.14,
                max_additional=3.14,
                skip_videos=True,
            ),
            utm=CreateProductFeedRequestSettingsUtm(
                enabled=True,
                source="source_example",
                medium="medium_example",
                campaign="campaign_example",
                content="content_example",
                term="term_example",
            ),
            refresh=CreateProductFeedRequestSettingsRefresh(
                mode="mode_example",
                every_hours=None,
            ),
            rotation_grace_hours=3.14,
        ),
    ) # UpdateProductFeedRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Edit a feed: name, format, on/paused, which listings (filters), field mapping, currency and region, images, UTM, refresh schedule.
        api_response = api_instance.update_product_feed(id, update_product_feed_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ProductFeedsApi->update_product_feed: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_product_feed_request** | **UpdateProductFeedRequest**|  |

### Return type

**ListProductFeedsItem**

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

# **update_product_feed_item**
> UpdateProductFeedItemResponse update_product_feed_item(id, listing_id, update_product_feed_item_request)

Set one listing’s override in this feed (the listing itself is unchanged). All fields empty removes it.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import product_feeds_api
from crossly.model.product.update_product_feed_item_request import UpdateProductFeedItemRequest
from crossly.model.product.update_product_feed_item_response import UpdateProductFeedItemResponse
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
    api_instance = product_feeds_api.ProductFeedsApi(api_client)
    id = "id_example" # str | 
    listing_id = "listingId_example" # str | 
    update_product_feed_item_request = UpdateProductFeedItemRequest(
        title="title_example",
        description="description_example",
        brand="brand_example",
        gtin="gtin_example",
        mpn="mpn_example",
        google_product_category="google_product_category_example",
        condition="new",
        custom_label0="custom_label0_example",
        custom_label1="custom_label1_example",
        custom_label2="custom_label2_example",
        custom_label3="custom_label3_example",
        custom_label4="custom_label4_example",
    ) # UpdateProductFeedItemRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Set one listing’s override in this feed (the listing itself is unchanged). All fields empty removes it.
        api_response = api_instance.update_product_feed_item(id, listing_id, update_product_feed_item_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ProductFeedsApi->update_product_feed_item: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **listing_id** | **str**|  |
 **update_product_feed_item_request** | **UpdateProductFeedItemRequest**|  |

### Return type

**UpdateProductFeedItemResponse**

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

