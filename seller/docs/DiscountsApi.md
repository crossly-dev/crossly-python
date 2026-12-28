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
[**create_discount_gift_card**](DiscountsApi.md#create_discount_gift_card) | **POST** /v1/discounts/gift-cards | Issue a store gift card (no payment): &#x60;{ amountCents, recipientEmail, recipientName?, message?, deliverAt? }&#x60;. The code is emailed to the recipient and redeems to credit at the store.
[**create_discount_gift_card_resend**](DiscountsApi.md#create_discount_gift_card_resend) | **POST** /v1/discounts/gift-cards/{id}/resend | Re-send a delivered, unredeemed store gift card to its recipient with a NEW code; the old code stops working.
[**create_discount_gift_card_void**](DiscountsApi.md#create_discount_gift_card_void) | **POST** /v1/discounts/gift-cards/{id}/void | Void an unredeemed store gift card: its code stops working. A redeemed card cannot be voided.
[**create_discount_holder**](DiscountsApi.md#create_discount_holder) | **POST** /v1/discounts/holders | Create a Collection holders deal in the store (X-Storefront-Id; default store when omitted).
[**create_discount_offer_rule_send_now**](DiscountsApi.md#create_discount_offer_rule_send_now) | **POST** /v1/discounts/offer-rules/send-now | Crossly shop: send a percent-off offer to the watchers of every watched live listing (or &#x60;listingIds&#x60;).
[**create_discount_sale**](DiscountsApi.md#create_discount_sale) | **POST** /v1/discounts/sales | Start a timed sale: percent off or one sale price, a window, marketplaces, a listing filter and a floor.
[**create_discount_sale_end**](DiscountsApi.md#create_discount_sale_end) | **POST** /v1/discounts/sales/{id}/end | End a sale now: a scheduled one is cancelled, a live one has every price put back on the spot.
[**create_promo_rule**](DiscountsApi.md#create_promo_rule) | **POST** /v1/promo-rules | Create a store promo rule.
[**create_promo_rule_preview**](DiscountsApi.md#create_promo_rule_preview) | **POST** /v1/promo-rules/preview | Preview a hypothetical cart of your listings against your promo rules (or one unsaved draft): what each line gets, free shipping, and why each rule did or did not apply.
[**create_promo_rule_status**](DiscountsApi.md#create_promo_rule_status) | **POST** /v1/promo-rules/{id}/status | Pause, resume or archive a store promo rule.
[**delete_automatic_discount**](DiscountsApi.md#delete_automatic_discount) | **DELETE** /v1/automatic-discounts/{id} | Delete an automatic discount.
[**delete_discount_holder**](DiscountsApi.md#delete_discount_holder) | **DELETE** /v1/discounts/holders/{id} | Delete a Collection holders deal. Returns &#x60;{ ok }&#x60;.
[**delete_promo_rule**](DiscountsApi.md#delete_promo_rule) | **DELETE** /v1/promo-rules/{id} | Delete a store promo rule; carts stop getting it at once.
[**get_discount_code**](DiscountsApi.md#get_discount_code) | **GET** /v1/discount-codes/{id} | One discount code with its rules and usage.
[**get_discount_code_share**](DiscountsApi.md#get_discount_code_share) | **GET** /v1/discount-codes/{id}/share | The share link that pre-applies the code at checkout (the store page with ?code&#x3D;) and a QR code of it as a PNG data URL.
[**get_discount_gift_card_setting**](DiscountsApi.md#get_discount_gift_card_setting) | **GET** /v1/discounts/gift-cards/settings | The store’s gift card settings: whether it sells them, preset amounts, custom min/max and expiry (null &#x3D; never).
[**get_discount_holder**](DiscountsApi.md#get_discount_holder) | **GET** /v1/discounts/holders/{id} | One Collection holders deal with its usage (uses, cents given).
[**get_discount_offer_rule**](DiscountsApi.md#get_discount_offer_rule) | **GET** /v1/discounts/offer-rules | Your \&quot;send offers to interested buyers\&quot; rules: price bands, exclusions, per-marketplace switches and minimums, follow-ups.
[**get_promo_rule**](DiscountsApi.md#get_promo_rule) | **GET** /v1/promo-rules/{id} | One store promo rule.
[**list_automatic_discounts**](DiscountsApi.md#list_automatic_discounts) | **GET** /v1/automatic-discounts | Your automatic discounts (buy more, save more): quantity and mixed-item tiers, scope, channels and schedule.
[**list_discount_code_redemptions**](DiscountsApi.md#list_discount_code_redemptions) | **GET** /v1/discount-codes/{id}/redemptions | A code’s usage history: orders, masked buyers, region, channel and the amount given, newest first.
[**list_discount_codes**](DiscountsApi.md#list_discount_codes) | **GET** /v1/discount-codes | Your discount codes: kind, status (active, scheduled, paused, expired, exhausted, archived), every rule, and usage.
[**list_discount_gift_cards**](DiscountsApi.md#list_discount_gift_cards) | **GET** /v1/discounts/gift-cards | The store’s own gift cards (sold on its site, issued, or live-show prizes), newest first, with &#x60;meta.summary&#x60;: sold, issued, redeemed and the balance outstanding. Codes are never returned.
[**list_discount_holders**](DiscountsApi.md#list_discount_holders) | **GET** /v1/discounts/holders | The store’s Collection holders deals: a percent off for buyers holding any token of a collection (by chain + contract), with scope, channels, schedule, stacking and limits.
[**list_discount_offer_rule_activity**](DiscountsApi.md#list_discount_offer_rule_activity) | **GET** /v1/discounts/offer-rules/activity | Run history of the offer-rule workflows (&#x60;page&#x60;, &#x60;pageSize&#x60;).
[**list_discount_sales**](DiscountsApi.md#list_discount_sales) | **GET** /v1/discounts/sales | Your timed sales, newest first: live, scheduled or ended (&#x60;status&#x60; filters), with the workflow that runs each.
[**list_promo_rules**](DiscountsApi.md#list_promo_rules) | **GET** /v1/promo-rules | Your store promo rules: tiered bundles, buy one get one, free gifts, spend thresholds and free shipping over a threshold, with conditions, reward, schedule, priority and stacking.
[**update_automatic_discount**](DiscountsApi.md#update_automatic_discount) | **PUT** /v1/automatic-discounts/{id} | Replace an automatic discount.
[**update_discount_code**](DiscountsApi.md#update_discount_code) | **PATCH** /v1/discount-codes/{id} | Update a discount code. The code itself can be renamed only until it is first used.
[**update_discount_gift_card_setting**](DiscountsApi.md#update_discount_gift_card_setting) | **PUT** /v1/discounts/gift-cards/settings | Patch the store’s gift card settings: &#x60;{ enabled?, presetsCents?, allowCustom?, minCents?, maxCents?, expiryMonths? (60|84|120|null), headline? }&#x60;.
[**update_discount_holder**](DiscountsApi.md#update_discount_holder) | **PUT** /v1/discounts/holders/{id} | Replace a Collection holders deal.
[**update_discount_offer_rule**](DiscountsApi.md#update_discount_offer_rule) | **PUT** /v1/discounts/offer-rules | Save the offer rules.
[**update_promo_rule**](DiscountsApi.md#update_promo_rule) | **PUT** /v1/promo-rules/{id} | Replace a store promo rule.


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
        applies_to=CreatePromoRuleRequestConditionsEligible(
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
            CreateAutomaticDiscountRequestChannelsItem("marketplace"),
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
            applies_to=CreatePromoRuleRequestConditionsEligible(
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
                CreateAutomaticDiscountPreviewRequestDraftChannelsItem("marketplace"),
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
                segment_id="segment_id_example",
            ),
            applies_to=CreatePromoRuleRequestConditionsEligible(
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
                CreateDiscountCodeRequestRulesChannelsItem("marketplace"),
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
> DiscountCodeResponse create_discount_code_status(id, create_promo_rule_status_request)

Pause, resume (active) or archive a discount code.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import discounts_api
from crossly.model.common.discount_code_response import DiscountCodeResponse
from crossly.model.promo.create_promo_rule_status_request import CreatePromoRuleStatusRequest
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
    create_promo_rule_status_request = CreatePromoRuleStatusRequest(
        status="active",
    ) # CreatePromoRuleStatusRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Pause, resume (active) or archive a discount code.
        api_response = api_instance.create_discount_code_status(id, create_promo_rule_status_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->create_discount_code_status: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_promo_rule_status_request** | **CreatePromoRuleStatusRequest**|  |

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

# **create_discount_gift_card**
> DiscountGiftCardResponse create_discount_gift_card()

Issue a store gift card (no payment): `{ amountCents, recipientEmail, recipientName?, message?, deliverAt? }`. The code is emailed to the recipient and redeems to credit at the store.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import discounts_api
from crossly.model.common.error import Error
from crossly.model.common.discount_gift_card_response import DiscountGiftCardResponse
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
        # Issue a store gift card (no payment): `{ amountCents, recipientEmail, recipientName?, message?, deliverAt? }`. The code is emailed to the recipient and redeems to credit at the store.
        api_response = api_instance.create_discount_gift_card()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->create_discount_gift_card: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**DiscountGiftCardResponse**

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

# **create_discount_gift_card_resend**
> DiscountGiftCardResponse create_discount_gift_card_resend(id)

Re-send a delivered, unredeemed store gift card to its recipient with a NEW code; the old code stops working.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import discounts_api
from crossly.model.common.error import Error
from crossly.model.common.discount_gift_card_response import DiscountGiftCardResponse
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
        # Re-send a delivered, unredeemed store gift card to its recipient with a NEW code; the old code stops working.
        api_response = api_instance.create_discount_gift_card_resend(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->create_discount_gift_card_resend: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**DiscountGiftCardResponse**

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

# **create_discount_gift_card_void**
> DiscountGiftCardResponse create_discount_gift_card_void(id)

Void an unredeemed store gift card: its code stops working. A redeemed card cannot be voided.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import discounts_api
from crossly.model.common.error import Error
from crossly.model.common.discount_gift_card_response import DiscountGiftCardResponse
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
        # Void an unredeemed store gift card: its code stops working. A redeemed card cannot be voided.
        api_response = api_instance.create_discount_gift_card_void(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->create_discount_gift_card_void: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**DiscountGiftCardResponse**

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

# **create_discount_offer_rule_send_now**
> CreateDiscountOfferRuleSendNowResponse create_discount_offer_rule_send_now()

Crossly shop: send a percent-off offer to the watchers of every watched live listing (or `listingIds`).

Body `{ percentOff (1-50), expiresInHours? (1-168, default 48), message?, listingIds? }`. A listing whose offer would be under the seller's offer floor is skipped (`skipped`).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import discounts_api
from crossly.model.common.error import Error
from crossly.model.discount.create_discount_offer_rule_send_now_response import CreateDiscountOfferRuleSendNowResponse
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
        # Crossly shop: send a percent-off offer to the watchers of every watched live listing (or `listingIds`).
        api_response = api_instance.create_discount_offer_rule_send_now()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->create_discount_offer_rule_send_now: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**CreateDiscountOfferRuleSendNowResponse**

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

# **create_discount_sale**
> CreateDiscountSaleResponse create_discount_sale()

Start a timed sale: percent off or one sale price, a window, marketplaces, a listing filter and a floor.

Body `{ name, discountType: \"percent\" | \"fixed_price\", percentOff? (1-75), fixedPriceCents?, startsAt?, endsAt, platforms?, filter?: { tagsAny?, labelsAny?, category?, minAgeDays?, maxAgeDays? }, floorCents? }`. Runs the store's sale workflow once (`runId`); the sale appears in GET /v1/discounts/sales a moment later and its prices go back when it ends. Only marketplaces whose prices can be put back take part.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import discounts_api
from crossly.model.common.error import Error
from crossly.model.discount.create_discount_sale_response import CreateDiscountSaleResponse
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
        # Start a timed sale: percent off or one sale price, a window, marketplaces, a listing filter and a floor.
        api_response = api_instance.create_discount_sale()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->create_discount_sale: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**CreateDiscountSaleResponse**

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

# **create_discount_sale_end**
> CreateDiscountSaleEndResponse create_discount_sale_end(id)

End a sale now: a scheduled one is cancelled, a live one has every price put back on the spot.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import discounts_api
from crossly.model.common.error import Error
from crossly.model.discount.create_discount_sale_end_response import CreateDiscountSaleEndResponse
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
        # End a sale now: a scheduled one is cancelled, a live one has every price put back on the spot.
        api_response = api_instance.create_discount_sale_end(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->create_discount_sale_end: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**CreateDiscountSaleEndResponse**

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

# **create_promo_rule**
> PromoRuleResponse create_promo_rule(create_promo_rule_request)

Create a store promo rule.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import discounts_api
from crossly.model.promo.create_promo_rule_request import CreatePromoRuleRequest
from crossly.model.common.promo_rule_response import PromoRuleResponse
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
    create_promo_rule_request = CreatePromoRuleRequest(
        name="name_example",
        kind="tiered_bundle",
        reward=CreatePromoRuleRequestReward(
            pct_bps=3.14,
            amount_cents=3.14,
            free_listing_id="free_listing_id_example",
            cheapest_free_qty=3.14,
            shipping_free=True,
            tiers=[
                ListPromoRulesItemRewardTiers(
                    min_items=3.14,
                    pct_bps=3.14,
                ),
            ],
        ),
        conditions=CreatePromoRuleRequestConditions(
            min_items=3.14,
            min_subtotal_cents=3.14,
            eligible=CreatePromoRuleRequestConditionsEligible(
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
        ),
        starts_at="starts_at_example",
        ends_at="ends_at_example",
        stackable=True,
        priority=3.14,
        status="active",
    ) # CreatePromoRuleRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Create a store promo rule.
        api_response = api_instance.create_promo_rule(create_promo_rule_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->create_promo_rule: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_promo_rule_request** | **CreatePromoRuleRequest**|  |

### Return type

**PromoRuleResponse**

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

# **create_promo_rule_preview**
> CreatePromoRulePreviewResponse create_promo_rule_preview(create_promo_rule_preview_request)

Preview a hypothetical cart of your listings against your promo rules (or one unsaved draft): what each line gets, free shipping, and why each rule did or did not apply.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import discounts_api
from crossly.model.common.error import Error
from crossly.model.promo.create_promo_rule_preview_response import CreatePromoRulePreviewResponse
from crossly.model.promo.create_promo_rule_preview_request import CreatePromoRulePreviewRequest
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
    create_promo_rule_preview_request = CreatePromoRulePreviewRequest(
        cart=[
            CreateAutomaticDiscountPreviewRequestCart(
                platform_listing_id="platform_listing_id_example",
                quantity=3.14,
                unit_price_cents=3.14,
            ),
        ],
        draft=CreatePromoRulePreviewRequestDraft(
            name="name_example",
            kind="tiered_bundle",
            reward=CreatePromoRulePreviewRequestDraftReward(
                pct_bps=3.14,
                amount_cents=3.14,
                free_listing_id="free_listing_id_example",
                cheapest_free_qty=3.14,
                shipping_free=True,
                tiers=[
                    {
                        "key": None,
                    },
                ],
            ),
            conditions=CreatePromoRuleRequestConditions(
                min_items=3.14,
                min_subtotal_cents=3.14,
                eligible=CreatePromoRuleRequestConditionsEligible(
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
            ),
            starts_at="starts_at_example",
            ends_at="ends_at_example",
            stackable=True,
            priority=3.14,
            status="active",
        ),
    ) # CreatePromoRulePreviewRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Preview a hypothetical cart of your listings against your promo rules (or one unsaved draft): what each line gets, free shipping, and why each rule did or did not apply.
        api_response = api_instance.create_promo_rule_preview(create_promo_rule_preview_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->create_promo_rule_preview: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_promo_rule_preview_request** | **CreatePromoRulePreviewRequest**|  |

### Return type

**CreatePromoRulePreviewResponse**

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

# **create_promo_rule_status**
> PromoRuleResponse create_promo_rule_status(id, create_promo_rule_status_request)

Pause, resume or archive a store promo rule.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import discounts_api
from crossly.model.promo.create_promo_rule_status_request import CreatePromoRuleStatusRequest
from crossly.model.common.promo_rule_response import PromoRuleResponse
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
    create_promo_rule_status_request = CreatePromoRuleStatusRequest(
        status="active",
    ) # CreatePromoRuleStatusRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Pause, resume or archive a store promo rule.
        api_response = api_instance.create_promo_rule_status(id, create_promo_rule_status_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->create_promo_rule_status: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_promo_rule_status_request** | **CreatePromoRuleStatusRequest**|  |

### Return type

**PromoRuleResponse**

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

# **delete_automatic_discount**
> DeleteLiveClipResponse delete_automatic_discount(id)

Delete an automatic discount.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import discounts_api
from crossly.model.common.error import Error
from crossly.model.live.delete_live_clip_response import DeleteLiveClipResponse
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

**DeleteLiveClipResponse**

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

# **delete_promo_rule**
> DeleteLiveClipResponse delete_promo_rule(id)

Delete a store promo rule; carts stop getting it at once.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import discounts_api
from crossly.model.common.error import Error
from crossly.model.live.delete_live_clip_response import DeleteLiveClipResponse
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
        # Delete a store promo rule; carts stop getting it at once.
        api_response = api_instance.delete_promo_rule(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->delete_promo_rule: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**DeleteLiveClipResponse**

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

# **get_discount_gift_card_setting**
> GetDiscountGiftCardSettingResponse get_discount_gift_card_setting()

The store’s gift card settings: whether it sells them, preset amounts, custom min/max and expiry (null = never).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import discounts_api
from crossly.model.discount.get_discount_gift_card_setting_response import GetDiscountGiftCardSettingResponse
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
        # The store’s gift card settings: whether it sells them, preset amounts, custom min/max and expiry (null = never).
        api_response = api_instance.get_discount_gift_card_setting()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->get_discount_gift_card_setting: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetDiscountGiftCardSettingResponse**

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

# **get_discount_offer_rule**
> GetDiscountOfferRuleResponse get_discount_offer_rule()

Your \"send offers to interested buyers\" rules: price bands, exclusions, per-marketplace switches and minimums, follow-ups.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import discounts_api
from crossly.model.discount.get_discount_offer_rule_response import GetDiscountOfferRuleResponse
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
        # Your \"send offers to interested buyers\" rules: price bands, exclusions, per-marketplace switches and minimums, follow-ups.
        api_response = api_instance.get_discount_offer_rule()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->get_discount_offer_rule: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetDiscountOfferRuleResponse**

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

# **get_promo_rule**
> PromoRuleResponse get_promo_rule(id)

One store promo rule.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import discounts_api
from crossly.model.common.promo_rule_response import PromoRuleResponse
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
        # One store promo rule.
        api_response = api_instance.get_promo_rule(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->get_promo_rule: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**PromoRuleResponse**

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
    q = "q_example" # str |  (optional)
    status = "status_example" # str |  (optional)
    page = 3.14 # float |  (optional)
    page_size = 3.14 # float |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Your automatic discounts (buy more, save more): quantity and mixed-item tiers, scope, channels and schedule.
        api_response = api_instance.list_automatic_discounts(q=q, status=status, page=page, page_size=page_size)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->list_automatic_discounts: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **q** | **str**|  | [optional]
 **status** | **str**|  | [optional]
 **page** | **float**|  | [optional]
 **page_size** | **float**|  | [optional]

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
    q = "q_example" # str |  (optional)
    status = "status_example" # str |  (optional)
    page = 3.14 # float |  (optional)
    page_size = 3.14 # float |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Your discount codes: kind, status (active, scheduled, paused, expired, exhausted, archived), every rule, and usage.
        api_response = api_instance.list_discount_codes(q=q, status=status, page=page, page_size=page_size)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->list_discount_codes: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **q** | **str**|  | [optional]
 **status** | **str**|  | [optional]
 **page** | **float**|  | [optional]
 **page_size** | **float**|  | [optional]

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

# **list_discount_gift_cards**
> ListDiscountGiftCardsResponse list_discount_gift_cards()

The store’s own gift cards (sold on its site, issued, or live-show prizes), newest first, with `meta.summary`: sold, issued, redeemed and the balance outstanding. Codes are never returned.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import discounts_api
from crossly.model.discount.list_discount_gift_cards_response import ListDiscountGiftCardsResponse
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
        # The store’s own gift cards (sold on its site, issued, or live-show prizes), newest first, with `meta.summary`: sold, issued, redeemed and the balance outstanding. Codes are never returned.
        api_response = api_instance.list_discount_gift_cards()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->list_discount_gift_cards: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListDiscountGiftCardsResponse**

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
    q = "q_example" # str |  (optional)
    status = "status_example" # str |  (optional)
    page = 3.14 # float |  (optional)
    page_size = 3.14 # float |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # The store’s Collection holders deals: a percent off for buyers holding any token of a collection (by chain + contract), with scope, channels, schedule, stacking and limits.
        api_response = api_instance.list_discount_holders(q=q, status=status, page=page, page_size=page_size)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->list_discount_holders: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **q** | **str**|  | [optional]
 **status** | **str**|  | [optional]
 **page** | **float**|  | [optional]
 **page_size** | **float**|  | [optional]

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

# **list_discount_offer_rule_activity**
> ListWorkflowRunsResponse list_discount_offer_rule_activity()

Run history of the offer-rule workflows (`page`, `pageSize`).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import discounts_api
from crossly.model.common.error import Error
from crossly.model.workflow.list_workflow_runs_response import ListWorkflowRunsResponse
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
        # Run history of the offer-rule workflows (`page`, `pageSize`).
        api_response = api_instance.list_discount_offer_rule_activity()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->list_discount_offer_rule_activity: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListWorkflowRunsResponse**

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

# **list_discount_sales**
> ListDiscountSalesResponse list_discount_sales()

Your timed sales, newest first: live, scheduled or ended (`status` filters), with the workflow that runs each.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import discounts_api
from crossly.model.common.error import Error
from crossly.model.discount.list_discount_sales_response import ListDiscountSalesResponse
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
    status = "live" # str |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Your timed sales, newest first: live, scheduled or ended (`status` filters), with the workflow that runs each.
        api_response = api_instance.list_discount_sales(status=status)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->list_discount_sales: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **status** | **str**|  | [optional]

### Return type

**ListDiscountSalesResponse**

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

# **list_promo_rules**
> ListPromoRulesResponse list_promo_rules()

Your store promo rules: tiered bundles, buy one get one, free gifts, spend thresholds and free shipping over a threshold, with conditions, reward, schedule, priority and stacking.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import discounts_api
from crossly.model.common.error import Error
from crossly.model.promo.list_promo_rules_response import ListPromoRulesResponse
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
    archived = True # bool |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Your store promo rules: tiered bundles, buy one get one, free gifts, spend thresholds and free shipping over a threshold, with conditions, reward, schedule, priority and stacking.
        api_response = api_instance.list_promo_rules(archived=archived)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->list_promo_rules: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **archived** | **bool**|  | [optional]

### Return type

**ListPromoRulesResponse**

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
        applies_to=CreatePromoRuleRequestConditionsEligible(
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
            CreateAutomaticDiscountRequestChannelsItem("marketplace"),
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
                segment_id="segment_id_example",
            ),
            applies_to=CreatePromoRuleRequestConditionsEligible(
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
                CreateDiscountCodeRequestRulesChannelsItem("marketplace"),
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

# **update_discount_gift_card_setting**
> GetDiscountGiftCardSettingResponse update_discount_gift_card_setting()

Patch the store’s gift card settings: `{ enabled?, presetsCents?, allowCustom?, minCents?, maxCents?, expiryMonths? (60|84|120|null), headline? }`.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import discounts_api
from crossly.model.discount.get_discount_gift_card_setting_response import GetDiscountGiftCardSettingResponse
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
        # Patch the store’s gift card settings: `{ enabled?, presetsCents?, allowCustom?, minCents?, maxCents?, expiryMonths? (60|84|120|null), headline? }`.
        api_response = api_instance.update_discount_gift_card_setting()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->update_discount_gift_card_setting: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetDiscountGiftCardSettingResponse**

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

# **update_discount_offer_rule**
> GetDiscountOfferRuleResponse update_discount_offer_rule()

Save the offer rules.

Body `{ bands: [{ minCents, maxCents|null, percentOff }], exclusions?: { nwt?, categories?, listedUnderHours?, labels?, skus? }, platforms: [{ platform, enabled, minPercent? }], followUps?: [{ afterDays, extraPercent }] (up to 2, within 7 days), minInterested? }`. Each marketplace's own minimum applies (Poshmark and Mercari 10%, eBay 5% to 50%, Crossly 1% to 50%); no offer goes under the seller's offer floor (net payout floor and break-even). Saved as one workflow per marketplace, active when enabled; their runs are in Automation run history.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import discounts_api
from crossly.model.discount.get_discount_offer_rule_response import GetDiscountOfferRuleResponse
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
        # Save the offer rules.
        api_response = api_instance.update_discount_offer_rule()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->update_discount_offer_rule: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetDiscountOfferRuleResponse**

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

# **update_promo_rule**
> PromoRuleResponse update_promo_rule(id, create_promo_rule_request)

Replace a store promo rule.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import discounts_api
from crossly.model.promo.create_promo_rule_request import CreatePromoRuleRequest
from crossly.model.common.promo_rule_response import PromoRuleResponse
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
    create_promo_rule_request = CreatePromoRuleRequest(
        name="name_example",
        kind="tiered_bundle",
        reward=CreatePromoRuleRequestReward(
            pct_bps=3.14,
            amount_cents=3.14,
            free_listing_id="free_listing_id_example",
            cheapest_free_qty=3.14,
            shipping_free=True,
            tiers=[
                ListPromoRulesItemRewardTiers(
                    min_items=3.14,
                    pct_bps=3.14,
                ),
            ],
        ),
        conditions=CreatePromoRuleRequestConditions(
            min_items=3.14,
            min_subtotal_cents=3.14,
            eligible=CreatePromoRuleRequestConditionsEligible(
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
        ),
        starts_at="starts_at_example",
        ends_at="ends_at_example",
        stackable=True,
        priority=3.14,
        status="active",
    ) # CreatePromoRuleRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Replace a store promo rule.
        api_response = api_instance.update_promo_rule(id, create_promo_rule_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DiscountsApi->update_promo_rule: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_promo_rule_request** | **CreatePromoRuleRequest**|  |

### Return type

**PromoRuleResponse**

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

