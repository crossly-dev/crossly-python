# crossly.AppManagedListingsApi

All URIs are relative to *https://crossly.net/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_listing_command_ack**](AppManagedListingsApi.md#create_listing_command_ack) | **POST** /v1/listing-commands/{id}/ack | Acknowledge a command (you will act on it). Extends its deadline: 24 h for listing commands; tracking 2 h, cancel 4 h, refund 24 h, message 1 h.
[**create_listing_command_complete**](AppManagedListingsApi.md#create_listing_command_complete) | **POST** /v1/listing-commands/{id}/complete | Report a command done on the marketplace. relist: newExternalId when a new id was issued; refund_order: platformRefundId + amount (required); submit_tracking: trackingNumber/carrier as the marketplace holds them; message_buyer: platformMessageId.
[**create_listing_command_fail**](AppManagedListingsApi.md#create_listing_command_fail) | **POST** /v1/listing-commands/{id}/fail | Report a command failed, with a reason the seller will see.
[**create_listing_event**](AppManagedListingsApi.md#create_listing_event) | **POST** /v1/listings/{id}/events | Report a marketplace event (item.updated / ended / sold / relisted) for a listing your app manages.
[**create_listing_event2**](AppManagedListingsApi.md#create_listing_event2) | **POST** /v1/listings/events | Report up to 100 marketplace events keyed by platform + externalId. One bad event never fails the rest.
[**create_listing_link**](AppManagedListingsApi.md#create_listing_link) | **POST** /v1/listings/link | Link a live marketplace listing your app already manages into Crossly (no re-listing). Idempotent.
[**create_listing_link_bulk**](AppManagedListingsApi.md#create_listing_link_bulk) | **POST** /v1/listings/link/bulk | Link up to 100 live marketplace listings. Each item succeeds or fails on its own; re-sending is safe.
[**create_listing_platform_reclone**](AppManagedListingsApi.md#create_listing_platform_reclone) | **POST** /v1/listings/{id}/platforms/{platform}/reclone | End this marketplace item and relist it under Crossly. Requires consent: true.
[**create_listing_platform_reclone_cancel**](AppManagedListingsApi.md#create_listing_platform_reclone_cancel) | **POST** /v1/listings/{id}/platforms/{platform}/reclone/cancel | Cancel a relist still waiting for you to end the old item.
[**create_listing_platform_reclone_seller_ended**](AppManagedListingsApi.md#create_listing_platform_reclone_seller_ended) | **POST** /v1/listings/{id}/platforms/{platform}/reclone/seller-ended | You ended the old item on the marketplace yourself (Done).
[**create_listing_platform_take_over**](AppManagedListingsApi.md#create_listing_platform_take_over) | **POST** /v1/listings/{id}/platforms/{platform}/take-over | Take over an app-managed item: Crossly acts on the marketplace itself (needs your own connection).
[**create_listing_unlink**](AppManagedListingsApi.md#create_listing_unlink) | **POST** /v1/listings/{id}/unlink | Stop the app managing this listing. It stays live everywhere; the app&#39;s Crossly Shop fee ends for future sales.
[**create_order_event**](AppManagedListingsApi.md#create_order_event) | **POST** /v1/orders/events | Report up to 100 order events (shipped, cancelled, refunded, delivered) keyed by platform + platformOrderId. Each completes the matching open order command. One bad event never fails the rest.
[**create_order_take_over**](AppManagedListingsApi.md#create_order_take_over) | **POST** /v1/orders/{id}/take-over | Take over the app-managed item behind an order; its actions then go through your own connection.
[**get_listing_management**](AppManagedListingsApi.md#get_listing_management) | **GET** /v1/listings/{id}/management | Which app manages this listing (null when none). Its fee is charged only on Crossly Shop sales, never on eBay or other marketplaces.
[**get_listing_platform_reclone**](AppManagedListingsApi.md#get_listing_platform_reclone) | **GET** /v1/listings/{id}/platforms/{platform}/reclone | The latest relist-under-Crossly run for this listing on a platform (null when none).
[**list_listing_commands**](AppManagedListingsApi.md#list_listing_commands) | **GET** /v1/listing-commands | Your app&#39;s listing (delist/update/relist) and order (submit_tracking, remove_tracking, cancel_order, refund_order, message_buyer) commands for this seller (default: open ones), oldest first.


# **create_listing_command_ack**
> ListListingCommandsItem create_listing_command_ack(id)

Acknowledge a command (you will act on it). Extends its deadline: 24 h for listing commands; tracking 2 h, cancel 4 h, refund 24 h, message 1 h.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import app_managed_listings_api
from crossly.model.listing.list_listing_commands_item import ListListingCommandsItem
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
    api_instance = app_managed_listings_api.AppManagedListingsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Acknowledge a command (you will act on it). Extends its deadline: 24 h for listing commands; tracking 2 h, cancel 4 h, refund 24 h, message 1 h.
        api_response = api_instance.create_listing_command_ack(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AppManagedListingsApi->create_listing_command_ack: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**ListListingCommandsItem**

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

# **create_listing_command_complete**
> ListListingCommandsItem create_listing_command_complete(id)

Report a command done on the marketplace. relist: newExternalId when a new id was issued; refund_order: platformRefundId + amount (required); submit_tracking: trackingNumber/carrier as the marketplace holds them; message_buyer: platformMessageId.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import app_managed_listings_api
from crossly.model.listing.list_listing_commands_item import ListListingCommandsItem
from crossly.model.listing.create_listing_command_complete_request import CreateListingCommandCompleteRequest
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
    api_instance = app_managed_listings_api.AppManagedListingsApi(api_client)
    id = "id_example" # str | 
    create_listing_command_complete_request = CreateListingCommandCompleteRequest(
        new_external_id="new_external_id_example",
        platform_refund_id="platform_refund_id_example",
        amount=3.14,
        tracking_number="tracking_number_example",
        carrier="carrier_example",
        platform_message_id="platform_message_id_example",
    ) # CreateListingCommandCompleteRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Report a command done on the marketplace. relist: newExternalId when a new id was issued; refund_order: platformRefundId + amount (required); submit_tracking: trackingNumber/carrier as the marketplace holds them; message_buyer: platformMessageId.
        api_response = api_instance.create_listing_command_complete(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AppManagedListingsApi->create_listing_command_complete: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Report a command done on the marketplace. relist: newExternalId when a new id was issued; refund_order: platformRefundId + amount (required); submit_tracking: trackingNumber/carrier as the marketplace holds them; message_buyer: platformMessageId.
        api_response = api_instance.create_listing_command_complete(id, create_listing_command_complete_request=create_listing_command_complete_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AppManagedListingsApi->create_listing_command_complete: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_listing_command_complete_request** | **CreateListingCommandCompleteRequest**|  | [optional]

### Return type

**ListListingCommandsItem**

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

# **create_listing_command_fail**
> ListListingCommandsItem create_listing_command_fail(id, create_listing_command_fail_request)

Report a command failed, with a reason the seller will see.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import app_managed_listings_api
from crossly.model.listing.list_listing_commands_item import ListListingCommandsItem
from crossly.model.listing.create_listing_command_fail_request import CreateListingCommandFailRequest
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
    api_instance = app_managed_listings_api.AppManagedListingsApi(api_client)
    id = "id_example" # str | 
    create_listing_command_fail_request = CreateListingCommandFailRequest(
        reason="reason_example",
        permanent=True,
    ) # CreateListingCommandFailRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Report a command failed, with a reason the seller will see.
        api_response = api_instance.create_listing_command_fail(id, create_listing_command_fail_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AppManagedListingsApi->create_listing_command_fail: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_listing_command_fail_request** | **CreateListingCommandFailRequest**|  |

### Return type

**ListListingCommandsItem**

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

# **create_listing_event**
> CreateListingEventResponse create_listing_event(id, create_listing_event_request)

Report a marketplace event (item.updated / ended / sold / relisted) for a listing your app manages.

Idempotent on `eventId`. State events apply only when `sequence` is higher than the last applied one (else `stale`, ignored). `item.sold` runs Crossly's sale cascade (other channels delist) and is never dropped as stale.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import app_managed_listings_api
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_event_request import CreateListingEventRequest
from crossly.model.listing.create_listing_event_response import CreateListingEventResponse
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
    api_instance = app_managed_listings_api.AppManagedListingsApi(api_client)
    id = "id_example" # str | 
    create_listing_event_request = CreateListingEventRequest(
        type="type_example",
        changes=CreateListingEventRequestOneOfChanges(
            title="title_example",
            price=3.14,
            quantity=3.14,
            url="url_example",
            images=[
                "images_example",
            ],
        ),
        event_id="event_id_example",
        sequence=3.14,
        occurred_at="occurred_at_example",
        reason="reason_example",
        new_external_id="new_external_id_example",
        price=3.14,
        quantity=3.14,
        order=CreateListingEventRequestOneOf3Order(
            order_id="order_id_example",
            sale_price=3.14,
            line_id="line_id_example",
            line_count=3.14,
            quantity=3.14,
            shipping_charged=3.14,
            platform_fee=3.14,
            currency="currency_example",
            sold_at="sold_at_example",
            buyer=CreateListingEventRequestOneOf3OrderBuyer(
                username="username_example",
                name="name_example",
                email="email_example",
                address={
                    "key": None,
                },
            ),
        ),
    ) # CreateListingEventRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Report a marketplace event (item.updated / ended / sold / relisted) for a listing your app manages.
        api_response = api_instance.create_listing_event(id, create_listing_event_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AppManagedListingsApi->create_listing_event: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_listing_event_request** | **CreateListingEventRequest**|  |

### Return type

**CreateListingEventResponse**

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

# **create_listing_event2**
> CreateListingEvent2Response create_listing_event2(create_listing_event2_request)

Report up to 100 marketplace events keyed by platform + externalId. One bad event never fails the rest.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import app_managed_listings_api
from crossly.model.listing.create_listing_event2_request import CreateListingEvent2Request
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_event2_response import CreateListingEvent2Response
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
    api_instance = app_managed_listings_api.AppManagedListingsApi(api_client)
    create_listing_event2_request = CreateListingEvent2Request(
        events=[
            None,
        ],
    ) # CreateListingEvent2Request | 

    # example passing only required values which don't have defaults set
    try:
        # Report up to 100 marketplace events keyed by platform + externalId. One bad event never fails the rest.
        api_response = api_instance.create_listing_event2(create_listing_event2_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AppManagedListingsApi->create_listing_event2: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_listing_event2_request** | **CreateListingEvent2Request**|  |

### Return type

**CreateListingEvent2Response**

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

# **create_listing_link**
> CreateListingLinkResponse create_listing_link(create_listing_link_request)

Link a live marketplace listing your app already manages into Crossly (no re-listing). Idempotent.

Direct when Crossly holds the seller's own connection (verified by item id: exists, active, theirs); relayed otherwise, on your attestation plus `snapshot`. The listing shows \"Managed by <your app>\". Your revenue share is charged only on sales made on Crossly Shop; sales on eBay or any other marketplace never carry an app fee.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import app_managed_listings_api
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_link_request import CreateListingLinkRequest
from crossly.model.listing.create_listing_link_response import CreateListingLinkResponse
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
    api_instance = app_managed_listings_api.AppManagedListingsApi(api_client)
    create_listing_link_request = CreateListingLinkRequest(
        platform="platform_example",
        external_id="external_id_example",
        crossly_listing_id="crossly_listing_id_example",
        snapshot=CreateListingLinkRequestSnapshot(
            title="title_example",
            price=3.14,
            quantity=3.14,
            status="active",
            currency="currency_example",
            url="url_example",
            images=[
                "images_example",
            ],
            description="description_example",
            sku="sku_example",
            identifiers={
                "key": None,
            },
            condition="condition_example",
            brand="brand_example",
            category_id="category_id_example",
        ),
        sequence=3.14,
    ) # CreateListingLinkRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Link a live marketplace listing your app already manages into Crossly (no re-listing). Idempotent.
        api_response = api_instance.create_listing_link(create_listing_link_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AppManagedListingsApi->create_listing_link: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_listing_link_request** | **CreateListingLinkRequest**|  |

### Return type

**CreateListingLinkResponse**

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

# **create_listing_link_bulk**
> CreateListingLinkBulkResponse create_listing_link_bulk(create_listing_link_bulk_request)

Link up to 100 live marketplace listings. Each item succeeds or fails on its own; re-sending is safe.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import app_managed_listings_api
from crossly.model.listing.create_listing_link_bulk_request import CreateListingLinkBulkRequest
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_link_bulk_response import CreateListingLinkBulkResponse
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
    api_instance = app_managed_listings_api.AppManagedListingsApi(api_client)
    create_listing_link_bulk_request = CreateListingLinkBulkRequest(
        items=[
            CreateListingLinkRequest(
                platform="platform_example",
                external_id="external_id_example",
                crossly_listing_id="crossly_listing_id_example",
                snapshot=CreateListingLinkRequestSnapshot(
                    title="title_example",
                    price=3.14,
                    quantity=3.14,
                    status="active",
                    currency="currency_example",
                    url="url_example",
                    images=[
                        "images_example",
                    ],
                    description="description_example",
                    sku="sku_example",
                    identifiers={
                        "key": None,
                    },
                    condition="condition_example",
                    brand="brand_example",
                    category_id="category_id_example",
                ),
                sequence=3.14,
            ),
        ],
    ) # CreateListingLinkBulkRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Link up to 100 live marketplace listings. Each item succeeds or fails on its own; re-sending is safe.
        api_response = api_instance.create_listing_link_bulk(create_listing_link_bulk_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AppManagedListingsApi->create_listing_link_bulk: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_listing_link_bulk_request** | **CreateListingLinkBulkRequest**|  |

### Return type

**CreateListingLinkBulkResponse**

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

# **create_listing_platform_reclone**
> CreateListingPlatformRecloneResponse create_listing_platform_reclone(id, platform)

End this marketplace item and relist it under Crossly. Requires consent: true.

Loses the item's watchers, sold count, sales history, Promoted Listings and open offers; the item number changes. Refused while an order awaits fulfilment or an auction has bids. The new listing is published only after the old one is confirmed ended.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import app_managed_listings_api
from crossly.model.listing.create_listing_platform_reclone_response import CreateListingPlatformRecloneResponse
from crossly.model.listing.create_listing_platform_reclone_request import CreateListingPlatformRecloneRequest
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
    api_instance = app_managed_listings_api.AppManagedListingsApi(api_client)
    id = "id_example" # str | 
    platform = "platform_example" # str | 
    create_listing_platform_reclone_request = CreateListingPlatformRecloneRequest(
        consent=True,
        accept_pending_offers=True,
        return_to="return_to_example",
    ) # CreateListingPlatformRecloneRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # End this marketplace item and relist it under Crossly. Requires consent: true.
        api_response = api_instance.create_listing_platform_reclone(id, platform)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AppManagedListingsApi->create_listing_platform_reclone: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # End this marketplace item and relist it under Crossly. Requires consent: true.
        api_response = api_instance.create_listing_platform_reclone(id, platform, create_listing_platform_reclone_request=create_listing_platform_reclone_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AppManagedListingsApi->create_listing_platform_reclone: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **platform** | **str**|  |
 **create_listing_platform_reclone_request** | **CreateListingPlatformRecloneRequest**|  | [optional]

### Return type

**CreateListingPlatformRecloneResponse**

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

# **create_listing_platform_reclone_cancel**
> CreateListingPlatformRecloneResponse create_listing_platform_reclone_cancel(id, platform)

Cancel a relist still waiting for you to end the old item.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import app_managed_listings_api
from crossly.model.listing.create_listing_platform_reclone_response import CreateListingPlatformRecloneResponse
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
    api_instance = app_managed_listings_api.AppManagedListingsApi(api_client)
    id = "id_example" # str | 
    platform = "platform_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Cancel a relist still waiting for you to end the old item.
        api_response = api_instance.create_listing_platform_reclone_cancel(id, platform)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AppManagedListingsApi->create_listing_platform_reclone_cancel: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **platform** | **str**|  |

### Return type

**CreateListingPlatformRecloneResponse**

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

# **create_listing_platform_reclone_seller_ended**
> CreateListingPlatformRecloneResponse create_listing_platform_reclone_seller_ended(id, platform)

You ended the old item on the marketplace yourself (Done).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import app_managed_listings_api
from crossly.model.listing.create_listing_platform_reclone_response import CreateListingPlatformRecloneResponse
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
    api_instance = app_managed_listings_api.AppManagedListingsApi(api_client)
    id = "id_example" # str | 
    platform = "platform_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # You ended the old item on the marketplace yourself (Done).
        api_response = api_instance.create_listing_platform_reclone_seller_ended(id, platform)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AppManagedListingsApi->create_listing_platform_reclone_seller_ended: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **platform** | **str**|  |

### Return type

**CreateListingPlatformRecloneResponse**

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

# **create_listing_platform_take_over**
> CreateListingPlatformTakeOverResponse create_listing_platform_take_over(id, platform)

Take over an app-managed item: Crossly acts on the marketplace itself (needs your own connection).

Verifies the item is on your connected account first. mode 'direct' (default) keeps the app as manager; 'full' also unlinks it (listing.unlinked reason 'taken_over'; its Crossly Shop fee stops). An app command already acknowledged answers 409 app_command_in_flight until you send confirm: true.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import app_managed_listings_api
from crossly.model.order.create_order_take_over_request import CreateOrderTakeOverRequest
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_platform_take_over_response import CreateListingPlatformTakeOverResponse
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
    api_instance = app_managed_listings_api.AppManagedListingsApi(api_client)
    id = "id_example" # str | 
    platform = "platform_example" # str | 
    create_order_take_over_request = CreateOrderTakeOverRequest(
        mode="full",
        confirm=True,
        return_to="return_to_example",
    ) # CreateOrderTakeOverRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Take over an app-managed item: Crossly acts on the marketplace itself (needs your own connection).
        api_response = api_instance.create_listing_platform_take_over(id, platform)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AppManagedListingsApi->create_listing_platform_take_over: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Take over an app-managed item: Crossly acts on the marketplace itself (needs your own connection).
        api_response = api_instance.create_listing_platform_take_over(id, platform, create_order_take_over_request=create_order_take_over_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AppManagedListingsApi->create_listing_platform_take_over: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **platform** | **str**|  |
 **create_order_take_over_request** | **CreateOrderTakeOverRequest**|  | [optional]

### Return type

**CreateListingPlatformTakeOverResponse**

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

# **create_listing_unlink**
> CreateListingUnlinkResponse create_listing_unlink(id)

Stop the app managing this listing. It stays live everywhere; the app's Crossly Shop fee ends for future sales.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import app_managed_listings_api
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_unlink_response import CreateListingUnlinkResponse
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
    api_instance = app_managed_listings_api.AppManagedListingsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Stop the app managing this listing. It stays live everywhere; the app's Crossly Shop fee ends for future sales.
        api_response = api_instance.create_listing_unlink(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AppManagedListingsApi->create_listing_unlink: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**CreateListingUnlinkResponse**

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

# **create_order_event**
> CreateOrderEventResponse create_order_event(create_order_event_request)

Report up to 100 order events (shipped, cancelled, refunded, delivered) keyed by platform + platformOrderId. Each completes the matching open order command. One bad event never fails the rest.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import app_managed_listings_api
from crossly.model.order.create_order_event_response import CreateOrderEventResponse
from crossly.model.common.error import Error
from crossly.model.order.create_order_event_request import CreateOrderEventRequest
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
    api_instance = app_managed_listings_api.AppManagedListingsApi(api_client)
    create_order_event_request = CreateOrderEventRequest(
        events=[
            CreateOrderEventRequestEvents(
                type="order.shipped",
                event_id="event_id_example",
                platform="platform_example",
                platform_order_id="platform_order_id_example",
                occurred_at="occurred_at_example",
                tracking=CreateOrderEventRequestEventsTracking(
                    number="number_example",
                    carrier="carrier_example",
                ),
                platform_refund_id="platform_refund_id_example",
                amount=3.14,
                reason="reason_example",
            ),
        ],
    ) # CreateOrderEventRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Report up to 100 order events (shipped, cancelled, refunded, delivered) keyed by platform + platformOrderId. Each completes the matching open order command. One bad event never fails the rest.
        api_response = api_instance.create_order_event(create_order_event_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AppManagedListingsApi->create_order_event: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_order_event_request** | **CreateOrderEventRequest**|  |

### Return type

**CreateOrderEventResponse**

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

# **create_order_take_over**
> CreateOrderTakeOverResponse create_order_take_over(id)

Take over the app-managed item behind an order; its actions then go through your own connection.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import app_managed_listings_api
from crossly.model.order.create_order_take_over_request import CreateOrderTakeOverRequest
from crossly.model.common.error import Error
from crossly.model.order.create_order_take_over_response import CreateOrderTakeOverResponse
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
    api_instance = app_managed_listings_api.AppManagedListingsApi(api_client)
    id = "id_example" # str | 
    create_order_take_over_request = CreateOrderTakeOverRequest(
        mode="full",
        confirm=True,
        return_to="return_to_example",
    ) # CreateOrderTakeOverRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Take over the app-managed item behind an order; its actions then go through your own connection.
        api_response = api_instance.create_order_take_over(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AppManagedListingsApi->create_order_take_over: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Take over the app-managed item behind an order; its actions then go through your own connection.
        api_response = api_instance.create_order_take_over(id, create_order_take_over_request=create_order_take_over_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AppManagedListingsApi->create_order_take_over: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_order_take_over_request** | **CreateOrderTakeOverRequest**|  | [optional]

### Return type

**CreateOrderTakeOverResponse**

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

# **get_listing_management**
> GetListingManagementResponse get_listing_management(id)

Which app manages this listing (null when none). Its fee is charged only on Crossly Shop sales, never on eBay or other marketplaces.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import app_managed_listings_api
from crossly.model.common.error import Error
from crossly.model.listing.get_listing_management_response import GetListingManagementResponse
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
    api_instance = app_managed_listings_api.AppManagedListingsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Which app manages this listing (null when none). Its fee is charged only on Crossly Shop sales, never on eBay or other marketplaces.
        api_response = api_instance.get_listing_management(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AppManagedListingsApi->get_listing_management: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetListingManagementResponse**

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

# **get_listing_platform_reclone**
> GetListingPlatformRecloneResponse get_listing_platform_reclone(id, platform)

The latest relist-under-Crossly run for this listing on a platform (null when none).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import app_managed_listings_api
from crossly.model.common.error import Error
from crossly.model.listing.get_listing_platform_reclone_response import GetListingPlatformRecloneResponse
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
    api_instance = app_managed_listings_api.AppManagedListingsApi(api_client)
    id = "id_example" # str | 
    platform = "platform_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # The latest relist-under-Crossly run for this listing on a platform (null when none).
        api_response = api_instance.get_listing_platform_reclone(id, platform)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AppManagedListingsApi->get_listing_platform_reclone: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **platform** | **str**|  |

### Return type

**GetListingPlatformRecloneResponse**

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

# **list_listing_commands**
> ListListingCommandsResponse list_listing_commands()

Your app's listing (delist/update/relist) and order (submit_tracking, remove_tracking, cancel_order, refund_order, message_buyer) commands for this seller (default: open ones), oldest first.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import app_managed_listings_api
from crossly.model.listing.list_listing_commands_response import ListListingCommandsResponse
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
    api_instance = app_managed_listings_api.AppManagedListingsApi(api_client)
    state = "state_example" # str | Comma-separated: pending, acked, completed, failed, expired, cancelled (optional)
    type = "type_example" # str | Comma-separated: delist, update, relist, submit_tracking, remove_tracking, cancel_order, refund_order, message_buyer (optional)
    limit = 1 # int |  (optional)
    page = 1 # int |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Your app's listing (delist/update/relist) and order (submit_tracking, remove_tracking, cancel_order, refund_order, message_buyer) commands for this seller (default: open ones), oldest first.
        api_response = api_instance.list_listing_commands(state=state, type=type, limit=limit, page=page)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AppManagedListingsApi->list_listing_commands: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **state** | **str**| Comma-separated: pending, acked, completed, failed, expired, cancelled | [optional]
 **type** | **str**| Comma-separated: delist, update, relist, submit_tracking, remove_tracking, cancel_order, refund_order, message_buyer | [optional]
 **limit** | **int**|  | [optional]
 **page** | **int**|  | [optional]

### Return type

**ListListingCommandsResponse**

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

