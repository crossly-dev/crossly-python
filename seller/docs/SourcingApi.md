# crossly.SourcingApi

All URIs are relative to *https://crossly.net/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_sourcing_link**](SourcingApi.md#create_sourcing_link) | **POST** /v1/sourcing/link | Price a retail product link: the product, its resale comps and the profit per marketplace.
[**create_sourcing_receipt**](SourcingApi.md#create_sourcing_receipt) | **POST** /v1/sourcing/receipts | Append a parsed receipt to the sourcing ledger.
[**get_sourcing_receipt**](SourcingApi.md#get_sourcing_receipt) | **GET** /v1/sourcing/receipts | List parsed sourcing receipts in this user&#39;s ledger.
[**list_sourcing_demand**](SourcingApi.md#list_sourcing_demand) | **GET** /v1/sourcing/demand | Items buyers looked for on other sites that Crossly did not have.
[**list_sourcing_demand_mine**](SourcingApi.md#list_sourcing_demand_mine) | **GET** /v1/sourcing/demand/mine | Unmet buyer demand for items you hold or have sold before.


# **create_sourcing_link**
> CreateSourcingLinkResponse create_sourcing_link(create_sourcing_link_request)

Price a retail product link: the product, its resale comps and the profit per marketplace.

Reads the product behind a store link (Amazon, Walmart, Target, Best Buy, any Shopify store, and ~190 more; other sites through their own product tags), searches the resale marketplaces for it, and returns per marketplace the median resale price, its selling fees, what you keep, and the profit against the store price. Errors use the standard envelope with error.code one of invalid_link, not_a_product_page, unsupported_store, product_not_found, store_unavailable.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import sourcing_api
from crossly.model.sourcing.create_sourcing_link_response import CreateSourcingLinkResponse
from crossly.model.common.error import Error
from crossly.model.sourcing.create_sourcing_link_request import CreateSourcingLinkRequest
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
    api_instance = sourcing_api.SourcingApi(api_client)
    create_sourcing_link_request = CreateSourcingLinkRequest(
        url="url_example",
    ) # CreateSourcingLinkRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Price a retail product link: the product, its resale comps and the profit per marketplace.
        api_response = api_instance.create_sourcing_link(create_sourcing_link_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling SourcingApi->create_sourcing_link: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_sourcing_link_request** | **CreateSourcingLinkRequest**|  |

### Return type

**CreateSourcingLinkResponse**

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

# **create_sourcing_receipt**
> CreateSourcingReceiptResponse create_sourcing_receipt(create_sourcing_receipt_request)

Append a parsed receipt to the sourcing ledger.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import sourcing_api
from crossly.model.common.error import Error
from crossly.model.sourcing.create_sourcing_receipt_response import CreateSourcingReceiptResponse
from crossly.model.sourcing.create_sourcing_receipt_request import CreateSourcingReceiptRequest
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
    api_instance = sourcing_api.SourcingApi(api_client)
    create_sourcing_receipt_request = CreateSourcingReceiptRequest(
        vendor="vendor_example",
        date_iso="date_iso_example",
        items=[
            CreateSourcingReceiptRequestItems(
                description="description_example",
                price_cents=None,
            ),
        ],
        source_image_url="source_image_url_example",
    ) # CreateSourcingReceiptRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Append a parsed receipt to the sourcing ledger.
        api_response = api_instance.create_sourcing_receipt(create_sourcing_receipt_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling SourcingApi->create_sourcing_receipt: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_sourcing_receipt_request** | **CreateSourcingReceiptRequest**|  |

### Return type

**CreateSourcingReceiptResponse**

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

# **get_sourcing_receipt**
> GetSourcingReceiptResponse get_sourcing_receipt()

List parsed sourcing receipts in this user's ledger.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import sourcing_api
from crossly.model.common.error import Error
from crossly.model.sourcing.get_sourcing_receipt_response import GetSourcingReceiptResponse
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
    api_instance = sourcing_api.SourcingApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # List parsed sourcing receipts in this user's ledger.
        api_response = api_instance.get_sourcing_receipt()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling SourcingApi->get_sourcing_receipt: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetSourcingReceiptResponse**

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

# **list_sourcing_demand**
> ListSourcingDemandResponse list_sourcing_demand()

Items buyers looked for on other sites that Crossly did not have.

Aggregate demand observed by the Scout extension, ranked by MISSES — the times somebody asked and we had nothing. `medianPageCents` is what the retailers were charging, which is the number to source against. Anonymous in every case; there is no per-buyer view of this.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import sourcing_api
from crossly.model.common.error import Error
from crossly.model.sourcing.list_sourcing_demand_response import ListSourcingDemandResponse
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
    api_instance = sourcing_api.SourcingApi(api_client)
    days = 30 # int |  (optional) if omitted the server will use the default value of 30
    min_looks = 3 # int |  (optional) if omitted the server will use the default value of 3
    limit = 50 # int |  (optional) if omitted the server will use the default value of 50

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Items buyers looked for on other sites that Crossly did not have.
        api_response = api_instance.list_sourcing_demand(days=days, min_looks=min_looks, limit=limit)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling SourcingApi->list_sourcing_demand: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **days** | **int**|  | [optional] if omitted the server will use the default value of 30
 **min_looks** | **int**|  | [optional] if omitted the server will use the default value of 3
 **limit** | **int**|  | [optional] if omitted the server will use the default value of 50

### Return type

**ListSourcingDemandResponse**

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

# **list_sourcing_demand_mine**
> ListSourcingDemandMineResponse list_sourcing_demand_mine()

Unmet buyer demand for items you hold or have sold before.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import sourcing_api
from crossly.model.common.error import Error
from crossly.model.sourcing.list_sourcing_demand_mine_response import ListSourcingDemandMineResponse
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
    api_instance = sourcing_api.SourcingApi(api_client)
    days = 60 # int |  (optional) if omitted the server will use the default value of 60
    min_lookers = 2 # int |  (optional) if omitted the server will use the default value of 2
    limit = 25 # int |  (optional) if omitted the server will use the default value of 25

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Unmet buyer demand for items you hold or have sold before.
        api_response = api_instance.list_sourcing_demand_mine(days=days, min_lookers=min_lookers, limit=limit)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling SourcingApi->list_sourcing_demand_mine: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **days** | **int**|  | [optional] if omitted the server will use the default value of 60
 **min_lookers** | **int**|  | [optional] if omitted the server will use the default value of 2
 **limit** | **int**|  | [optional] if omitted the server will use the default value of 25

### Return type

**ListSourcingDemandMineResponse**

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

