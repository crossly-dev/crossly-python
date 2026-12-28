# crossly.BrandingApi

All URIs are relative to *https://crossly.net/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_branding_drop**](BrandingApi.md#create_branding_drop) | **POST** /v1/branding/drops | Create a drop as a draft. &#x60;config&#x60; is the full drop config (what, where: shop|world|live|storefront|featured, format, access, limits, pricing, schedule, promotion, fulfilment, release {platforms, crosslyLeadMinutes, endRule delist|keep|reprice, repriceCents}: drop everywhere). Returns rule problems to fix before publishing. The drop carries releasePlatforms; one drop read also carries releases (per-marketplace state).
[**create_branding_drop_control**](BrandingApi.md#create_branding_drop_control) | **POST** /v1/branding/drops/{id}/controls/{control} | Live controls: pause, resume, extend (body endsAt), release-wave, end, draw (raffle).
[**create_branding_drop_publish**](BrandingApi.md#create_branding_drop_publish) | **POST** /v1/branding/drops/{id}/publish | Publish: scheduled, or pending_review for a brand partner without self-publish. Brand partners need a verified business on Stripe (403 business_verification_required).
[**create_branding_drop_release_retry**](BrandingApi.md#create_branding_drop_release_retry) | **POST** /v1/branding/drops/{id}/releases/{platform}/retry | Drop everywhere: resend one marketplace&#39;s failed publishes of a released drop (config.release.platforms). Only listings not already selling there are sent. The drop&#39;s &#x60;releases&#x60; rows show each marketplace&#39;s state. 409 before the marketplaces&#39; turn or after the drop is over.
[**create_branding_drop_restock_run**](BrandingApi.md#create_branding_drop_restock_run) | **POST** /v1/branding/drops/{id}/restock-run | Restock run for a sold-out or ended drop: a link-only group buy on one of its restocked listings ({ platformListingId?, tiers, goalQty?, minQtyToProceed?, perBuyerMax?, days?, paymentMode?, priorityHours?, title?, description?, shareCopy? }). Waitlisted, raffle-losing and notify entrants of the drop are told and join first for priorityHours. One run per drop (409 after).
[**create_branding_event_cancel**](BrandingApi.md#create_branding_event_cancel) | **POST** /v1/branding/events/{id}/cancel | Cancel a published event with the reason attendees see.
[**create_branding_event_check_in**](BrandingApi.md#create_branding_event_check_in) | **POST** /v1/branding/events/{id}/check-in | Check a ticket in at the door by its QR token.
[**create_branding_event_message**](BrandingApi.md#create_branding_event_message) | **POST** /v1/branding/events/{id}/messages | Message the event&#39;s attendees: all, going, or ticketed.
[**delete_branding_drop**](BrandingApi.md#delete_branding_drop) | **DELETE** /v1/branding/drops/{id} | Delete a draft, or cancel a scheduled drop. A live drop is ended with the end control.
[**get_branding_brand**](BrandingApi.md#get_branding_brand) | **GET** /v1/branding/brand | Your brand profile (approved brand partners).
[**get_branding_brand_term**](BrandingApi.md#get_branding_brand_term) | **GET** /v1/branding/brand/terms | Your partner terms (fee, drops per month, units per drop, self-publish, pre-bids, promotion tier), this month&#39;s drop usage and the terms history.
[**get_branding_business_verification**](BrandingApi.md#get_branding_business_verification) | **GET** /v1/branding/business-verification | Whether your Stripe account is a verified business (company, EIN/tax id verified, payouts on), with reasons and the page to fix it.
[**get_branding_drop**](BrandingApi.md#get_branding_drop) | **GET** /v1/branding/drops/{id} | One of your drops.
[**get_branding_event**](BrandingApi.md#get_branding_event) | **GET** /v1/branding/events | Your events: upcoming grouped by date (today, this_week, later), or past.
[**get_branding_setting**](BrandingApi.md#get_branding_setting) | **GET** /v1/branding/settings | The store’s Branding defaults new drops start from: timezone, notifyFollowers, botQueue, botCaptcha, cartHoldMinutes, leftovers.
[**list_branding_brand_seller_search**](BrandingApi.md#list_branding_brand_seller_search) | **GET** /v1/branding/brand/sellers/search | Find a store to authorise by its name or slug (?q&#x3D;, at least 2 characters).
[**list_branding_brand_sellers**](BrandingApi.md#list_branding_brand_sellers) | **GET** /v1/branding/brand/sellers | Your authorised sellers (approved brand partners), each with its store name and status.
[**list_branding_drop_buyers**](BrandingApi.md#list_branding_drop_buyers) | **GET** /v1/branding/drops/{id}/buyers | A drop&#39;s buyers: public username, units claimed, order id and when, oldest first.
[**list_branding_drop_vault_fulfilment**](BrandingApi.md#list_branding_drop_vault_fulfilment) | **GET** /v1/branding/drops/{id}/vault-fulfilment | A vault-held drop&#39;s sales the Crossly vault ships, oldest first: each order, whether the vault is shipping it (vault_ships), waits for its ship fee (awaiting_payment) or shipped it, with the tracking.
[**list_branding_drops**](BrandingApi.md#list_branding_drops) | **GET** /v1/branding/drops | Your drops, newest first, with config, waves, counts (entries, holding, sold, buyers) and phase. ?scope&#x3D;upcoming|live|past|drafts|all.
[**update_branding_brand**](BrandingApi.md#update_branding_brand) | **PATCH** /v1/branding/brand | Edit your brand profile: logoUrl, bannerUrl, story, links.
[**update_branding_brand_seller**](BrandingApi.md#update_branding_brand_seller) | **PUT** /v1/branding/brand/sellers | Authorise a seller to sell your brand, or revoke them: { sellerUserId, status: active|revoked, note? }.
[**update_branding_drop**](BrandingApi.md#update_branding_drop) | **PATCH** /v1/branding/drops/{id} | Edit a drop that is not live yet. A published drop refuses rule problems (400 drop_config_problems).
[**update_branding_event_setting**](BrandingApi.md#update_branding_event_setting) | **PUT** /v1/branding/events/{id}/settings | Save an event&#39;s full settings (where, access, reminders, check-in, recording, linked drops) and ticket tiers.
[**update_branding_setting**](BrandingApi.md#update_branding_setting) | **PATCH** /v1/branding/settings | Change the store’s Branding defaults (any subset of the fields).


# **create_branding_drop**
> CreateBrandingDropResponse create_branding_drop(create_branding_drop_request)

Create a drop as a draft. `config` is the full drop config (what, where: shop|world|live|storefront|featured, format, access, limits, pricing, schedule, promotion, fulfilment, release {platforms, crosslyLeadMinutes, endRule delist|keep|reprice, repriceCents}: drop everywhere). Returns rule problems to fix before publishing. The drop carries releasePlatforms; one drop read also carries releases (per-marketplace state).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import branding_api
from crossly.model.branding.create_branding_drop_response import CreateBrandingDropResponse
from crossly.model.common.error import Error
from crossly.model.branding.create_branding_drop_request import CreateBrandingDropRequest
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
    api_instance = branding_api.BrandingApi(api_client)
    create_branding_drop_request = CreateBrandingDropRequest(
        name="name_example",
        config={
            "key": None,
        },
        description="description_example",
        cover_image_url="cover_image_url_example",
    ) # CreateBrandingDropRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Create a drop as a draft. `config` is the full drop config (what, where: shop|world|live|storefront|featured, format, access, limits, pricing, schedule, promotion, fulfilment, release {platforms, crosslyLeadMinutes, endRule delist|keep|reprice, repriceCents}: drop everywhere). Returns rule problems to fix before publishing. The drop carries releasePlatforms; one drop read also carries releases (per-marketplace state).
        api_response = api_instance.create_branding_drop(create_branding_drop_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling BrandingApi->create_branding_drop: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_branding_drop_request** | **CreateBrandingDropRequest**|  |

### Return type

**CreateBrandingDropResponse**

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

# **create_branding_drop_control**
> GetBrandingDropResponse create_branding_drop_control(id, control)

Live controls: pause, resume, extend (body endsAt), release-wave, end, draw (raffle).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import branding_api
from crossly.model.branding.create_branding_drop_control_request import CreateBrandingDropControlRequest
from crossly.model.common.error import Error
from crossly.model.branding.get_branding_drop_response import GetBrandingDropResponse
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
    api_instance = branding_api.BrandingApi(api_client)
    id = "id_example" # str | 
    control = "control_example" # str | 
    create_branding_drop_control_request = CreateBrandingDropControlRequest(
        ends_at="ends_at_example",
    ) # CreateBrandingDropControlRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Live controls: pause, resume, extend (body endsAt), release-wave, end, draw (raffle).
        api_response = api_instance.create_branding_drop_control(id, control)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling BrandingApi->create_branding_drop_control: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Live controls: pause, resume, extend (body endsAt), release-wave, end, draw (raffle).
        api_response = api_instance.create_branding_drop_control(id, control, create_branding_drop_control_request=create_branding_drop_control_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling BrandingApi->create_branding_drop_control: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **control** | **str**|  |
 **create_branding_drop_control_request** | **CreateBrandingDropControlRequest**|  | [optional]

### Return type

**GetBrandingDropResponse**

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

# **create_branding_drop_publish**
> CreateBrandingDropPublishResponse create_branding_drop_publish(id)

Publish: scheduled, or pending_review for a brand partner without self-publish. Brand partners need a verified business on Stripe (403 business_verification_required).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import branding_api
from crossly.model.common.error import Error
from crossly.model.branding.create_branding_drop_publish_response import CreateBrandingDropPublishResponse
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
    api_instance = branding_api.BrandingApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Publish: scheduled, or pending_review for a brand partner without self-publish. Brand partners need a verified business on Stripe (403 business_verification_required).
        api_response = api_instance.create_branding_drop_publish(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling BrandingApi->create_branding_drop_publish: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**CreateBrandingDropPublishResponse**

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

# **create_branding_drop_release_retry**
> CreateBrandingDropReleaseRetryResponse create_branding_drop_release_retry(id, platform)

Drop everywhere: resend one marketplace's failed publishes of a released drop (config.release.platforms). Only listings not already selling there are sent. The drop's `releases` rows show each marketplace's state. 409 before the marketplaces' turn or after the drop is over.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import branding_api
from crossly.model.branding.create_branding_drop_release_retry_response import CreateBrandingDropReleaseRetryResponse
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
    api_instance = branding_api.BrandingApi(api_client)
    id = "id_example" # str | 
    platform = "platform_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Drop everywhere: resend one marketplace's failed publishes of a released drop (config.release.platforms). Only listings not already selling there are sent. The drop's `releases` rows show each marketplace's state. 409 before the marketplaces' turn or after the drop is over.
        api_response = api_instance.create_branding_drop_release_retry(id, platform)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling BrandingApi->create_branding_drop_release_retry: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **platform** | **str**|  |

### Return type

**CreateBrandingDropReleaseRetryResponse**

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

# **create_branding_drop_restock_run**
> CreateBrandingDropRestockRunResponse create_branding_drop_restock_run(id)

Restock run for a sold-out or ended drop: a link-only group buy on one of its restocked listings ({ platformListingId?, tiers, goalQty?, minQtyToProceed?, perBuyerMax?, days?, paymentMode?, priorityHours?, title?, description?, shareCopy? }). Waitlisted, raffle-losing and notify entrants of the drop are told and join first for priorityHours. One run per drop (409 after).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import branding_api
from crossly.model.branding.create_branding_drop_restock_run_request import CreateBrandingDropRestockRunRequest
from crossly.model.branding.create_branding_drop_restock_run_response import CreateBrandingDropRestockRunResponse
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
    api_instance = branding_api.BrandingApi(api_client)
    id = "id_example" # str | 
    create_branding_drop_restock_run_request = CreateBrandingDropRestockRunRequest(
        tiers=[
            MinQtyPriceCents(
                min_qty=3.14,
                price_cents=3.14,
            ),
        ],
        platform_listing_id="platform_listing_id_example",
        title="title_example",
        description="description_example",
        goal_qty=3.14,
        min_qty_to_proceed=3.14,
        per_buyer_max=3.14,
        days=3.14,
        payment_mode="authorize",
        priority_hours=3.14,
        share_copy="share_copy_example",
    ) # CreateBrandingDropRestockRunRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Restock run for a sold-out or ended drop: a link-only group buy on one of its restocked listings ({ platformListingId?, tiers, goalQty?, minQtyToProceed?, perBuyerMax?, days?, paymentMode?, priorityHours?, title?, description?, shareCopy? }). Waitlisted, raffle-losing and notify entrants of the drop are told and join first for priorityHours. One run per drop (409 after).
        api_response = api_instance.create_branding_drop_restock_run(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling BrandingApi->create_branding_drop_restock_run: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Restock run for a sold-out or ended drop: a link-only group buy on one of its restocked listings ({ platformListingId?, tiers, goalQty?, minQtyToProceed?, perBuyerMax?, days?, paymentMode?, priorityHours?, title?, description?, shareCopy? }). Waitlisted, raffle-losing and notify entrants of the drop are told and join first for priorityHours. One run per drop (409 after).
        api_response = api_instance.create_branding_drop_restock_run(id, create_branding_drop_restock_run_request=create_branding_drop_restock_run_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling BrandingApi->create_branding_drop_restock_run: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_branding_drop_restock_run_request** | **CreateBrandingDropRestockRunRequest**|  | [optional]

### Return type

**CreateBrandingDropRestockRunResponse**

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

# **create_branding_event_cancel**
> CreateBrandingEventCancelResponse create_branding_event_cancel(id, reason_request2)

Cancel a published event with the reason attendees see.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import branding_api
from crossly.model.common.error import Error
from crossly.model.common.reason_request2 import ReasonRequest2
from crossly.model.branding.create_branding_event_cancel_response import CreateBrandingEventCancelResponse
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
    api_instance = branding_api.BrandingApi(api_client)
    id = "id_example" # str | 
    reason_request2 = ReasonRequest2(
        reason="reason_example",
    ) # ReasonRequest2 | 

    # example passing only required values which don't have defaults set
    try:
        # Cancel a published event with the reason attendees see.
        api_response = api_instance.create_branding_event_cancel(id, reason_request2)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling BrandingApi->create_branding_event_cancel: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **reason_request2** | **ReasonRequest2**|  |

### Return type

**CreateBrandingEventCancelResponse**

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

# **create_branding_event_check_in**
> CreateBrandingEventCheckInResponse create_branding_event_check_in(id, create_branding_event_check_in_request)

Check a ticket in at the door by its QR token.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import branding_api
from crossly.model.branding.create_branding_event_check_in_response import CreateBrandingEventCheckInResponse
from crossly.model.common.error import Error
from crossly.model.branding.create_branding_event_check_in_request import CreateBrandingEventCheckInRequest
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
    api_instance = branding_api.BrandingApi(api_client)
    id = "id_example" # str | 
    create_branding_event_check_in_request = CreateBrandingEventCheckInRequest(
        qr_token="qr_token_example",
    ) # CreateBrandingEventCheckInRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Check a ticket in at the door by its QR token.
        api_response = api_instance.create_branding_event_check_in(id, create_branding_event_check_in_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling BrandingApi->create_branding_event_check_in: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_branding_event_check_in_request** | **CreateBrandingEventCheckInRequest**|  |

### Return type

**CreateBrandingEventCheckInResponse**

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

# **create_branding_event_message**
> CreateBrandingEventMessageResponse create_branding_event_message(id, create_branding_event_message_request)

Message the event's attendees: all, going, or ticketed.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import branding_api
from crossly.model.branding.create_branding_event_message_response import CreateBrandingEventMessageResponse
from crossly.model.common.error import Error
from crossly.model.branding.create_branding_event_message_request import CreateBrandingEventMessageRequest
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
    api_instance = branding_api.BrandingApi(api_client)
    id = "id_example" # str | 
    create_branding_event_message_request = CreateBrandingEventMessageRequest(
        body="body_example",
        audience="all",
    ) # CreateBrandingEventMessageRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Message the event's attendees: all, going, or ticketed.
        api_response = api_instance.create_branding_event_message(id, create_branding_event_message_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling BrandingApi->create_branding_event_message: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_branding_event_message_request** | **CreateBrandingEventMessageRequest**|  |

### Return type

**CreateBrandingEventMessageResponse**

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

# **delete_branding_drop**
> DeleteBrandingDropResponse delete_branding_drop(id)

Delete a draft, or cancel a scheduled drop. A live drop is ended with the end control.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import branding_api
from crossly.model.branding.delete_branding_drop_response import DeleteBrandingDropResponse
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
    api_instance = branding_api.BrandingApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Delete a draft, or cancel a scheduled drop. A live drop is ended with the end control.
        api_response = api_instance.delete_branding_drop(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling BrandingApi->delete_branding_drop: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**DeleteBrandingDropResponse**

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

# **get_branding_brand**
> GetBrandingBrandResponse get_branding_brand()

Your brand profile (approved brand partners).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import branding_api
from crossly.model.common.error import Error
from crossly.model.branding.get_branding_brand_response import GetBrandingBrandResponse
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
    api_instance = branding_api.BrandingApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your brand profile (approved brand partners).
        api_response = api_instance.get_branding_brand()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling BrandingApi->get_branding_brand: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetBrandingBrandResponse**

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

# **get_branding_brand_term**
> GetBrandingBrandTermResponse get_branding_brand_term()

Your partner terms (fee, drops per month, units per drop, self-publish, pre-bids, promotion tier), this month's drop usage and the terms history.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import branding_api
from crossly.model.branding.get_branding_brand_term_response import GetBrandingBrandTermResponse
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
    api_instance = branding_api.BrandingApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your partner terms (fee, drops per month, units per drop, self-publish, pre-bids, promotion tier), this month's drop usage and the terms history.
        api_response = api_instance.get_branding_brand_term()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling BrandingApi->get_branding_brand_term: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetBrandingBrandTermResponse**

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

# **get_branding_business_verification**
> GetBrandingBusinessVerificationResponse get_branding_business_verification()

Whether your Stripe account is a verified business (company, EIN/tax id verified, payouts on), with reasons and the page to fix it.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import branding_api
from crossly.model.branding.get_branding_business_verification_response import GetBrandingBusinessVerificationResponse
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
    api_instance = branding_api.BrandingApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Whether your Stripe account is a verified business (company, EIN/tax id verified, payouts on), with reasons and the page to fix it.
        api_response = api_instance.get_branding_business_verification()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling BrandingApi->get_branding_business_verification: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetBrandingBusinessVerificationResponse**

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

# **get_branding_drop**
> GetBrandingDropResponse get_branding_drop(id)

One of your drops.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import branding_api
from crossly.model.common.error import Error
from crossly.model.branding.get_branding_drop_response import GetBrandingDropResponse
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
    api_instance = branding_api.BrandingApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # One of your drops.
        api_response = api_instance.get_branding_drop(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling BrandingApi->get_branding_drop: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetBrandingDropResponse**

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

# **get_branding_event**
> GetBrandingEventResponse get_branding_event()

Your events: upcoming grouped by date (today, this_week, later), or past.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import branding_api
from crossly.model.branding.get_branding_event_response import GetBrandingEventResponse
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
    api_instance = branding_api.BrandingApi(api_client)
    scope = "upcoming" # str |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Your events: upcoming grouped by date (today, this_week, later), or past.
        api_response = api_instance.get_branding_event(scope=scope)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling BrandingApi->get_branding_event: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **scope** | **str**|  | [optional]

### Return type

**GetBrandingEventResponse**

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

# **get_branding_setting**
> GetBrandingSettingResponse get_branding_setting()

The store’s Branding defaults new drops start from: timezone, notifyFollowers, botQueue, botCaptcha, cartHoldMinutes, leftovers.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import branding_api
from crossly.model.branding.get_branding_setting_response import GetBrandingSettingResponse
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
    api_instance = branding_api.BrandingApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # The store’s Branding defaults new drops start from: timezone, notifyFollowers, botQueue, botCaptcha, cartHoldMinutes, leftovers.
        api_response = api_instance.get_branding_setting()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling BrandingApi->get_branding_setting: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetBrandingSettingResponse**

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

# **list_branding_brand_seller_search**
> ListBrandingBrandSellerSearchResponse list_branding_brand_seller_search()

Find a store to authorise by its name or slug (?q=, at least 2 characters).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import branding_api
from crossly.model.common.error import Error
from crossly.model.branding.list_branding_brand_seller_search_response import ListBrandingBrandSellerSearchResponse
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
    api_instance = branding_api.BrandingApi(api_client)
    q = "q_example" # str |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Find a store to authorise by its name or slug (?q=, at least 2 characters).
        api_response = api_instance.list_branding_brand_seller_search(q=q)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling BrandingApi->list_branding_brand_seller_search: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **q** | **str**|  | [optional]

### Return type

**ListBrandingBrandSellerSearchResponse**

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

# **list_branding_brand_sellers**
> ListBrandingBrandSellersResponse list_branding_brand_sellers()

Your authorised sellers (approved brand partners), each with its store name and status.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import branding_api
from crossly.model.branding.list_branding_brand_sellers_response import ListBrandingBrandSellersResponse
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
    api_instance = branding_api.BrandingApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your authorised sellers (approved brand partners), each with its store name and status.
        api_response = api_instance.list_branding_brand_sellers()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling BrandingApi->list_branding_brand_sellers: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListBrandingBrandSellersResponse**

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

# **list_branding_drop_buyers**
> ListBrandingDropBuyersResponse list_branding_drop_buyers(id)

A drop's buyers: public username, units claimed, order id and when, oldest first.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import branding_api
from crossly.model.branding.list_branding_drop_buyers_response import ListBrandingDropBuyersResponse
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
    api_instance = branding_api.BrandingApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # A drop's buyers: public username, units claimed, order id and when, oldest first.
        api_response = api_instance.list_branding_drop_buyers(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling BrandingApi->list_branding_drop_buyers: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**ListBrandingDropBuyersResponse**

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

# **list_branding_drop_vault_fulfilment**
> ListLiveStreamVaultFulfilmentResponse list_branding_drop_vault_fulfilment(id)

A vault-held drop's sales the Crossly vault ships, oldest first: each order, whether the vault is shipping it (vault_ships), waits for its ship fee (awaiting_payment) or shipped it, with the tracking.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import branding_api
from crossly.model.common.error import Error
from crossly.model.live.list_live_stream_vault_fulfilment_response import ListLiveStreamVaultFulfilmentResponse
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
    api_instance = branding_api.BrandingApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # A vault-held drop's sales the Crossly vault ships, oldest first: each order, whether the vault is shipping it (vault_ships), waits for its ship fee (awaiting_payment) or shipped it, with the tracking.
        api_response = api_instance.list_branding_drop_vault_fulfilment(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling BrandingApi->list_branding_drop_vault_fulfilment: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**ListLiveStreamVaultFulfilmentResponse**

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

# **list_branding_drops**
> ListBrandingDropsResponse list_branding_drops()

Your drops, newest first, with config, waves, counts (entries, holding, sold, buyers) and phase. ?scope=upcoming|live|past|drafts|all.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import branding_api
from crossly.model.branding.list_branding_drops_response import ListBrandingDropsResponse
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
    api_instance = branding_api.BrandingApi(api_client)
    scope = "all" # str |  (optional)
    limit = 3.14 # float |  (optional)
    cursor = "cursor_example" # str |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Your drops, newest first, with config, waves, counts (entries, holding, sold, buyers) and phase. ?scope=upcoming|live|past|drafts|all.
        api_response = api_instance.list_branding_drops(scope=scope, limit=limit, cursor=cursor)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling BrandingApi->list_branding_drops: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **scope** | **str**|  | [optional]
 **limit** | **float**|  | [optional]
 **cursor** | **str**|  | [optional]

### Return type

**ListBrandingDropsResponse**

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

# **update_branding_brand**
> GetBrandingBrandResponse update_branding_brand()

Edit your brand profile: logoUrl, bannerUrl, story, links.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import branding_api
from crossly.model.common.error import Error
from crossly.model.branding.get_branding_brand_response import GetBrandingBrandResponse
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
    api_instance = branding_api.BrandingApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Edit your brand profile: logoUrl, bannerUrl, story, links.
        api_response = api_instance.update_branding_brand()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling BrandingApi->update_branding_brand: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetBrandingBrandResponse**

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

# **update_branding_brand_seller**
> UpdateBrandingBrandSellerResponse update_branding_brand_seller(update_branding_brand_seller_request)

Authorise a seller to sell your brand, or revoke them: { sellerUserId, status: active|revoked, note? }.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import branding_api
from crossly.model.branding.update_branding_brand_seller_request import UpdateBrandingBrandSellerRequest
from crossly.model.branding.update_branding_brand_seller_response import UpdateBrandingBrandSellerResponse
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
    api_instance = branding_api.BrandingApi(api_client)
    update_branding_brand_seller_request = UpdateBrandingBrandSellerRequest(
        seller_user_id="seller_user_id_example",
        status="active",
        note="note_example",
    ) # UpdateBrandingBrandSellerRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Authorise a seller to sell your brand, or revoke them: { sellerUserId, status: active|revoked, note? }.
        api_response = api_instance.update_branding_brand_seller(update_branding_brand_seller_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling BrandingApi->update_branding_brand_seller: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_branding_brand_seller_request** | **UpdateBrandingBrandSellerRequest**|  |

### Return type

**UpdateBrandingBrandSellerResponse**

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

# **update_branding_drop**
> CreateBrandingDropResponse update_branding_drop(id, update_branding_drop_request)

Edit a drop that is not live yet. A published drop refuses rule problems (400 drop_config_problems).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import branding_api
from crossly.model.branding.create_branding_drop_response import CreateBrandingDropResponse
from crossly.model.common.error import Error
from crossly.model.branding.update_branding_drop_request import UpdateBrandingDropRequest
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
    api_instance = branding_api.BrandingApi(api_client)
    id = "id_example" # str | 
    update_branding_drop_request = UpdateBrandingDropRequest(
        name="name_example",
        description="description_example",
        cover_image_url="cover_image_url_example",
        config={
            "key": None,
        },
    ) # UpdateBrandingDropRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Edit a drop that is not live yet. A published drop refuses rule problems (400 drop_config_problems).
        api_response = api_instance.update_branding_drop(id, update_branding_drop_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling BrandingApi->update_branding_drop: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_branding_drop_request** | **UpdateBrandingDropRequest**|  |

### Return type

**CreateBrandingDropResponse**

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

# **update_branding_event_setting**
> UpdateBrandingEventSettingResponse update_branding_event_setting(id, update_branding_event_setting_request)

Save an event's full settings (where, access, reminders, check-in, recording, linked drops) and ticket tiers.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import branding_api
from crossly.model.branding.update_branding_event_setting_request import UpdateBrandingEventSettingRequest
from crossly.model.common.error import Error
from crossly.model.branding.update_branding_event_setting_response import UpdateBrandingEventSettingResponse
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
    api_instance = branding_api.BrandingApi(api_client)
    id = "id_example" # str | 
    update_branding_event_setting_request = UpdateBrandingEventSettingRequest(
        config={
            "key": None,
        },
        tiers=[
            None,
        ],
    ) # UpdateBrandingEventSettingRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Save an event's full settings (where, access, reminders, check-in, recording, linked drops) and ticket tiers.
        api_response = api_instance.update_branding_event_setting(id, update_branding_event_setting_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling BrandingApi->update_branding_event_setting: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_branding_event_setting_request** | **UpdateBrandingEventSettingRequest**|  |

### Return type

**UpdateBrandingEventSettingResponse**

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

# **update_branding_setting**
> GetBrandingSettingResponse update_branding_setting()

Change the store’s Branding defaults (any subset of the fields).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import branding_api
from crossly.model.branding.update_branding_setting_request import UpdateBrandingSettingRequest
from crossly.model.branding.get_branding_setting_response import GetBrandingSettingResponse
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
    api_instance = branding_api.BrandingApi(api_client)
    update_branding_setting_request = UpdateBrandingSettingRequest(
        timezone="timezone_example",
        notify_followers=True,
        bot_queue=True,
        bot_captcha=True,
        cart_hold_minutes=3.14,
        leftovers="close",
    ) # UpdateBrandingSettingRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Change the store’s Branding defaults (any subset of the fields).
        api_response = api_instance.update_branding_setting(update_branding_setting_request=update_branding_setting_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling BrandingApi->update_branding_setting: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_branding_setting_request** | **UpdateBrandingSettingRequest**|  | [optional]

### Return type

**GetBrandingSettingResponse**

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

