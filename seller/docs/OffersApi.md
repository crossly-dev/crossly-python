# crossly.OffersApi

All URIs are relative to *https://crossly.net/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_offer_respond**](OffersApi.md#create_offer_respond) | **POST** /v1/offers/{id}/respond | Accept, decline, or counter a buyer offer on a Crossly marketplace listing. The response carries floorCents and floorSource (listing | item | break_even | null): your floor for that listing, null for a bundle.
[**create_offer_rule**](OffersApi.md#create_offer_rule) | **POST** /v1/offer-rules | Make offer rules for a marketplace.
[**create_offer_rule_copy**](OffersApi.md#create_offer_rule_copy) | **POST** /v1/offer-rules/{id}/copy | Copy offer rules to other marketplaces.
[**create_offer_rule_run_now**](OffersApi.md#create_offer_rule_run_now) | **POST** /v1/offer-rules/run-now | Run the offer rules now on the open incoming offers: a preview, or with &#x60;confirm: true&#x60; the answers.
[**delete_offer_rule**](OffersApi.md#delete_offer_rule) | **DELETE** /v1/offer-rules/{id} | Remove offer rules. Their past runs stay in the workflow history.
[**get_listing_offer_floor**](OffersApi.md#get_listing_offer_floor) | **GET** /v1/listings/{id}/offer-floor | The lowest price an offer may be accepted or countered at for this listing on a platform: grossCents, origin (listing | item | break_even | null), text, and the same as floorCents + floorSource.
[**get_offer**](OffersApi.md#get_offer) | **GET** /v1/offers | List buyer offers on your Crossly marketplace listings, including bundles.
[**get_offer_rule**](OffersApi.md#get_offer_rule) | **GET** /v1/offer-rules/{id} | One offer rule set.
[**list_offer_rule_activity**](OffersApi.md#list_offer_rule_activity) | **GET** /v1/offer-rules/activity | What the offer rules did, newest first: one row per like or watch, with the offer sent or why it was skipped.
[**list_offer_rules**](OffersApi.md#list_offer_rules) | **GET** /v1/offer-rules | List offer rules: one rule set per marketplace with its price bands, exclusions, delay and follow-ups.
[**update_offer_rule**](OffersApi.md#update_offer_rule) | **PATCH** /v1/offer-rules/{id} | Change offer rules (name, the whole config) or turn them on / off with &#x60;active&#x60;.


# **create_offer_respond**
> CreateOfferRespondResponse create_offer_respond(id, create_offer_respond_request)

Accept, decline, or counter a buyer offer on a Crossly marketplace listing. The response carries floorCents and floorSource (listing | item | break_even | null): your floor for that listing, null for a bundle.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import offers_api
from crossly.model.common.error import Error
from crossly.model.offer.create_offer_respond_request import CreateOfferRespondRequest
from crossly.model.offer.create_offer_respond_response import CreateOfferRespondResponse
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
    api_instance = offers_api.OffersApi(api_client)
    id = "id_example" # str | Offer UUID.
    create_offer_respond_request = CreateOfferRespondRequest(
        action="accept",
        counter_cents=1,
    ) # CreateOfferRespondRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Accept, decline, or counter a buyer offer on a Crossly marketplace listing. The response carries floorCents and floorSource (listing | item | break_even | null): your floor for that listing, null for a bundle.
        api_response = api_instance.create_offer_respond(id, create_offer_respond_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OffersApi->create_offer_respond: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| Offer UUID. |
 **create_offer_respond_request** | **CreateOfferRespondRequest**|  |

### Return type

**CreateOfferRespondResponse**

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

# **create_offer_rule**
> CreateOfferRuleResponse create_offer_rule()

Make offer rules for a marketplace.

Bands are price ranges in cents (`toCents` exclusive, null = unlimited on the last band) with a discount each; `basis` \"original\" prices the band and the offer off the listing's first recorded price. Every offer respects the seller's offer floor. 400 with the reason when bands overlap, a follow-up comes sooner than the marketplace allows or the total discount is too deep; 409 `offer_rule_set_exists` when the marketplace already has rules in this store; 402 at the plan's automation limit.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import offers_api
from crossly.model.common.error import Error
from crossly.model.offer.create_offer_rule_response import CreateOfferRuleResponse
from crossly.model.offer.create_offer_rule_request import CreateOfferRuleRequest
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
    api_instance = offers_api.OffersApi(api_client)
    create_offer_rule_request = CreateOfferRuleRequest(
        platform="platform_example",
        config=CreateOfferRuleRequestConfig(
            bands=[
                CreateOfferRuleRequestConfigBands(
                    from_cents=3.14,
                    to_cents=3.14,
                    discount_percent=3.14,
                ),
            ],
            basis="current",
            exclusions=CreateOfferRuleRequestConfigExclusions(
                conditions=[
                    CreateOfferRuleRequestConfigExclusionsConditionsItem("new"),
                ],
                categories=[
                    "categories_example",
                ],
                labels=[
                    "labels_example",
                ],
                listed_within_hours=3.14,
                sku_contains=[
                    "sku_contains_example",
                ],
                title_contains=[
                    "title_contains_example",
                ],
            ),
            delay_minutes=3.14,
            follow_ups=[
                CreateOfferRuleRequestConfigFollowUps(
                    after_hours=3.14,
                    extra_percent=3.14,
                ),
            ],
            shipping_free=True,
        ),
        name="name_example",
        active=True,
    ) # CreateOfferRuleRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Make offer rules for a marketplace.
        api_response = api_instance.create_offer_rule(create_offer_rule_request=create_offer_rule_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OffersApi->create_offer_rule: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_offer_rule_request** | **CreateOfferRuleRequest**|  | [optional]

### Return type

**CreateOfferRuleResponse**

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

# **create_offer_rule_copy**
> CreateOfferRuleCopyResponse create_offer_rule_copy(id)

Copy offer rules to other marketplaces.

Each platform reports `created` (new rules, off), `updated` (with overwrite), `exists`, `unsupported` or `invalid` (with the reason: e.g. a follow-up sooner than that marketplace allows).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import offers_api
from crossly.model.common.error import Error
from crossly.model.offer.create_offer_rule_copy_request import CreateOfferRuleCopyRequest
from crossly.model.offer.create_offer_rule_copy_response import CreateOfferRuleCopyResponse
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
    api_instance = offers_api.OffersApi(api_client)
    id = "id_example" # str | 
    create_offer_rule_copy_request = CreateOfferRuleCopyRequest(
        platforms=[
            "platforms_example",
        ],
        overwrite=True,
    ) # CreateOfferRuleCopyRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Copy offer rules to other marketplaces.
        api_response = api_instance.create_offer_rule_copy(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OffersApi->create_offer_rule_copy: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Copy offer rules to other marketplaces.
        api_response = api_instance.create_offer_rule_copy(id, create_offer_rule_copy_request=create_offer_rule_copy_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OffersApi->create_offer_rule_copy: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_offer_rule_copy_request** | **CreateOfferRuleCopyRequest**|  | [optional]

### Return type

**CreateOfferRuleCopyResponse**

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

# **create_offer_rule_run_now**
> CreateOfferRuleRunNowResponse create_offer_rule_run_now()

Run the offer rules now on the open incoming offers: a preview, or with `confirm: true` the answers.

Each open offer (a thread with a pending offer; `conversationIds` narrows it, at most 50 per call) is answered by the seller’s active \"Answer offers automatically\" workflow steps, with the seller’s offer floor and break-even guard. Without `confirm` nothing is sent: `results` says per offer what would happen (`action` accept, counter at `counterCents`, decline, or none with the `reason`). With `confirm: true` the answers go to the marketplaces and `sent` says which went out.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import offers_api
from crossly.model.common.error import Error
from crossly.model.offer.create_offer_rule_run_now_response import CreateOfferRuleRunNowResponse
from crossly.model.offer.create_offer_rule_run_now_request import CreateOfferRuleRunNowRequest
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
    api_instance = offers_api.OffersApi(api_client)
    create_offer_rule_run_now_request = CreateOfferRuleRunNowRequest(
        confirm=True,
        conversation_ids=[
            "conversation_ids_example",
        ],
    ) # CreateOfferRuleRunNowRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Run the offer rules now on the open incoming offers: a preview, or with `confirm: true` the answers.
        api_response = api_instance.create_offer_rule_run_now(create_offer_rule_run_now_request=create_offer_rule_run_now_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OffersApi->create_offer_rule_run_now: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_offer_rule_run_now_request** | **CreateOfferRuleRunNowRequest**|  | [optional]

### Return type

**CreateOfferRuleRunNowResponse**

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

# **delete_offer_rule**
> DeleteStoryResponse delete_offer_rule(id)

Remove offer rules. Their past runs stay in the workflow history.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import offers_api
from crossly.model.common.error import Error
from crossly.model.story.delete_story_response import DeleteStoryResponse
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
    api_instance = offers_api.OffersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Remove offer rules. Their past runs stay in the workflow history.
        api_response = api_instance.delete_offer_rule(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OffersApi->delete_offer_rule: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**DeleteStoryResponse**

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

# **get_listing_offer_floor**
> GetListingOfferFloorResponse get_listing_offer_floor(platform, id)

The lowest price an offer may be accepted or countered at for this listing on a platform: grossCents, origin (listing | item | break_even | null), text, and the same as floorCents + floorSource.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import offers_api
from crossly.model.listing.get_listing_offer_floor_response import GetListingOfferFloorResponse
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
    api_instance = offers_api.OffersApi(api_client)
    platform = "platform_example" # str | 
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # The lowest price an offer may be accepted or countered at for this listing on a platform: grossCents, origin (listing | item | break_even | null), text, and the same as floorCents + floorSource.
        api_response = api_instance.get_listing_offer_floor(platform, id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OffersApi->get_listing_offer_floor: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **platform** | **str**|  |
 **id** | **str**|  |

### Return type

**GetListingOfferFloorResponse**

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

# **get_offer**
> GetOfferResponse get_offer()

List buyer offers on your Crossly marketplace listings, including bundles.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import offers_api
from crossly.model.common.error import Error
from crossly.model.offer.get_offer_response import GetOfferResponse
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
    api_instance = offers_api.OffersApi(api_client)
    status = "pending" # str | Filter to one status. Omit for all. (optional)
    limit = 50 # int |  (optional) if omitted the server will use the default value of 50

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # List buyer offers on your Crossly marketplace listings, including bundles.
        api_response = api_instance.get_offer(status=status, limit=limit)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OffersApi->get_offer: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **status** | **str**| Filter to one status. Omit for all. | [optional]
 **limit** | **int**|  | [optional] if omitted the server will use the default value of 50

### Return type

**GetOfferResponse**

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

# **get_offer_rule**
> GetOfferRuleResponse get_offer_rule(id)

One offer rule set.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import offers_api
from crossly.model.common.error import Error
from crossly.model.offer.get_offer_rule_response import GetOfferRuleResponse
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
    api_instance = offers_api.OffersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # One offer rule set.
        api_response = api_instance.get_offer_rule(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OffersApi->get_offer_rule: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetOfferRuleResponse**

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

# **list_offer_rule_activity**
> ListOfferRuleActivityResponse list_offer_rule_activity()

What the offer rules did, newest first: one row per like or watch, with the offer sent or why it was skipped.

`outcome` is sent, skipped, waiting or failed; `step` names the check that decided it and `reason` says why in plain words (an excluded condition, outside every band, under the floor, offered recently…).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import offers_api
from crossly.model.offer.list_offer_rule_activity_response import ListOfferRuleActivityResponse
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
    api_instance = offers_api.OffersApi(api_client)
    rule_set_id = "ruleSetId_example" # str |  (optional)
    limit = 3.14 # float |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # What the offer rules did, newest first: one row per like or watch, with the offer sent or why it was skipped.
        api_response = api_instance.list_offer_rule_activity(rule_set_id=rule_set_id, limit=limit)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OffersApi->list_offer_rule_activity: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **rule_set_id** | **str**|  | [optional]
 **limit** | **float**|  | [optional]

### Return type

**ListOfferRuleActivityResponse**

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

# **list_offer_rules**
> ListOfferRulesResponse list_offer_rules()

List offer rules: one rule set per marketplace with its price bands, exclusions, delay and follow-ups.

`active` is the rule set's workflow switch. `meta.platforms` lists the marketplaces a rule set can be made for, who it offers to there (`likers` or `watchers`), the shortest follow-up gap and the deepest total discount.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import offers_api
from crossly.model.common.error import Error
from crossly.model.offer.list_offer_rules_response import ListOfferRulesResponse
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
    api_instance = offers_api.OffersApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # List offer rules: one rule set per marketplace with its price bands, exclusions, delay and follow-ups.
        api_response = api_instance.list_offer_rules()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OffersApi->list_offer_rules: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListOfferRulesResponse**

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

# **update_offer_rule**
> CreateOfferRuleResponse update_offer_rule(id)

Change offer rules (name, the whole config) or turn them on / off with `active`.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import offers_api
from crossly.model.common.error import Error
from crossly.model.offer.create_offer_rule_response import CreateOfferRuleResponse
from crossly.model.offer.update_offer_rule_request import UpdateOfferRuleRequest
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
    api_instance = offers_api.OffersApi(api_client)
    id = "id_example" # str | 
    update_offer_rule_request = UpdateOfferRuleRequest(
        name="name_example",
        config=CreateOfferRuleRequestConfig(
            bands=[
                CreateOfferRuleRequestConfigBands(
                    from_cents=3.14,
                    to_cents=3.14,
                    discount_percent=3.14,
                ),
            ],
            basis="current",
            exclusions=CreateOfferRuleRequestConfigExclusions(
                conditions=[
                    CreateOfferRuleRequestConfigExclusionsConditionsItem("new"),
                ],
                categories=[
                    "categories_example",
                ],
                labels=[
                    "labels_example",
                ],
                listed_within_hours=3.14,
                sku_contains=[
                    "sku_contains_example",
                ],
                title_contains=[
                    "title_contains_example",
                ],
            ),
            delay_minutes=3.14,
            follow_ups=[
                CreateOfferRuleRequestConfigFollowUps(
                    after_hours=3.14,
                    extra_percent=3.14,
                ),
            ],
            shipping_free=True,
        ),
        active=True,
    ) # UpdateOfferRuleRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Change offer rules (name, the whole config) or turn them on / off with `active`.
        api_response = api_instance.update_offer_rule(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OffersApi->update_offer_rule: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Change offer rules (name, the whole config) or turn them on / off with `active`.
        api_response = api_instance.update_offer_rule(id, update_offer_rule_request=update_offer_rule_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OffersApi->update_offer_rule: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_offer_rule_request** | **UpdateOfferRuleRequest**|  | [optional]

### Return type

**CreateOfferRuleResponse**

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

