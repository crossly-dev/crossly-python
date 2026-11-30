# crossly.DiscountsApi

All URIs are relative to *https://crossly.net/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_automatic_discount**](DiscountsApi.md#create_automatic_discount) | **POST** /v1/automatic-discounts | Create an automatic discount.
[**create_automatic_discount_preview**](DiscountsApi.md#create_automatic_discount_preview) | **POST** /v1/automatic-discounts/preview | Preview a hypothetical cart of your listings against your automatic discounts (or an unsaved draft): what each line gets.
[**create_discount_code**](DiscountsApi.md#create_discount_code) | **POST** /v1/discount-codes | Create a discount code: percent, fixed, free shipping, buy X get Y, spend tiers or a set price, with requirements, item scope, limits (total, per buyer, per day, budget, regions), schedule and stacking.
[**create_discount_code_generate**](DiscountsApi.md#create_discount_code_generate) | **POST** /v1/discount-codes/{id}/generate | Generate up to 5,000 unique single-use codes with this code’s rules (their uses count toward its limits).
[**create_discount_code_pause_all**](DiscountsApi.md#create_discount_code_pause_all) | **POST** /v1/discount-codes/pause-all | Pause every active discount code of the store at once (paused: true), or resume every paused one (paused: false). Archived codes are left alone; returns how many changed.
[**create_discount_code_status**](DiscountsApi.md#create_discount_code_status) | **POST** /v1/discount-codes/{id}/status | Pause, resume (active) or archive a discount code.
[**create_discount_holder**](DiscountsApi.md#create_discount_holder) | **POST** /v1/discounts/holders | Create a Collection holders deal in the store (X-Storefront-Id; default store when omitted).
[**delete_automatic_discount**](DiscountsApi.md#delete_automatic_discount) | **DELETE** /v1/automatic-discounts/{id} | Delete an automatic discount.
[**delete_discount_holder**](DiscountsApi.md#delete_discount_holder) | **DELETE** /v1/discounts/holders/{id} | Delete a Collection holders deal. Returns &#x60;{ ok }&#x60;.
[**get_discount_code**](DiscountsApi.md#get_discount_code) | **GET** /v1/discount-codes/{id} | One discount code with its rules and usage.
[**get_discount_code_share**](DiscountsApi.md#get_discount_code_share) | **GET** /v1/discount-codes/{id}/share | The share link that pre-applies the code at checkout (the store page with ?code&#x3D;) and a QR code of it as a PNG data URL.
[**get_discount_holder**](DiscountsApi.md#get_discount_holder) | **GET** /v1/discounts/holders/{id} | One Collection holders deal with its usage (uses, cents given).
[**list_automatic_discounts**](DiscountsApi.md#list_automatic_discounts) | **GET** /v1/automatic-discounts | Your automatic discounts (buy more, save more): quantity and mixed-item tiers, scope, channels and schedule.
[**list_discount_code_redemptions**](DiscountsApi.md#list_discount_code_redemptions) | **GET** /v1/discount-codes/{id}/redemptions | A code’s usage history: orders, masked buyers, region, channel and the amount given, newest first.
[**list_discount_codes**](DiscountsApi.md#list_discount_codes) | **GET** /v1/discount-codes | Your discount codes: kind, status (active, scheduled, paused, expired, exhausted, archived), every rule, and usage.
[**list_discount_holders**](DiscountsApi.md#list_discount_holders) | **GET** /v1/discounts/holders | The store’s Collection holders deals: a percent off for buyers holding any token of a collection (by chain + contract), with scope, channels, schedule, stacking and limits.
[**update_automatic_discount**](DiscountsApi.md#update_automatic_discount) | **PUT** /v1/automatic-discounts/{id} | Replace an automatic discount.
[**update_discount_code**](DiscountsApi.md#update_discount_code) | **PATCH** /v1/discount-codes/{id} | Update a discount code. The code itself can be renamed only until it is first used.
[**update_discount_holder**](DiscountsApi.md#update_discount_holder) | **PUT** /v1/discounts/holders/{id} | Replace a Collection holders deal.


# **create_automatic_discount**
> CreateAutomaticDiscountResponse create_automatic_discount(create_automatic_discount_request)

Create an automatic discount.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import discounts_api
from crossly.model.automatic.create_automatic_discount_request import CreateAutomaticDiscountRequest
from crossly.model.automatic.create_automatic_discount_response import CreateAutomaticDiscountResponse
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
    api_instance = discounts_api.DiscountsApi(api_client)
    create_automatic_discount_request = CreateAutomaticDiscountRequest(
        name="name_example",
        kind="quantity",
        tiers=[
            MinQtyPercentBps(
                min_qty=3.14,
                percent_bps=3.14,
            ),
        ],
        applies_to=CreateAutomaticDiscountRequestAppliesTo(
            mode="all",
            listing_ids=[
                "listing_ids_example",
            ],
            categories=[
                "categories_example",
            ],
            tags=[
                "tags_example",
            ],
            brands=[
                "brands_example",
            ],
            conditions=[
                "conditions_example",
            ],
            collection_ids=[
                "collection_ids_example",
            ],
            catalog_ids=[
                "catalog_ids_example",
            ],
            price_min_cents=3.14,
            price_max_cents=3.14,
        ),
        exclusions=CreateAutomaticDiscountRequestExclusions(
            sale_items=True,
            listing_ids=[
                "listing_ids_example",
            ],
            tags=[
                "tags_example",
            ],
        ),
        channels=[
            CreateAutomaticDiscountRequestChannelsItem("storefront"),
        ],
        schedule=CreateAutomaticDiscountRequestSchedule(
            starts_at="starts_at_example",
            ends_at="ends_at_example",
            windows=[
                CreateAutomaticDiscountRequestScheduleWindows(
                    start_minute=3.14,
                    end_minute=3.14,
                    days=[
                        3.14,
                    ],
                ),
            ],
            time_zone="store",
            store_time_zone="store_time_zone_example",
        ),
        stacking=CreateAutomaticDiscountRequestStacking(
            with_automatic=True,
            with_loyalty=True,
            with_other_codes=True,
            priority=3.14,
        ),
        active=True,
    ) # CreateAutomaticDiscountRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Create an automatic discount.
        api_response = api_instance.create_automatic_discount(create_automatic_discount_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->create_automatic_discount: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_automatic_discount_request** | **CreateAutomaticDiscountRequest**|  |

### Return type

**CreateAutomaticDiscountResponse**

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

# **create_automatic_discount_preview**
> CreateAutomaticDiscountPreviewResponse create_automatic_discount_preview(create_automatic_discount_preview_request)

Preview a hypothetical cart of your listings against your automatic discounts (or an unsaved draft): what each line gets.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import discounts_api
from crossly.model.automatic.create_automatic_discount_preview_request import CreateAutomaticDiscountPreviewRequest
from crossly.model.common.error import Error
from crossly.model.automatic.create_automatic_discount_preview_response import CreateAutomaticDiscountPreviewResponse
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
    api_instance = discounts_api.DiscountsApi(api_client)
    create_automatic_discount_preview_request = CreateAutomaticDiscountPreviewRequest(
        cart=[
            CreateAutomaticDiscountPreviewRequestCart(
                platform_listing_id="platform_listing_id_example",
                quantity=3.14,
                unit_price_cents=3.14,
            ),
        ],
        draft=CreateAutomaticDiscountPreviewRequestDraft(
            name="name_example",
            kind="quantity",
            tiers=[
                MinQtyPercentBps(
                    min_qty=3.14,
                    percent_bps=3.14,
                ),
            ],
            applies_to=CreateAutomaticDiscountRequestAppliesTo(
                mode="all",
                listing_ids=[
                    "listing_ids_example",
                ],
                categories=[
                    "categories_example",
                ],
                tags=[
                    "tags_example",
                ],
                brands=[
                    "brands_example",
                ],
                conditions=[
                    "conditions_example",
                ],
                collection_ids=[
                    "collection_ids_example",
                ],
                catalog_ids=[
                    "catalog_ids_example",
                ],
                price_min_cents=3.14,
                price_max_cents=3.14,
            ),
            exclusions=CreateAutomaticDiscountRequestExclusions(
                sale_items=True,
                listing_ids=[
                    "listing_ids_example",
                ],
                tags=[
                    "tags_example",
                ],
            ),
            channels=[
                CreateAutomaticDiscountPreviewRequestDraftChannelsItem("storefront"),
            ],
            schedule=CreateDiscountCodeRequestRulesSchedule(
                starts_at="starts_at_example",
                ends_at="ends_at_example",
                windows=[
                    {
                        "key": None,
                    },
                ],
                time_zone="store",
                store_time_zone="store_time_zone_example",
            ),
            stacking=CreateAutomaticDiscountRequestStacking(
                with_automatic=True,
                with_loyalty=True,
                with_other_codes=True,
                priority=3.14,
            ),
            active=True,
        ),
    ) # CreateAutomaticDiscountPreviewRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Preview a hypothetical cart of your listings against your automatic discounts (or an unsaved draft): what each line gets.
        api_response = api_instance.create_automatic_discount_preview(create_automatic_discount_preview_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->create_automatic_discount_preview: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_automatic_discount_preview_request** | **CreateAutomaticDiscountPreviewRequest**|  |

### Return type

**CreateAutomaticDiscountPreviewResponse**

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

# **create_discount_code**
> DiscountCodeResponse create_discount_code(create_discount_code_request)

Create a discount code: percent, fixed, free shipping, buy X get Y, spend tiers or a set price, with requirements, item scope, limits (total, per buyer, per day, budget, regions), schedule and stacking.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import discounts_api
from crossly.model.common.discount_code_response import DiscountCodeResponse
from crossly.model.common.error import Error
from crossly.model.discount.create_discount_code_request import CreateDiscountCodeRequest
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
    api_instance = discounts_api.DiscountsApi(api_client)
    create_discount_code_request = CreateDiscountCodeRequest(
        code="code_example",
        kind="fixed",
        name="name_example",
        rules=CreateDiscountCodeRequestRules(
            value=CreateDiscountCodeRequestRulesValue(
                percent_bps=3.14,
                amount_cents=3.14,
                max_discount_cents=3.14,
                rounding="none",
            ),
            bxgy=CreateDiscountCodeRequestRulesBxgy(
                buy_qty=3.14,
                get_qty=3.14,
                target="same",
                get_listing_ids=[
                    "get_listing_ids_example",
                ],
                reward="free",
                reward_bps=3.14,
                max_applications=3.14,
            ),
            spend_tiers=[
                CreateDiscountCodeRequestRulesSpendTiers(
                    min_subtotal_cents=3.14,
                    off_cents=3.14,
                ),
            ],
            fixed_price_set=CreateDiscountCodeRequestRulesFixedPriceSet(
                qty=3.14,
                price_cents=3.14,
            ),
            requirements=CreateDiscountCodeRequestRulesRequirements(
                min_subtotal_cents=3.14,
                min_item_count=3.14,
                first_order_only=True,
                returning_only=True,
                must_follow_store=True,
                loyalty_tier_min_id="loyalty_tier_min_id_example",
                verified_trade_buyer=True,
                channel="retail",
            ),
            applies_to=CreateAutomaticDiscountRequestAppliesTo(
                mode="all",
                listing_ids=[
                    "listing_ids_example",
                ],
                categories=[
                    "categories_example",
                ],
                tags=[
                    "tags_example",
                ],
                brands=[
                    "brands_example",
                ],
                conditions=[
                    "conditions_example",
                ],
                collection_ids=[
                    "collection_ids_example",
                ],
                catalog_ids=[
                    "catalog_ids_example",
                ],
                price_min_cents=3.14,
                price_max_cents=3.14,
            ),
            exclusions=CreateAutomaticDiscountRequestExclusions(
                sale_items=True,
                listing_ids=[
                    "listing_ids_example",
                ],
                tags=[
                    "tags_example",
                ],
            ),
            limits=CreateDiscountCodeRequestRulesLimits(
                total_uses=3.14,
                uses_per_buyer=3.14,
                uses_per_day=3.14,
                budget_cents=3.14,
                one_per_order=True,
                regions=CreateDiscountCodeRequestRulesLimitsRegions(
                    allow_countries=[
                        "allow_countries_example",
                    ],
                    block_countries=[
                        "block_countries_example",
                    ],
                    allow_states=[
                        "allow_states_example",
                    ],
                    block_states=[
                        "block_states_example",
                    ],
                    allow_postal_prefixes=[
                        "allow_postal_prefixes_example",
                    ],
                    block_postal_prefixes=[
                        "block_postal_prefixes_example",
                    ],
                    caps=[
                        {
                            "key": None,
                        },
                    ],
                ),
            ),
            schedule=CreateDiscountCodeRequestRulesSchedule(
                starts_at="starts_at_example",
                ends_at="ends_at_example",
                windows=[
                    {
                        "key": None,
                    },
                ],
                time_zone="store",
                store_time_zone="store_time_zone_example",
            ),
            stacking=CreateAutomaticDiscountRequestStacking(
                with_automatic=True,
                with_loyalty=True,
                with_other_codes=True,
                priority=3.14,
            ),
            delivery="code",
            channels=[
                CreateDiscountCodeRequestRulesChannelsItem("storefront"),
            ],
            display=CreateDiscountCodeRequestRulesDisplay(
                badge=True,
                banner=True,
                banner_text="banner_text_example",
                hidden=True,
            ),
        ),
    ) # CreateDiscountCodeRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Create a discount code: percent, fixed, free shipping, buy X get Y, spend tiers or a set price, with requirements, item scope, limits (total, per buyer, per day, budget, regions), schedule and stacking.
        api_response = api_instance.create_discount_code(create_discount_code_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->create_discount_code: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_discount_code_request** | **CreateDiscountCodeRequest**|  |

### Return type

**DiscountCodeResponse**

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

# **create_discount_code_generate**
> CreateDiscountCodeGenerateResponse create_discount_code_generate(id, create_discount_code_generate_request)

Generate up to 5,000 unique single-use codes with this code’s rules (their uses count toward its limits).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import discounts_api
from crossly.model.common.error import Error
from crossly.model.discount.create_discount_code_generate_request import CreateDiscountCodeGenerateRequest
from crossly.model.discount.create_discount_code_generate_response import CreateDiscountCodeGenerateResponse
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
    api_instance = discounts_api.DiscountsApi(api_client)
    id = "id_example" # str | 
    create_discount_code_generate_request = CreateDiscountCodeGenerateRequest(
        count=3.14,
        prefix="prefix_example",
        length=3.14,
    ) # CreateDiscountCodeGenerateRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Generate up to 5,000 unique single-use codes with this code’s rules (their uses count toward its limits).
        api_response = api_instance.create_discount_code_generate(id, create_discount_code_generate_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->create_discount_code_generate: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_discount_code_generate_request** | **CreateDiscountCodeGenerateRequest**|  |

### Return type

**CreateDiscountCodeGenerateResponse**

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

# **create_discount_code_pause_all**
> CreateDiscountCodePauseAllResponse create_discount_code_pause_all(create_discount_code_pause_all_request)

Pause every active discount code of the store at once (paused: true), or resume every paused one (paused: false). Archived codes are left alone; returns how many changed.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import discounts_api
from crossly.model.discount.create_discount_code_pause_all_response import CreateDiscountCodePauseAllResponse
from crossly.model.common.error import Error
from crossly.model.discount.create_discount_code_pause_all_request import CreateDiscountCodePauseAllRequest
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
    api_instance = discounts_api.DiscountsApi(api_client)
    create_discount_code_pause_all_request = CreateDiscountCodePauseAllRequest(
        paused=True,
    ) # CreateDiscountCodePauseAllRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Pause every active discount code of the store at once (paused: true), or resume every paused one (paused: false). Archived codes are left alone; returns how many changed.
        api_response = api_instance.create_discount_code_pause_all(create_discount_code_pause_all_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->create_discount_code_pause_all: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_discount_code_pause_all_request** | **CreateDiscountCodePauseAllRequest**|  |

### Return type

**CreateDiscountCodePauseAllResponse**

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

# **create_discount_code_status**
> DiscountCodeResponse create_discount_code_status(id, create_discount_code_status_request)

Pause, resume (active) or archive a discount code.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import discounts_api
from crossly.model.common.discount_code_response import DiscountCodeResponse
from crossly.model.discount.create_discount_code_status_request import CreateDiscountCodeStatusRequest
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
    api_instance = discounts_api.DiscountsApi(api_client)
    id = "id_example" # str | 
    create_discount_code_status_request = CreateDiscountCodeStatusRequest(
        status="active",
    ) # CreateDiscountCodeStatusRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Pause, resume (active) or archive a discount code.
        api_response = api_instance.create_discount_code_status(id, create_discount_code_status_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->create_discount_code_status: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_discount_code_status_request** | **CreateDiscountCodeStatusRequest**|  |

### Return type

**DiscountCodeResponse**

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

# **create_discount_holder**
> CreateDiscountHolderResponse create_discount_holder()

Create a Collection holders deal in the store (X-Storefront-Id; default store when omitted).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import discounts_api
from crossly.model.common.error import Error
from crossly.model.discount.create_discount_holder_response import CreateDiscountHolderResponse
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
    api_instance = discounts_api.DiscountsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Create a Collection holders deal in the store (X-Storefront-Id; default store when omitted).
        api_response = api_instance.create_discount_holder()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->create_discount_holder: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**CreateDiscountHolderResponse**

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

# **delete_automatic_discount**
> UpdateGroupBuyResponse delete_automatic_discount(id)

Delete an automatic discount.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import discounts_api
from crossly.model.group.update_group_buy_response import UpdateGroupBuyResponse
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
    api_instance = discounts_api.DiscountsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Delete an automatic discount.
        api_response = api_instance.delete_automatic_discount(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->delete_automatic_discount: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**UpdateGroupBuyResponse**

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

# **delete_discount_holder**
> OkResponse delete_discount_holder(id)

Delete a Collection holders deal. Returns `{ ok }`.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import discounts_api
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
    api_instance = discounts_api.DiscountsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Delete a Collection holders deal. Returns `{ ok }`.
        api_response = api_instance.delete_discount_holder(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->delete_discount_holder: %s\n" % e)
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

# **get_discount_code**
> GetDiscountCodeResponse get_discount_code(id)

One discount code with its rules and usage.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import discounts_api
from crossly.model.common.error import Error
from crossly.model.discount.get_discount_code_response import GetDiscountCodeResponse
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
    api_instance = discounts_api.DiscountsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # One discount code with its rules and usage.
        api_response = api_instance.get_discount_code(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->get_discount_code: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetDiscountCodeResponse**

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

# **get_discount_code_share**
> GetDiscountCodeShareResponse get_discount_code_share(id)

The share link that pre-applies the code at checkout (the store page with ?code=) and a QR code of it as a PNG data URL.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import discounts_api
from crossly.model.discount.get_discount_code_share_response import GetDiscountCodeShareResponse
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
    api_instance = discounts_api.DiscountsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # The share link that pre-applies the code at checkout (the store page with ?code=) and a QR code of it as a PNG data URL.
        api_response = api_instance.get_discount_code_share(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->get_discount_code_share: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetDiscountCodeShareResponse**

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

# **get_discount_holder**
> GetDiscountHolderResponse get_discount_holder(id)

One Collection holders deal with its usage (uses, cents given).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import discounts_api
from crossly.model.common.error import Error
from crossly.model.discount.get_discount_holder_response import GetDiscountHolderResponse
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
    api_instance = discounts_api.DiscountsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # One Collection holders deal with its usage (uses, cents given).
        api_response = api_instance.get_discount_holder(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->get_discount_holder: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetDiscountHolderResponse**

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

# **list_automatic_discounts**
> ListAutomaticDiscountsResponse list_automatic_discounts()

Your automatic discounts (buy more, save more): quantity and mixed-item tiers, scope, channels and schedule.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import discounts_api
from crossly.model.automatic.list_automatic_discounts_response import ListAutomaticDiscountsResponse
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
    api_instance = discounts_api.DiscountsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your automatic discounts (buy more, save more): quantity and mixed-item tiers, scope, channels and schedule.
        api_response = api_instance.list_automatic_discounts()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->list_automatic_discounts: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListAutomaticDiscountsResponse**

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

# **list_discount_code_redemptions**
> ListDiscountCodeRedemptionsResponse list_discount_code_redemptions(id)

A code’s usage history: orders, masked buyers, region, channel and the amount given, newest first.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import discounts_api
from crossly.model.common.error import Error
from crossly.model.discount.list_discount_code_redemptions_response import ListDiscountCodeRedemptionsResponse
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
    api_instance = discounts_api.DiscountsApi(api_client)
    id = "id_example" # str | 
    limit = 3.14 # float |  (optional)
    offset = 3.14 # float |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # A code’s usage history: orders, masked buyers, region, channel and the amount given, newest first.
        api_response = api_instance.list_discount_code_redemptions(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->list_discount_code_redemptions: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # A code’s usage history: orders, masked buyers, region, channel and the amount given, newest first.
        api_response = api_instance.list_discount_code_redemptions(id, limit=limit, offset=offset)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->list_discount_code_redemptions: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **limit** | **float**|  | [optional]
 **offset** | **float**|  | [optional]

### Return type

**ListDiscountCodeRedemptionsResponse**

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

# **list_discount_codes**
> ListDiscountCodesResponse list_discount_codes()

Your discount codes: kind, status (active, scheduled, paused, expired, exhausted, archived), every rule, and usage.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import discounts_api
from crossly.model.discount.list_discount_codes_response import ListDiscountCodesResponse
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
    api_instance = discounts_api.DiscountsApi(api_client)
    archived = "true" # str |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Your discount codes: kind, status (active, scheduled, paused, expired, exhausted, archived), every rule, and usage.
        api_response = api_instance.list_discount_codes(archived=archived)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->list_discount_codes: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **archived** | **str**|  | [optional]

### Return type

**ListDiscountCodesResponse**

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

# **list_discount_holders**
> ListDiscountHoldersResponse list_discount_holders()

The store’s Collection holders deals: a percent off for buyers holding any token of a collection (by chain + contract), with scope, channels, schedule, stacking and limits.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import discounts_api
from crossly.model.discount.list_discount_holders_response import ListDiscountHoldersResponse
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
    api_instance = discounts_api.DiscountsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # The store’s Collection holders deals: a percent off for buyers holding any token of a collection (by chain + contract), with scope, channels, schedule, stacking and limits.
        api_response = api_instance.list_discount_holders()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->list_discount_holders: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListDiscountHoldersResponse**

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

# **update_automatic_discount**
> CreateAutomaticDiscountResponse update_automatic_discount(id, create_automatic_discount_request)

Replace an automatic discount.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import discounts_api
from crossly.model.automatic.create_automatic_discount_request import CreateAutomaticDiscountRequest
from crossly.model.automatic.create_automatic_discount_response import CreateAutomaticDiscountResponse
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
    api_instance = discounts_api.DiscountsApi(api_client)
    id = "id_example" # str | 
    create_automatic_discount_request = CreateAutomaticDiscountRequest(
        name="name_example",
        kind="quantity",
        tiers=[
            MinQtyPercentBps(
                min_qty=3.14,
                percent_bps=3.14,
            ),
        ],
        applies_to=CreateAutomaticDiscountRequestAppliesTo(
            mode="all",
            listing_ids=[
                "listing_ids_example",
            ],
            categories=[
                "categories_example",
            ],
            tags=[
                "tags_example",
            ],
            brands=[
                "brands_example",
            ],
            conditions=[
                "conditions_example",
            ],
            collection_ids=[
                "collection_ids_example",
            ],
            catalog_ids=[
                "catalog_ids_example",
            ],
            price_min_cents=3.14,
            price_max_cents=3.14,
        ),
        exclusions=CreateAutomaticDiscountRequestExclusions(
            sale_items=True,
            listing_ids=[
                "listing_ids_example",
            ],
            tags=[
                "tags_example",
            ],
        ),
        channels=[
            CreateAutomaticDiscountRequestChannelsItem("storefront"),
        ],
        schedule=CreateAutomaticDiscountRequestSchedule(
            starts_at="starts_at_example",
            ends_at="ends_at_example",
            windows=[
                CreateAutomaticDiscountRequestScheduleWindows(
                    start_minute=3.14,
                    end_minute=3.14,
                    days=[
                        3.14,
                    ],
                ),
            ],
            time_zone="store",
            store_time_zone="store_time_zone_example",
        ),
        stacking=CreateAutomaticDiscountRequestStacking(
            with_automatic=True,
            with_loyalty=True,
            with_other_codes=True,
            priority=3.14,
        ),
        active=True,
    ) # CreateAutomaticDiscountRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Replace an automatic discount.
        api_response = api_instance.update_automatic_discount(id, create_automatic_discount_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->update_automatic_discount: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_automatic_discount_request** | **CreateAutomaticDiscountRequest**|  |

### Return type

**CreateAutomaticDiscountResponse**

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

# **update_discount_code**
> DiscountCodeResponse update_discount_code(id, update_discount_code_request)

Update a discount code. The code itself can be renamed only until it is first used.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import discounts_api
from crossly.model.common.discount_code_response import DiscountCodeResponse
from crossly.model.discount.update_discount_code_request import UpdateDiscountCodeRequest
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
    api_instance = discounts_api.DiscountsApi(api_client)
    id = "id_example" # str | 
    update_discount_code_request = UpdateDiscountCodeRequest(
        code="code_example",
        name="name_example",
        kind="fixed",
        rules=CreateDiscountCodeRequestRules(
            value=CreateDiscountCodeRequestRulesValue(
                percent_bps=3.14,
                amount_cents=3.14,
                max_discount_cents=3.14,
                rounding="none",
            ),
            bxgy=CreateDiscountCodeRequestRulesBxgy(
                buy_qty=3.14,
                get_qty=3.14,
                target="same",
                get_listing_ids=[
                    "get_listing_ids_example",
                ],
                reward="free",
                reward_bps=3.14,
                max_applications=3.14,
            ),
            spend_tiers=[
                CreateDiscountCodeRequestRulesSpendTiers(
                    min_subtotal_cents=3.14,
                    off_cents=3.14,
                ),
            ],
            fixed_price_set=CreateDiscountCodeRequestRulesFixedPriceSet(
                qty=3.14,
                price_cents=3.14,
            ),
            requirements=CreateDiscountCodeRequestRulesRequirements(
                min_subtotal_cents=3.14,
                min_item_count=3.14,
                first_order_only=True,
                returning_only=True,
                must_follow_store=True,
                loyalty_tier_min_id="loyalty_tier_min_id_example",
                verified_trade_buyer=True,
                channel="retail",
            ),
            applies_to=CreateAutomaticDiscountRequestAppliesTo(
                mode="all",
                listing_ids=[
                    "listing_ids_example",
                ],
                categories=[
                    "categories_example",
                ],
                tags=[
                    "tags_example",
                ],
                brands=[
                    "brands_example",
                ],
                conditions=[
                    "conditions_example",
                ],
                collection_ids=[
                    "collection_ids_example",
                ],
                catalog_ids=[
                    "catalog_ids_example",
                ],
                price_min_cents=3.14,
                price_max_cents=3.14,
            ),
            exclusions=CreateAutomaticDiscountRequestExclusions(
                sale_items=True,
                listing_ids=[
                    "listing_ids_example",
                ],
                tags=[
                    "tags_example",
                ],
            ),
            limits=CreateDiscountCodeRequestRulesLimits(
                total_uses=3.14,
                uses_per_buyer=3.14,
                uses_per_day=3.14,
                budget_cents=3.14,
                one_per_order=True,
                regions=CreateDiscountCodeRequestRulesLimitsRegions(
                    allow_countries=[
                        "allow_countries_example",
                    ],
                    block_countries=[
                        "block_countries_example",
                    ],
                    allow_states=[
                        "allow_states_example",
                    ],
                    block_states=[
                        "block_states_example",
                    ],
                    allow_postal_prefixes=[
                        "allow_postal_prefixes_example",
                    ],
                    block_postal_prefixes=[
                        "block_postal_prefixes_example",
                    ],
                    caps=[
                        {
                            "key": None,
                        },
                    ],
                ),
            ),
            schedule=CreateDiscountCodeRequestRulesSchedule(
                starts_at="starts_at_example",
                ends_at="ends_at_example",
                windows=[
                    {
                        "key": None,
                    },
                ],
                time_zone="store",
                store_time_zone="store_time_zone_example",
            ),
            stacking=CreateAutomaticDiscountRequestStacking(
                with_automatic=True,
                with_loyalty=True,
                with_other_codes=True,
                priority=3.14,
            ),
            delivery="code",
            channels=[
                CreateDiscountCodeRequestRulesChannelsItem("storefront"),
            ],
            display=CreateDiscountCodeRequestRulesDisplay(
                badge=True,
                banner=True,
                banner_text="banner_text_example",
                hidden=True,
            ),
        ),
    ) # UpdateDiscountCodeRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Update a discount code. The code itself can be renamed only until it is first used.
        api_response = api_instance.update_discount_code(id, update_discount_code_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->update_discount_code: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_discount_code_request** | **UpdateDiscountCodeRequest**|  |

### Return type

**DiscountCodeResponse**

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

# **update_discount_holder**
> CreateDiscountHolderResponse update_discount_holder(id)

Replace a Collection holders deal.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import discounts_api
from crossly.model.common.error import Error
from crossly.model.discount.create_discount_holder_response import CreateDiscountHolderResponse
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
    api_instance = discounts_api.DiscountsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Replace a Collection holders deal.
        api_response = api_instance.update_discount_holder(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->update_discount_holder: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**CreateDiscountHolderResponse**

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

