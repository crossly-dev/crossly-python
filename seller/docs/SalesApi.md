# crossly.SalesApi

All URIs are relative to *https://crossly.net/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_sale_bulk_delete**](SalesApi.md#create_sale_bulk_delete) | **POST** /v1/sales/bulk-delete | Bulk soft-delete sales rows.
[**list_sales**](SalesApi.md#list_sales) | **GET** /v1/sales | List sales (each unique sale event).


# **create_sale_bulk_delete**
> CreateSaleBulkDeleteResponse create_sale_bulk_delete(create_sale_bulk_delete_request)

Bulk soft-delete sales rows.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import sales_api
from crossly.model.common.create_sale_bulk_delete_response import CreateSaleBulkDeleteResponse
from crossly.model.common.create_sale_bulk_delete_request import CreateSaleBulkDeleteRequest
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
    api_instance = sales_api.SalesApi(api_client)
    create_sale_bulk_delete_request = CreateSaleBulkDeleteRequest(
        ids=[
            "ids_example",
        ],
    ) # CreateSaleBulkDeleteRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Bulk soft-delete sales rows.
        api_response = api_instance.create_sale_bulk_delete(create_sale_bulk_delete_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling SalesApi->create_sale_bulk_delete: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_sale_bulk_delete_request** | **CreateSaleBulkDeleteRequest**|  |

### Return type

**CreateSaleBulkDeleteResponse**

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

# **list_sales**
> ListSalesResponse list_sales()

List sales (each unique sale event).

Each sale carries `clientReferenceId`: YOUR id for the listing that sold, as you set it on POST or PATCH /v1/listings (null when you gave none; another app’s id is never shown). Filter with ?clientReferenceId=.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import sales_api
from crossly.model.common.error import Error
from crossly.model.common.list_sales_response import ListSalesResponse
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
    api_instance = sales_api.SalesApi(api_client)
    page = 1 # int |  (optional) if omitted the server will use the default value of 1
    limit = 25 # int |  (optional) if omitted the server will use the default value of 25
    client_reference_id = "clientReferenceId_example" # str | Only rows whose listing carries this clientReferenceId of yours (your own item id, set on POST or PATCH /v1/listings). (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # List sales (each unique sale event).
        api_response = api_instance.list_sales(page=page, limit=limit, client_reference_id=client_reference_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling SalesApi->list_sales: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **page** | **int**|  | [optional] if omitted the server will use the default value of 1
 **limit** | **int**|  | [optional] if omitted the server will use the default value of 25
 **client_reference_id** | **str**| Only rows whose listing carries this clientReferenceId of yours (your own item id, set on POST or PATCH /v1/listings). | [optional]

### Return type

**ListSalesResponse**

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

