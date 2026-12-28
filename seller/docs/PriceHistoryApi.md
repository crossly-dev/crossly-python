# crossly.PriceHistoryApi

All URIs are relative to *https://crossly.net/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_price_list**](PriceHistoryApi.md#create_price_list) | **POST** /v1/price-lists | Create a watch list (a named group of your watches).
[**create_price_list_import**](PriceHistoryApi.md#create_price_list_import) | **POST** /v1/price-lists/import | Watch many items at once from pasted barcodes, product keys or store links (up to 100).
[**create_price_list_watch**](PriceHistoryApi.md#create_price_list_watch) | **POST** /v1/price-lists/{id}/watches | Put watches in a list.
[**create_price_match**](PriceHistoryApi.md#create_price_match) | **POST** /v1/price-matches/{id} | Answer a \&quot;same item?\&quot; suggestion: confirm merges the two products&#39; histories, reject drops it.
[**create_price_watch**](PriceHistoryApi.md#create_price_watch) | **POST** /v1/price-watches | Watch an item: track its price and optionally set a target price and a note.
[**create_price_watch_rule**](PriceHistoryApi.md#create_price_watch_rule) | **POST** /v1/price-watches/{id}/rules | Add an alert rule to a watch (price at or below / above, % drop, back in stock, out of stock, profit).
[**delete_price_alert_rule**](PriceHistoryApi.md#delete_price_alert_rule) | **DELETE** /v1/price-alert-rules/{ruleId} | Delete an alert rule.
[**delete_price_list**](PriceHistoryApi.md#delete_price_list) | **DELETE** /v1/price-lists/{id} | Delete a watch list (its watches stay watched).
[**delete_price_list_watch**](PriceHistoryApi.md#delete_price_list_watch) | **DELETE** /v1/price-lists/{id}/watches/{watchId} | Take a watch out of a list.
[**delete_price_watch**](PriceHistoryApi.md#delete_price_watch) | **DELETE** /v1/price-watches/{id} | Stop watching an item. Its alert rules go with it; the price history itself stays.
[**get_price_compare**](PriceHistoryApi.md#get_price_compare) | **GET** /v1/price-compare | Compare up to 4 products: best-retail series on one shared day axis plus current / lowest / average.
[**get_price_history**](PriceHistoryApi.md#get_price_history) | **GET** /v1/price-history | Price history of one item: retail, resale asking and resale sold series with stats.
[**get_price_history_brand**](PriceHistoryApi.md#get_price_history_brand) | **GET** /v1/price-history/brands/{key} | One brand: products with current price, price distribution, stores, rating, product-count trend.
[**get_price_history_category**](PriceHistoryApi.md#get_price_history_category) | **GET** /v1/price-history/categories | The category tree per store, with the ranked lists (bestsellers, new_releases, movers) seen per node.
[**get_price_history_category_by_key**](PriceHistoryApi.md#get_price_history_category_by_key) | **GET** /v1/price-history/categories/{source}/{key} | Latest best-sellers / new-releases / movers snapshot of a category, with position changes.
[**get_price_history_category_rank**](PriceHistoryApi.md#get_price_history_category_rank) | **GET** /v1/price-history/category-ranks | A product&#39;s position history in every best-seller / new-release / movers list it appeared in.
[**get_price_history_depth**](PriceHistoryApi.md#get_price_history_depth) | **GET** /v1/price-history/depth | Typed price series, metric series and Keepa-style stats for one product.
[**get_price_history_fact**](PriceHistoryApi.md#get_price_history_fact) | **GET** /v1/price-history/facts | Canonical product facts merged across stores, with the source of each field.
[**get_price_history_fact_lookup**](PriceHistoryApi.md#get_price_history_fact_lookup) | **GET** /v1/price-history/facts/lookup | A listing-ready draft for a barcode, brand + MPN or store product link.
[**get_price_history_offer**](PriceHistoryApi.md#get_price_history_offer) | **GET** /v1/price-history/offers | Current offers for a product: sellers by condition and fulfilment, buy box flagged.
[**get_price_history_seller**](PriceHistoryApi.md#get_price_history_seller) | **GET** /v1/price-history/sellers/{source}/{key} | A public marketplace seller: name, rating and how many products it offers.
[**get_price_history_seller_storefront**](PriceHistoryApi.md#get_price_history_seller_storefront) | **GET** /v1/price-history/sellers/{source}/{key}/storefront | A seller storefront: latest catalog snapshot, product-count and rating history.
[**get_price_list_export**](PriceHistoryApi.md#get_price_list_export) | **GET** /v1/price-lists/export | Export your watchlist as CSV: current price, target, 30-day low and more per watch.
[**get_price_list_export_depth**](PriceHistoryApi.md#get_price_list_export_depth) | **GET** /v1/price-lists/export-depth | Export the depth data of your watched products as CSV or NDJSON.
[**list_price_deals**](PriceHistoryApi.md#list_price_deals) | **GET** /v1/price-deals | Deals feed: products whose retail price just dropped against the prior window average.
[**list_price_history_brands**](PriceHistoryApi.md#list_price_history_brands) | **GET** /v1/price-history/brands | Search and rank brands seen on store list pages.
[**list_price_history_seller_products**](PriceHistoryApi.md#list_price_history_seller_products) | **GET** /v1/price-history/sellers/{source}/{key}/products | Where a seller offers products: current price, first and last seen. Paged.
[**list_price_lists**](PriceHistoryApi.md#list_price_lists) | **GET** /v1/price-lists | Your price watch lists (up to 20) with the ids of the watches in each.
[**list_price_matches**](PriceHistoryApi.md#list_price_matches) | **GET** /v1/price-matches | Open \&quot;is this the same item?\&quot; suggestions for products on your watchlist, awaiting your decision.
[**list_price_products**](PriceHistoryApi.md#list_price_products) | **GET** /v1/price-products | Product finder: search the shared price catalog by title, brand, model or barcode.
[**list_price_store_fields**](PriceHistoryApi.md#list_price_store_fields) | **GET** /v1/price-store-fields | Price field catalog: what is tracked per store.
[**list_price_watch_rules**](PriceHistoryApi.md#list_price_watch_rules) | **GET** /v1/price-watches/{id}/rules | The alert rules on one of your price watches (up to 5 per watch).
[**list_price_watches**](PriceHistoryApi.md#list_price_watches) | **GET** /v1/price-watches | Your price watchlist (up to 200 items) with the current price, 30-day average, lows and rule count.
[**update_price_alert_rule**](PriceHistoryApi.md#update_price_alert_rule) | **PATCH** /v1/price-alert-rules/{ruleId} | Change an alert rule, or switch it off with &#x60;active: false&#x60;. The whole rule is re-validated.
[**update_price_list**](PriceHistoryApi.md#update_price_list) | **PATCH** /v1/price-lists/{id} | Rename a watch list.
[**update_price_watch**](PriceHistoryApi.md#update_price_watch) | **PATCH** /v1/price-watches/{id} | Change a watch&#39;s target price and/or note (null clears one).


# **create_price_list**
> ListPriceListsItem create_price_list(create_price_list_request)

Create a watch list (a named group of your watches).

`name` is 1 to 60 characters, unique per account ignoring case. 409 past 20 lists.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import price_history_api
from crossly.model.common.error import Error
from crossly.model.price.create_price_list_request import CreatePriceListRequest
from crossly.model.price.list_price_lists_item import ListPriceListsItem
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
    api_instance = price_history_api.PriceHistoryApi(api_client)
    create_price_list_request = CreatePriceListRequest(
        name="name_example",
    ) # CreatePriceListRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Create a watch list (a named group of your watches).
        api_response = api_instance.create_price_list(create_price_list_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->create_price_list: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_price_list_request** | **CreatePriceListRequest**|  |

### Return type

**ListPriceListsItem**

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

# **create_price_list_import**
> CreatePriceListImportResponse create_price_list_import(create_price_list_import_request)

Watch many items at once from pasted barcodes, product keys or store links (up to 100).

Pass `text` (entries separated by whitespace, commas or semicolons) or `lines`. Each entry is a barcode, a `gtin:` / `mpn:` key or an https store product link. The reply has one result per entry (`added`, `exists`, `not_found`, `invalid`, `limit`, `error`); one bad entry never fails the rest. A link or barcode Crossly has never seen is `not_found`. `listId` also puts the watches in one of your lists; `targetPriceCents` (integer cents) sets the alert price on every entry.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import price_history_api
from crossly.model.price.create_price_list_import_response import CreatePriceListImportResponse
from crossly.model.common.error import Error
from crossly.model.price.create_price_list_import_request import CreatePriceListImportRequest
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
    api_instance = price_history_api.PriceHistoryApi(api_client)
    create_price_list_import_request = CreatePriceListImportRequest(
        text="text_example",
        lines=[
            "lines_example",
        ],
        list_id="list_id_example",
        target_price_cents=3.14,
    ) # CreatePriceListImportRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Watch many items at once from pasted barcodes, product keys or store links (up to 100).
        api_response = api_instance.create_price_list_import(create_price_list_import_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->create_price_list_import: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_price_list_import_request** | **CreatePriceListImportRequest**|  |

### Return type

**CreatePriceListImportResponse**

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

# **create_price_list_watch**
> CreatePriceListWatchResponse create_price_list_watch(id, create_price_list_watch_request)

Put watches in a list.

`watchIds` are your watch ids (1 to 200). Ids that are not yours are skipped; `added` counts the new ones.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import price_history_api
from crossly.model.price.create_price_list_watch_response import CreatePriceListWatchResponse
from crossly.model.common.error import Error
from crossly.model.price.create_price_list_watch_request import CreatePriceListWatchRequest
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
    api_instance = price_history_api.PriceHistoryApi(api_client)
    id = "id_example" # str | 
    create_price_list_watch_request = CreatePriceListWatchRequest(
        watch_ids=[
            "watch_ids_example",
        ],
    ) # CreatePriceListWatchRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Put watches in a list.
        api_response = api_instance.create_price_list_watch(id, create_price_list_watch_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->create_price_list_watch: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_price_list_watch_request** | **CreatePriceListWatchRequest**|  |

### Return type

**CreatePriceListWatchResponse**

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

# **create_price_match**
> OkResponse create_price_match(id, create_price_match_request)

Answer a \"same item?\" suggestion: confirm merges the two products' histories, reject drops it.

Body `{ decision: \"confirm\" | \"reject\" }`. A suggestion already answered is a 409.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import price_history_api
from crossly.model.common.ok_response import OkResponse
from crossly.model.common.error import Error
from crossly.model.price.create_price_match_request import CreatePriceMatchRequest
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
    api_instance = price_history_api.PriceHistoryApi(api_client)
    id = "id_example" # str | 
    create_price_match_request = CreatePriceMatchRequest(
        decision="confirm",
    ) # CreatePriceMatchRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Answer a \"same item?\" suggestion: confirm merges the two products' histories, reject drops it.
        api_response = api_instance.create_price_match(id, create_price_match_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->create_price_match: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_price_match_request** | **CreatePriceMatchRequest**|  |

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

# **create_price_watch**
> CreatePriceWatchResponse create_price_watch(create_price_watch_request)

Watch an item: track its price and optionally set a target price and a note.

Name the item by `key` or `productId` (Crossly must have seen it: an unknown item is a 404). Watching an item you already watch updates its target and note (`created: false`). `targetPriceCents` is an integer in cents (null clears it). 409 past 200 watches.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import price_history_api
from crossly.model.common.error import Error
from crossly.model.price.create_price_watch_response import CreatePriceWatchResponse
from crossly.model.price.create_price_watch_request import CreatePriceWatchRequest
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
    api_instance = price_history_api.PriceHistoryApi(api_client)
    create_price_watch_request = CreatePriceWatchRequest(
        key="key_example",
        product_id="product_id_example",
        target_price_cents=3.14,
        note="note_example",
    ) # CreatePriceWatchRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Watch an item: track its price and optionally set a target price and a note.
        api_response = api_instance.create_price_watch(create_price_watch_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->create_price_watch: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_price_watch_request** | **CreatePriceWatchRequest**|  |

### Return type

**CreatePriceWatchResponse**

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

# **create_price_watch_rule**
> ListPriceWatchRulesItem create_price_watch_rule(id)

Add an alert rule to a watch (price at or below / above, % drop, back in stock, out of stock, profit).

Body: `kind` plus its threshold: `thresholdCents` (integer cents) for the price and profit kinds, `thresholdPct` (a fraction, 0.02 to 0.9) for drop_pct. Optional `series` (retail, resale_active, resale_sold), `platform`, `rearmMinutes` (60 to 43200; 0 fires once). 409 past 5 rules per watch or 500 per account.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import price_history_api
from crossly.model.price.list_price_watch_rules_item import ListPriceWatchRulesItem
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
    api_instance = price_history_api.PriceHistoryApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Add an alert rule to a watch (price at or below / above, % drop, back in stock, out of stock, profit).
        api_response = api_instance.create_price_watch_rule(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->create_price_watch_rule: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**ListPriceWatchRulesItem**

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

# **delete_price_alert_rule**
> OkResponse delete_price_alert_rule(rule_id)

Delete an alert rule.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import price_history_api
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
    api_instance = price_history_api.PriceHistoryApi(api_client)
    rule_id = "ruleId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Delete an alert rule.
        api_response = api_instance.delete_price_alert_rule(rule_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->delete_price_alert_rule: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **rule_id** | **str**|  |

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

# **delete_price_list**
> OkResponse delete_price_list(id)

Delete a watch list (its watches stay watched).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import price_history_api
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
    api_instance = price_history_api.PriceHistoryApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Delete a watch list (its watches stay watched).
        api_response = api_instance.delete_price_list(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->delete_price_list: %s\n" % e)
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

# **delete_price_list_watch**
> OkResponse delete_price_list_watch(id, watch_id)

Take a watch out of a list.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import price_history_api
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
    api_instance = price_history_api.PriceHistoryApi(api_client)
    id = "id_example" # str | 
    watch_id = "watchId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Take a watch out of a list.
        api_response = api_instance.delete_price_list_watch(id, watch_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->delete_price_list_watch: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **watch_id** | **str**|  |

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

# **delete_price_watch**
> OkResponse delete_price_watch(id)

Stop watching an item. Its alert rules go with it; the price history itself stays.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import price_history_api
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
    api_instance = price_history_api.PriceHistoryApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Stop watching an item. Its alert rules go with it; the price history itself stays.
        api_response = api_instance.delete_price_watch(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->delete_price_watch: %s\n" % e)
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

# **get_price_compare**
> GetPriceCompareResponse get_price_compare(ids)

Compare up to 4 products: best-retail series on one shared day axis plus current / lowest / average.

`ids` is a comma list of 1 to 4 product ids. `days` is 7 to 1095 (default 90). Each product has `values`, aligned with the reply `days` (null before its first read, then carried forward). Unknown product = 404. Integer cents.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import price_history_api
from crossly.model.price.get_price_compare_response import GetPriceCompareResponse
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
    api_instance = price_history_api.PriceHistoryApi(api_client)
    ids = "ids_example" # str | Comma list of product uuids, at most 4.
    days = 7 # int |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Compare up to 4 products: best-retail series on one shared day axis plus current / lowest / average.
        api_response = api_instance.get_price_compare(ids)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->get_price_compare: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Compare up to 4 products: best-retail series on one shared day axis plus current / lowest / average.
        api_response = api_instance.get_price_compare(ids, days=days)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->get_price_compare: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **ids** | **str**| Comma list of product uuids, at most 4. |
 **days** | **int**|  | [optional]

### Return type

**GetPriceCompareResponse**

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

# **get_price_history**
> GetPriceHistoryResponse get_price_history()

Price history of one item: retail, resale asking and resale sold series with stats.

Name the item by `key` (a Crossly product key such as `gtin:00012345678905`) or by `productId`. 404 when Crossly has never seen it. Every price is an integer in cents. `days` is 7, 30, 90, 180, 365, 730 or 1095 = all history (default 90). `variant` and `condition` (new, open_box, refurb, used, graded, unknown) narrow the series: new, used and graded never share a line. `include` is a comma list of sources, insights, reseller, signals, ownSold; an unknown token is a 400. `ownSold` is your OWN eBay sold rows from your own browser read (private to you; gtin keys only).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import price_history_api
from crossly.model.price.get_price_history_response import GetPriceHistoryResponse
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
    api_instance = price_history_api.PriceHistoryApi(api_client)
    key = "key_example" # str |  (optional)
    product_id = "productId_example" # str |  (optional)
    days = 1 # int | 7, 30, 90, 180, 365, 730 or 1095 (all history). Default 90. (optional)
    variant = "variant_example" # str |  (optional)
    condition = "condition_example" # str | new, open_box, refurb, used, graded or unknown. (optional)
    include = "include_example" # str | Comma list: sources,insights,reseller,signals,ownSold. (optional)
    hint_title = "hintTitle_example" # str | The extension's title/brand FALLBACK: only honoured when `key` resolves to no product and no `productId` is given. Identifier tokens are extracted from the title (never a title comparison) to find the product. (optional)
    hint_brand = "hintBrand_example" # str |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Price history of one item: retail, resale asking and resale sold series with stats.
        api_response = api_instance.get_price_history(key=key, product_id=product_id, days=days, variant=variant, condition=condition, include=include, hint_title=hint_title, hint_brand=hint_brand)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->get_price_history: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **key** | **str**|  | [optional]
 **product_id** | **str**|  | [optional]
 **days** | **int**| 7, 30, 90, 180, 365, 730 or 1095 (all history). Default 90. | [optional]
 **variant** | **str**|  | [optional]
 **condition** | **str**| new, open_box, refurb, used, graded or unknown. | [optional]
 **include** | **str**| Comma list: sources,insights,reseller,signals,ownSold. | [optional]
 **hint_title** | **str**| The extension&#39;s title/brand FALLBACK: only honoured when &#x60;key&#x60; resolves to no product and no &#x60;productId&#x60; is given. Identifier tokens are extracted from the title (never a title comparison) to find the product. | [optional]
 **hint_brand** | **str**|  | [optional]

### Return type

**GetPriceHistoryResponse**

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

# **get_price_history_brand**
> GetPriceHistoryBrandResponse get_price_history_brand(key)

One brand: products with current price, price distribution, stores, rating, product-count trend.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import price_history_api
from crossly.model.price.get_price_history_brand_response import GetPriceHistoryBrandResponse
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
    api_instance = price_history_api.PriceHistoryApi(api_client)
    key = "key_example" # str | Brand key from the brands list (brandKey).
    source = "source_example" # str | Marketplace id, e.g. amazon or walmart. (optional)
    days = 30 # int | Window in days. Default 90 (list-page rows are kept 90 days). (optional)
    limit = 1 # int | Products returned. Default 30. (optional)

    # example passing only required values which don't have defaults set
    try:
        # One brand: products with current price, price distribution, stores, rating, product-count trend.
        api_response = api_instance.get_price_history_brand(key)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->get_price_history_brand: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # One brand: products with current price, price distribution, stores, rating, product-count trend.
        api_response = api_instance.get_price_history_brand(key, source=source, days=days, limit=limit)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->get_price_history_brand: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **key** | **str**| Brand key from the brands list (brandKey). |
 **source** | **str**| Marketplace id, e.g. amazon or walmart. | [optional]
 **days** | **int**| Window in days. Default 90 (list-page rows are kept 90 days). | [optional]
 **limit** | **int**| Products returned. Default 30. | [optional]

### Return type

**GetPriceHistoryBrandResponse**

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

# **get_price_history_category**
> GetPriceHistoryCategoryResponse get_price_history_category()

The category tree per store, with the ranked lists (bestsellers, new_releases, movers) seen per node.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import price_history_api
from crossly.model.price.get_price_history_category_response import GetPriceHistoryCategoryResponse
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
    api_instance = price_history_api.PriceHistoryApi(api_client)
    source = "source_example" # str | Marketplace id, e.g. amazon or walmart. (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # The category tree per store, with the ranked lists (bestsellers, new_releases, movers) seen per node.
        api_response = api_instance.get_price_history_category(source=source)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->get_price_history_category: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **source** | **str**| Marketplace id, e.g. amazon or walmart. | [optional]

### Return type

**GetPriceHistoryCategoryResponse**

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

# **get_price_history_category_by_key**
> GetPriceHistoryCategoryByKeyResponse get_price_history_category_by_key(source, key)

Latest best-sellers / new-releases / movers snapshot of a category, with position changes.

Each row carries previousPosition and change (positive = climbed) against the previous snapshot, a streak of snapshots held, plus `dropped` rows and a summary (new entries, climbed, fell, biggest moves) and price stats (cents).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import price_history_api
from crossly.model.price.get_price_history_category_by_key_response import GetPriceHistoryCategoryByKeyResponse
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
    api_instance = price_history_api.PriceHistoryApi(api_client)
    source = "source_example" # str | Marketplace id, e.g. amazon or walmart.
    key = "key_example" # str | Category key (categoryKey).
    kind = "bestsellers" # str | Which ranked list. Default bestsellers. (optional)

    # example passing only required values which don't have defaults set
    try:
        # Latest best-sellers / new-releases / movers snapshot of a category, with position changes.
        api_response = api_instance.get_price_history_category_by_key(source, key)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->get_price_history_category_by_key: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Latest best-sellers / new-releases / movers snapshot of a category, with position changes.
        api_response = api_instance.get_price_history_category_by_key(source, key, kind=kind)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->get_price_history_category_by_key: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **source** | **str**| Marketplace id, e.g. amazon or walmart. |
 **key** | **str**| Category key (categoryKey). |
 **kind** | **str**| Which ranked list. Default bestsellers. | [optional]

### Return type

**GetPriceHistoryCategoryByKeyResponse**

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

# **get_price_history_category_rank**
> GetPriceHistoryCategoryRankResponse get_price_history_category_rank(product_id)

A product's position history in every best-seller / new-release / movers list it appeared in.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import price_history_api
from crossly.model.common.error import Error
from crossly.model.price.get_price_history_category_rank_response import GetPriceHistoryCategoryRankResponse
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
    api_instance = price_history_api.PriceHistoryApi(api_client)
    product_id = "productId_example" # str | Crossly price product id.
    days = 30 # int | Window in days. Default 90 (list-page rows are kept 90 days). (optional)

    # example passing only required values which don't have defaults set
    try:
        # A product's position history in every best-seller / new-release / movers list it appeared in.
        api_response = api_instance.get_price_history_category_rank(product_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->get_price_history_category_rank: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # A product's position history in every best-seller / new-release / movers list it appeared in.
        api_response = api_instance.get_price_history_category_rank(product_id, days=days)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->get_price_history_category_rank: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **product_id** | **str**| Crossly price product id. |
 **days** | **int**| Window in days. Default 90 (list-page rows are kept 90 days). | [optional]

### Return type

**GetPriceHistoryCategoryRankResponse**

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

# **get_price_history_depth**
> GetPriceHistoryDepthResponse get_price_history_depth(product_id)

Typed price series, metric series and Keepa-style stats for one product.

typed = one series per price type (amazon, new_3p, new_fba, buybox, used grades...) per source, points are change-only (priceCents integer cents). metrics = sales rank (per category), rating x10, review and offer counts, coupon, deal flag. stats = lowest / highest / time-weighted average per type, estimated monthly sales from sales-rank improvements (a heuristic), out-of-stock percent, offer-count and rating trend. Unknown product = 404.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import price_history_api
from crossly.model.common.error import Error
from crossly.model.price.get_price_history_depth_response import GetPriceHistoryDepthResponse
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
    api_instance = price_history_api.PriceHistoryApi(api_client)
    product_id = "productId_example" # str | Crossly price product id (from price-products / price-deals).
    days = 7 # int | Window in days (1095 = all). Default 90. (optional)

    # example passing only required values which don't have defaults set
    try:
        # Typed price series, metric series and Keepa-style stats for one product.
        api_response = api_instance.get_price_history_depth(product_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->get_price_history_depth: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Typed price series, metric series and Keepa-style stats for one product.
        api_response = api_instance.get_price_history_depth(product_id, days=days)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->get_price_history_depth: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **product_id** | **str**| Crossly price product id (from price-products / price-deals). |
 **days** | **int**| Window in days (1095 &#x3D; all). Default 90. | [optional]

### Return type

**GetPriceHistoryDepthResponse**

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

# **get_price_history_fact**
> GetPriceHistoryFactResponse get_price_history_fact(product_id)

Canonical product facts merged across stores, with the source of each field.

brand, gtins, mpn, category path, images, bullets, description, rating, dimensions and store extras. Each field has `value`, `source` (the most recently updated non-empty one) and `alternatives` (other stores that differ).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import price_history_api
from crossly.model.common.error import Error
from crossly.model.price.get_price_history_fact_response import GetPriceHistoryFactResponse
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
    api_instance = price_history_api.PriceHistoryApi(api_client)
    product_id = "productId_example" # str | Crossly price product id (from price-products / price-deals).

    # example passing only required values which don't have defaults set
    try:
        # Canonical product facts merged across stores, with the source of each field.
        api_response = api_instance.get_price_history_fact(product_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->get_price_history_fact: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **product_id** | **str**| Crossly price product id (from price-products / price-deals). |

### Return type

**GetPriceHistoryFactResponse**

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

# **get_price_history_fact_lookup**
> GetPriceHistoryFactLookupResponse get_price_history_fact_lookup()

A listing-ready draft for a barcode, brand + MPN or store product link.

Returns title (<= 80 chars), brand, description (bullets then description), https images, category path, weightGrams, dimensionsMm (mm), a condition suggestion, attributes, identifiers and `provenance` (the store each field came from). Pass exactly one of `gtin`, `mpn` (with `brand`) or `url`. 404 when Crossly has no product data for the item yet; nothing is fetched on the spot.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import price_history_api
from crossly.model.common.error import Error
from crossly.model.price.get_price_history_fact_lookup_response import GetPriceHistoryFactLookupResponse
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
    api_instance = price_history_api.PriceHistoryApi(api_client)
    gtin = "gtin_example" # str | UPC / EAN / GTIN barcode (8, 12, 13 or 14 digits). (optional)
    mpn = "mpn_example" # str | Manufacturer part number. Needs `brand`. (optional)
    brand = "brand_example" # str | Brand name, only together with `mpn`. (optional)
    url = "url_example" # str | An https product page link of a supported store. (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # A listing-ready draft for a barcode, brand + MPN or store product link.
        api_response = api_instance.get_price_history_fact_lookup(gtin=gtin, mpn=mpn, brand=brand, url=url)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->get_price_history_fact_lookup: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **gtin** | **str**| UPC / EAN / GTIN barcode (8, 12, 13 or 14 digits). | [optional]
 **mpn** | **str**| Manufacturer part number. Needs &#x60;brand&#x60;. | [optional]
 **brand** | **str**| Brand name, only together with &#x60;mpn&#x60;. | [optional]
 **url** | **str**| An https product page link of a supported store. | [optional]

### Return type

**GetPriceHistoryFactLookupResponse**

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

# **get_price_history_offer**
> GetPriceHistoryOfferResponse get_price_history_offer(product_id)

Current offers for a product: sellers by condition and fulfilment, buy box flagged.

Groups are condition then fulfilment (fba, fbm, store, marketplace, pickup), cheapest total first; each offer carries the public seller summary (name, rating). `history=1` adds each offer's 90-day price history. Integer cents.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import price_history_api
from crossly.model.common.error import Error
from crossly.model.price.get_price_history_offer_response import GetPriceHistoryOfferResponse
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
    api_instance = price_history_api.PriceHistoryApi(api_client)
    product_id = "productId_example" # str | Crossly price product id (from price-products / price-deals).
    history = True # bool | Include per-offer price history. (optional)

    # example passing only required values which don't have defaults set
    try:
        # Current offers for a product: sellers by condition and fulfilment, buy box flagged.
        api_response = api_instance.get_price_history_offer(product_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->get_price_history_offer: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Current offers for a product: sellers by condition and fulfilment, buy box flagged.
        api_response = api_instance.get_price_history_offer(product_id, history=history)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->get_price_history_offer: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **product_id** | **str**| Crossly price product id (from price-products / price-deals). |
 **history** | **bool**| Include per-offer price history. | [optional]

### Return type

**GetPriceHistoryOfferResponse**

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

# **get_price_history_seller**
> GetPriceHistorySellerResponse get_price_history_seller(source, key)

A public marketplace seller: name, rating and how many products it offers.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import price_history_api
from crossly.model.common.error import Error
from crossly.model.price.get_price_history_seller_response import GetPriceHistorySellerResponse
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
    api_instance = price_history_api.PriceHistoryApi(api_client)
    source = "source_example" # str | Marketplace id, e.g. amazon or walmart.
    key = "key_example" # str | The seller key from an offer (sellerKey).

    # example passing only required values which don't have defaults set
    try:
        # A public marketplace seller: name, rating and how many products it offers.
        api_response = api_instance.get_price_history_seller(source, key)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->get_price_history_seller: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **source** | **str**| Marketplace id, e.g. amazon or walmart. |
 **key** | **str**| The seller key from an offer (sellerKey). |

### Return type

**GetPriceHistorySellerResponse**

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

# **get_price_history_seller_storefront**
> GetPriceHistorySellerStorefrontResponse get_price_history_seller_storefront(source, key)

A seller storefront: latest catalog snapshot, product-count and rating history.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import price_history_api
from crossly.model.price.get_price_history_seller_storefront_response import GetPriceHistorySellerStorefrontResponse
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
    api_instance = price_history_api.PriceHistoryApi(api_client)
    source = "source_example" # str | Marketplace id, e.g. amazon or walmart.
    key = "key_example" # str | The seller key (sellerKey).
    limit = 1 # int | Products returned. Default 50. (optional)

    # example passing only required values which don't have defaults set
    try:
        # A seller storefront: latest catalog snapshot, product-count and rating history.
        api_response = api_instance.get_price_history_seller_storefront(source, key)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->get_price_history_seller_storefront: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # A seller storefront: latest catalog snapshot, product-count and rating history.
        api_response = api_instance.get_price_history_seller_storefront(source, key, limit=limit)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->get_price_history_seller_storefront: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **source** | **str**| Marketplace id, e.g. amazon or walmart. |
 **key** | **str**| The seller key (sellerKey). |
 **limit** | **int**| Products returned. Default 50. | [optional]

### Return type

**GetPriceHistorySellerStorefrontResponse**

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

# **get_price_list_export**
> GetPriceListExportResponse get_price_list_export()

Export your watchlist as CSV: current price, target, 30-day low and more per watch.

Returns `{ filename, rowCount, csv }`; `csv` is the file text. Pass `listId` to export one list only (404 when it is not yours).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import price_history_api
from crossly.model.common.error import Error
from crossly.model.price.get_price_list_export_response import GetPriceListExportResponse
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
    api_instance = price_history_api.PriceHistoryApi(api_client)
    list_id = "listId_example" # str |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Export your watchlist as CSV: current price, target, 30-day low and more per watch.
        api_response = api_instance.get_price_list_export(list_id=list_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->get_price_list_export: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **list_id** | **str**|  | [optional]

### Return type

**GetPriceListExportResponse**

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

# **get_price_list_export_depth**
> GetPriceListExportDepthResponse get_price_list_export_depth()

Export the depth data of your watched products as CSV or NDJSON.

Returns `{ filename, format, rowCount, truncated, content }`; `content` is the file text. CSV has one row per price type, metric, estimate and fact; NDJSON has one line per watch with the full depth reply and facts (prices in integer cents). Up to 100 watched products; `truncated` says more were left out.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import price_history_api
from crossly.model.common.error import Error
from crossly.model.price.get_price_list_export_depth_response import GetPriceListExportDepthResponse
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
    api_instance = price_history_api.PriceHistoryApi(api_client)
    format = "csv" # str | Default csv. (optional)
    list_id = "listId_example" # str | Export only this list (404 when it is not yours). (optional)
    days = 7 # int | Window in days. Default 90. (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Export the depth data of your watched products as CSV or NDJSON.
        api_response = api_instance.get_price_list_export_depth(format=format, list_id=list_id, days=days)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->get_price_list_export_depth: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **format** | **str**| Default csv. | [optional]
 **list_id** | **str**| Export only this list (404 when it is not yours). | [optional]
 **days** | **int**| Window in days. Default 90. | [optional]

### Return type

**GetPriceListExportDepthResponse**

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

# **list_price_deals**
> ListPriceDealsResponse list_price_deals()

Deals feed: products whose retail price just dropped against the prior window average.

Candidates are products a store read in the last 3 days. `window` is 24h, 7d (default) or 30d; the baseline is the average over the window before it. `sort` is dropPct (default), dropCents, lowestEver or newest. Prices are integer cents. Each row: productId, title, brand, imageUrl, currentCents, previousCents (the baseline average), dropPct, dropCents, store, url (https only), isLowestEver, isLowest90, observedAt, watched, watchId. `meta.nextCursor` pages on.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import price_history_api
from crossly.model.common.error import Error
from crossly.model.price.list_price_deals_response import ListPriceDealsResponse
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
    api_instance = price_history_api.PriceHistoryApi(api_client)
    min_drop_pct = 0 # float | Default 10. (optional)
    min_price_cents = 0 # int |  (optional)
    max_price_cents = 0 # int |  (optional)
    category = "category_example" # str | Text in the title or model. (optional)
    brand = "brand_example" # str |  (optional)
    store = "store_example" # str | Platform id or host, e.g. walmart. (optional)
    in_stock_only = True # bool |  (optional)
    sort = "dropPct" # str |  (optional)
    window = "24h" # str |  (optional)
    limit = 1 # int | Default 24. (optional)
    cursor = "cursor_example" # str |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Deals feed: products whose retail price just dropped against the prior window average.
        api_response = api_instance.list_price_deals(min_drop_pct=min_drop_pct, min_price_cents=min_price_cents, max_price_cents=max_price_cents, category=category, brand=brand, store=store, in_stock_only=in_stock_only, sort=sort, window=window, limit=limit, cursor=cursor)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->list_price_deals: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **min_drop_pct** | **float**| Default 10. | [optional]
 **min_price_cents** | **int**|  | [optional]
 **max_price_cents** | **int**|  | [optional]
 **category** | **str**| Text in the title or model. | [optional]
 **brand** | **str**|  | [optional]
 **store** | **str**| Platform id or host, e.g. walmart. | [optional]
 **in_stock_only** | **bool**|  | [optional]
 **sort** | **str**|  | [optional]
 **window** | **str**|  | [optional]
 **limit** | **int**| Default 24. | [optional]
 **cursor** | **str**|  | [optional]

### Return type

**ListPriceDealsResponse**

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

# **list_price_history_brands**
> ListPriceHistoryBrandsResponse list_price_history_brands()

Search and rank brands seen on store list pages.

Brands read off category, search and storefront pages: product count, average price (integer cents) and average rating x10. Sort by product count, average price (brands with 3+ products) or name.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import price_history_api
from crossly.model.price.list_price_history_brands_response import ListPriceHistoryBrandsResponse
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
    api_instance = price_history_api.PriceHistoryApi(api_client)
    q = "q_example" # str | Brand name contains (case-insensitive). (optional)
    source = "source_example" # str | Marketplace id, e.g. amazon or walmart. (optional)
    sort = "products" # str | Default products. (optional)
    limit = 1 # int | Default 25. (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Search and rank brands seen on store list pages.
        api_response = api_instance.list_price_history_brands(q=q, source=source, sort=sort, limit=limit)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->list_price_history_brands: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **q** | **str**| Brand name contains (case-insensitive). | [optional]
 **source** | **str**| Marketplace id, e.g. amazon or walmart. | [optional]
 **sort** | **str**| Default products. | [optional]
 **limit** | **int**| Default 25. | [optional]

### Return type

**ListPriceHistoryBrandsResponse**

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

# **list_price_history_seller_products**
> ListPriceHistorySellerProductsResponse list_price_history_seller_products(source, key)

Where a seller offers products: current price, first and last seen. Paged.

Most recently seen first; page on with `meta.nextCursor` (`meta` also carries the seller and the total). Integer cents.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import price_history_api
from crossly.model.common.error import Error
from crossly.model.price.list_price_history_seller_products_response import ListPriceHistorySellerProductsResponse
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
    api_instance = price_history_api.PriceHistoryApi(api_client)
    source = "source_example" # str | Marketplace id, e.g. amazon or walmart.
    key = "key_example" # str | The seller key from an offer (sellerKey).
    limit = 1 # int | Default 25. (optional)
    cursor = "cursor_example" # str |  (optional)
    active_only = True # bool | Hide offers no longer seen. (optional)

    # example passing only required values which don't have defaults set
    try:
        # Where a seller offers products: current price, first and last seen. Paged.
        api_response = api_instance.list_price_history_seller_products(source, key)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->list_price_history_seller_products: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Where a seller offers products: current price, first and last seen. Paged.
        api_response = api_instance.list_price_history_seller_products(source, key, limit=limit, cursor=cursor, active_only=active_only)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->list_price_history_seller_products: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **source** | **str**| Marketplace id, e.g. amazon or walmart. |
 **key** | **str**| The seller key from an offer (sellerKey). |
 **limit** | **int**| Default 25. | [optional]
 **cursor** | **str**|  | [optional]
 **active_only** | **bool**| Hide offers no longer seen. | [optional]

### Return type

**ListPriceHistorySellerProductsResponse**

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

# **list_price_lists**
> ListPriceListsResponse list_price_lists()

Your price watch lists (up to 20) with the ids of the watches in each.

A list is a named group of your watches. Removing a list never removes its watches.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import price_history_api
from crossly.model.price.list_price_lists_response import ListPriceListsResponse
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
    api_instance = price_history_api.PriceHistoryApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your price watch lists (up to 20) with the ids of the watches in each.
        api_response = api_instance.list_price_lists()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->list_price_lists: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListPriceListsResponse**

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

# **list_price_matches**
> ListPriceMatchesResponse list_price_matches()

Open \"is this the same item?\" suggestions for products on your watchlist, awaiting your decision.

Answer one with POST /v1/price-matches/{id}. A confirmed match merges the two products' histories.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import price_history_api
from crossly.model.common.error import Error
from crossly.model.price.list_price_matches_response import ListPriceMatchesResponse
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
    api_instance = price_history_api.PriceHistoryApi(api_client)
    limit = 1 # int | Default 50. (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Open \"is this the same item?\" suggestions for products on your watchlist, awaiting your decision.
        api_response = api_instance.list_price_matches(limit=limit)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->list_price_matches: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **limit** | **int**| Default 50. | [optional]

### Return type

**ListPriceMatchesResponse**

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

# **list_price_products**
> ListPriceDealsResponse list_price_products()

Product finder: search the shared price catalog by title, brand, model or barcode.

Pass `q` and/or `brand`. `sort` is relevance (default), priceAsc, priceDesc, dropPct or newest. `minPrice` / `maxPrice` are cents. Each row: productId, title, brand, imageUrl, currentCents, previousCents (the baseline average), dropPct, dropCents, store, url (https only), isLowestEver, isLowest90, observedAt, watched, watchId. `meta.nextCursor` pages on.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import price_history_api
from crossly.model.common.error import Error
from crossly.model.price.list_price_deals_response import ListPriceDealsResponse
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
    api_instance = price_history_api.PriceHistoryApi(api_client)
    q = "q_example" # str |  (optional)
    brand = "brand_example" # str |  (optional)
    min_price = 0 # int |  (optional)
    max_price = 0 # int |  (optional)
    store = "store_example" # str |  (optional)
    sort = "relevance" # str |  (optional)
    limit = 1 # int | Default 24. (optional)
    cursor = "cursor_example" # str |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Product finder: search the shared price catalog by title, brand, model or barcode.
        api_response = api_instance.list_price_products(q=q, brand=brand, min_price=min_price, max_price=max_price, store=store, sort=sort, limit=limit, cursor=cursor)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->list_price_products: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **q** | **str**|  | [optional]
 **brand** | **str**|  | [optional]
 **min_price** | **int**|  | [optional]
 **max_price** | **int**|  | [optional]
 **store** | **str**|  | [optional]
 **sort** | **str**|  | [optional]
 **limit** | **int**| Default 24. | [optional]
 **cursor** | **str**|  | [optional]

### Return type

**ListPriceDealsResponse**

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

# **list_price_store_fields**
> ListPriceStoreFieldsResponse list_price_store_fields()

Price field catalog: what is tracked per store.

One row per store adapter: `id`, `name`, `hosts`, `marketplace` (true for a resale marketplace) and `capabilities` (`typedPrices`, `metrics`, `offers`, `facts`, `extras` key -> meaning, `limits` = what needs a click, a login or an app). `meta.generic` is the fallback every other site is read with (page metadata only).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import price_history_api
from crossly.model.common.error import Error
from crossly.model.price.list_price_store_fields_response import ListPriceStoreFieldsResponse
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
    api_instance = price_history_api.PriceHistoryApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Price field catalog: what is tracked per store.
        api_response = api_instance.list_price_store_fields()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->list_price_store_fields: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListPriceStoreFieldsResponse**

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

# **list_price_watch_rules**
> ListPriceWatchRulesResponse list_price_watch_rules(id)

The alert rules on one of your price watches (up to 5 per watch).

A watch that is not yours is a 404. Thresholds are integer cents (`thresholdCents`) or a fraction (`thresholdPct`).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import price_history_api
from crossly.model.price.list_price_watch_rules_response import ListPriceWatchRulesResponse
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
    api_instance = price_history_api.PriceHistoryApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # The alert rules on one of your price watches (up to 5 per watch).
        api_response = api_instance.list_price_watch_rules(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->list_price_watch_rules: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**ListPriceWatchRulesResponse**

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

# **list_price_watches**
> ListPriceWatchesResponse list_price_watches()

Your price watchlist (up to 200 items) with the current price, 30-day average, lows and rule count.

Money fields are integer cents. `sort=recent` (default) is newest first; `sort=drop` puts the biggest price drop against the 30-day average first.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import price_history_api
from crossly.model.common.error import Error
from crossly.model.price.list_price_watches_response import ListPriceWatchesResponse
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
    api_instance = price_history_api.PriceHistoryApi(api_client)
    sort = "recent" # str |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Your price watchlist (up to 200 items) with the current price, 30-day average, lows and rule count.
        api_response = api_instance.list_price_watches(sort=sort)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->list_price_watches: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **sort** | **str**|  | [optional]

### Return type

**ListPriceWatchesResponse**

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

# **update_price_alert_rule**
> ListPriceWatchRulesItem update_price_alert_rule(rule_id, update_price_alert_rule_request)

Change an alert rule, or switch it off with `active: false`. The whole rule is re-validated.

Thresholds are `thresholdCents` (integer cents) or `thresholdPct` (a fraction).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import price_history_api
from crossly.model.price.list_price_watch_rules_item import ListPriceWatchRulesItem
from crossly.model.price.update_price_alert_rule_request import UpdatePriceAlertRuleRequest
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
    api_instance = price_history_api.PriceHistoryApi(api_client)
    rule_id = "ruleId_example" # str | 
    update_price_alert_rule_request = UpdatePriceAlertRuleRequest(
        kind="price_at_or_below",
        series="retail",
        threshold_cents=3.14,
        threshold_pct=3.14,
        platform="platform_example",
        rearm_minutes=3.14,
        active=True,
    ) # UpdatePriceAlertRuleRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Change an alert rule, or switch it off with `active: false`. The whole rule is re-validated.
        api_response = api_instance.update_price_alert_rule(rule_id, update_price_alert_rule_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->update_price_alert_rule: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **rule_id** | **str**|  |
 **update_price_alert_rule_request** | **UpdatePriceAlertRuleRequest**|  |

### Return type

**ListPriceWatchRulesItem**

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

# **update_price_list**
> OkResponse update_price_list(id, create_price_list_request)

Rename a watch list.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import price_history_api
from crossly.model.common.ok_response import OkResponse
from crossly.model.common.error import Error
from crossly.model.price.create_price_list_request import CreatePriceListRequest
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
    api_instance = price_history_api.PriceHistoryApi(api_client)
    id = "id_example" # str | 
    create_price_list_request = CreatePriceListRequest(
        name="name_example",
    ) # CreatePriceListRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Rename a watch list.
        api_response = api_instance.update_price_list(id, create_price_list_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->update_price_list: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_price_list_request** | **CreatePriceListRequest**|  |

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

# **update_price_watch**
> OkResponse update_price_watch(id, update_price_watch_request)

Change a watch's target price and/or note (null clears one).

`targetPriceCents` is an integer in cents. Pass at least one of `targetPriceCents` and `note`.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import price_history_api
from crossly.model.common.ok_response import OkResponse
from crossly.model.common.error import Error
from crossly.model.price.update_price_watch_request import UpdatePriceWatchRequest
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
    api_instance = price_history_api.PriceHistoryApi(api_client)
    id = "id_example" # str | 
    update_price_watch_request = UpdatePriceWatchRequest(
        target_price_cents=3.14,
        note="note_example",
    ) # UpdatePriceWatchRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Change a watch's target price and/or note (null clears one).
        api_response = api_instance.update_price_watch(id, update_price_watch_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PriceHistoryApi->update_price_watch: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_price_watch_request** | **UpdatePriceWatchRequest**|  |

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

