# crossly.AdsApi

All URIs are relative to *https://crossly.net/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_ad_offsite_campaign**](AdsApi.md#create_ad_offsite_campaign) | **POST** /v1/ads/offsite/campaigns | Launch an offsite campaign for an item.
[**create_ad_offsite_resume**](AdsApi.md#create_ad_offsite_resume) | **POST** /v1/ads/offsite/resume | Clear an auto-pause and resume offsite spend.
[**create_listing_ad_bulk_add**](AdsApi.md#create_listing_ad_bulk_add) | **POST** /v1/listing-ads/bulk-add | Add listings to a campaign by master listing id: each listing&#39;s live row on &#x60;platform&#x60; joins campaignId (a Crossly campaign uuid, or the marketplace&#39;s campaign id). A listing not live there is its own failed result.
[**create_listing_ad_campaign**](AdsApi.md#create_listing_ad_campaign) | **POST** /v1/listing-ads/{platform}/campaigns | Create a campaign on the marketplace: program (promoted_listing_rate &#x3D; eBay General, a % of the sale; cpc_campaign &#x3D; eBay Priority, a daily budget), name, ratePct or dailyBudgetCents, startsAt/endsAt, and the program fields. Idempotency-Key supported.
[**create_listing_ad_campaign_listing**](AdsApi.md#create_listing_ad_campaign_listing) | **POST** /v1/listing-ads/{platform}/campaigns/{campaignId}/listings | Promote listings in a marketplace campaign. platformListingIds are Crossly platform-listing ids on that marketplace; ratePct sets the ad rate (eBay General). One result per listing.
[**create_listing_ad_campaign_listing_remove**](AdsApi.md#create_listing_ad_campaign_listing_remove) | **POST** /v1/listing-ads/{platform}/campaigns/{campaignId}/listings/remove | Stop promoting listings in a marketplace campaign. One result per listing.
[**create_marketplace_ad_campaign_enrol**](AdsApi.md#create_marketplace_ad_campaign_enrol) | **POST** /v1/marketplace-ads/{platform}/campaigns/{campaignId}/enrol | Add and remove listings in a marketplace campaign as one reviewed change: add / remove (Crossly platform-listing ids), ratePct, marginGuard (default on: skip a listing whose price minus the ad fee falls below its break-even floor), lowerRateToMargin, dryRun. Returns the plan (create / edit / remove / unchanged / skip) and, unless dryRun, one outcome per change.
[**create_marketplace_ad_rule**](AdsApi.md#create_marketplace_ad_rule) | **POST** /v1/marketplace-ads/rules | Create an auto-enrol rule: platform, campaignId, filters (minDaysListed, category, priceMinCents, priceMaxCents, labels), ratePct, maxRateByMargin. It runs daily: matching live listings join the campaign behind the margin guard, and ones it enrolled that stop matching leave. Idempotency-Key supported.
[**create_marketplace_ad_rule_run**](AdsApi.md#create_marketplace_ad_rule_run) | **POST** /v1/marketplace-ads/rules/{id}/run | Run an auto-enrol rule now. dryRun&#x3D;true returns the plan (create / remove / skip with the reason) and changes nothing.
[**create_sponsored_ad_billing_topup_link**](AdsApi.md#create_sponsored_ad_billing_topup_link) | **POST** /v1/sponsored-ads/billing/topup-link | A Stripe Checkout link that adds amountCents ($5–$10,000) to the ad balance when the seller pays it. Nothing is charged until they do. Use an Idempotency-Key to get the same link back on a retry.
[**create_sponsored_ad_boost_remove**](AdsApi.md#create_sponsored_ad_boost_remove) | **POST** /v1/sponsored-ads/boosts/remove | Stop boosting listings in bulk.
[**create_sponsored_ad_campaign**](AdsApi.md#create_sponsored_ad_campaign) | **POST** /v1/sponsored-ads/campaigns | Create a Sponsored Listings campaign: name, dailyBudgetCents (≥100), optional totalBudgetCents, defaultBidCents (5–10000; the max bid under bidStrategy \&quot;auto\&quot;), placements (search, browse, product_page, home_rail, storefront, worlds_surface), goal (sales | visits), optional targetCategories / targetRegions (ISO countries) / targetDevices (mobile, desktop, app), optional startsAt/endsAt, listings [{platformListingId, bidCents?, boostBps? (100–2000, pay-on-sale Boost; null clears)}], keywords [{keyword, matchType broad|phrase|exact, negative?, bidCents?}], worldTargets [{kind showroom|convention, id, bidCents?, status?}] (your showroom or a convention you host, promoted in the Crossly World directory; at least one listing or world target), status active|draft. A catalog boost: targetType \&quot;wholesale_catalog\&quot; + targetCatalogId (your catalog), no listings, keywords or world targets; it ranks Sponsored in the wholesale directory. bidStrategy defaults to your account default. Clicks are charged from your ad funds (ad balance and/or CBX, ad credit first); with none it waits as out_of_budget.
[**create_sponsored_ad_campaign_duplicate**](AdsApi.md#create_sponsored_ad_campaign_duplicate) | **POST** /v1/sponsored-ads/campaigns/{id}/duplicate | Copy a campaign (settings, listings, keywords) as a new draft.
[**create_sponsored_ad_campaign_status**](AdsApi.md#create_sponsored_ad_campaign_status) | **POST** /v1/sponsored-ads/campaigns/{id}/status | Set a campaign active (launch/resume), paused, or ended (final). Resuming with no ad funds to pay for clicks leaves it out_of_budget until you top up.
[**delete_marketplace_ad_rule**](AdsApi.md#delete_marketplace_ad_rule) | **DELETE** /v1/marketplace-ads/rules/{id} | Delete an auto-enrol rule. Listings it enrolled stay in the campaign.
[**get_ad_offsite**](AdsApi.md#get_ad_offsite) | **GET** /v1/ads/offsite | Your offsite-ads opt-in and its terms.
[**get_ad_offsite_eligibility**](AdsApi.md#get_ad_offsite_eligibility) | **GET** /v1/ads/offsite/eligibility | Whether an item can run offsite, and why not.
[**get_ad_offsite_report**](AdsApi.md#get_ad_offsite_report) | **GET** /v1/ads/offsite/report | What your offsite budget bought — including the misses.
[**get_listing_ad_listing**](AdsApi.md#get_listing_ad_listing) | **GET** /v1/listing-ads/listings/{listingId} | Every promotion of one listing: its Crossly campaigns and Boost, and each marketplace ad with status, campaign, rate and last sync.
[**get_marketplace_ad_campaign**](AdsApi.md#get_marketplace_ad_campaign) | **GET** /v1/marketplace-ads/{platform}/campaigns/{campaignId} | One marketplace campaign with its listings enrolled, sales while promoted and estimated ad fees (30 days).
[**get_marketplace_ad_rule**](AdsApi.md#get_marketplace_ad_rule) | **GET** /v1/marketplace-ads/rules/{id} | One auto-enrol rule.
[**get_sponsored_ad_billing**](AdsApi.md#get_sponsored_ad_billing) | **GET** /v1/sponsored-ads/billing | What pays for your ads: headroom across the billing rails (ad balance and/or CBX), unbilled click spend, settlement charges, daily spend, Boost fees and CBX ad-credit grants; funds is the full funds summary (same as /v1/sponsored-ads/funds). refresh&#x3D;true re-reads the balance.
[**get_sponsored_ad_billing_statement**](AdsApi.md#get_sponsored_ad_billing_statement) | **GET** /v1/sponsored-ads/billing/statements/{month} | One month&#39;s ads statement: opening and closing ad balance, top-ups, click spend by campaign, how clicks were paid, credits, refunds and Boost fees.
[**get_sponsored_ad_billing_statement_pdf**](AdsApi.md#get_sponsored_ad_billing_statement_pdf) | **GET** /v1/sponsored-ads/billing/statements/{month}/pdf | One month&#39;s ads statement as a PDF.
[**get_sponsored_ad_billing_topup_receipt**](AdsApi.md#get_sponsored_ad_billing_topup_receipt) | **GET** /v1/sponsored-ads/billing/topups/{id}/receipt | One ad balance top-up&#39;s receipt as a PDF (each top-up in the billing history carries its id and receipt number).
[**get_sponsored_ad_campaign**](AdsApi.md#get_sponsored_ad_campaign) | **GET** /v1/sponsored-ads/campaigns/{id} | One campaign: settings, its listings (bid, suggested bid, live, per-listing stats) and keywords. A catalog boost (targetType wholesale_catalog) has &#x60;catalogs&#x60;: per boosted catalog impressions, clicks, spend, attributed trade orders and revenue, CTR and ROAS.
[**get_sponsored_ad_fund**](AdsApi.md#get_sponsored_ad_fund) | **GET** /v1/sponsored-ads/funds | What can pay for clicks now: the billing rails in effect (ad balance and/or CBX), the ad balance and ad credit, CBX headroom, unbilled clicks, available cents, auto top-up, the saved payment method and the refundable balance. refresh&#x3D;true re-reads CBX.
[**get_sponsored_ad_report**](AdsApi.md#get_sponsored_ad_report) | **GET** /v1/sponsored-ads/report | Sponsored report for a range: totals (spend, impressions, clicks, CTR, average CPC, attributed orders and revenue, ROAS), a zero-filled daily series, per-campaign rows (targetType listings | wholesale_catalog) and &#x60;catalogs&#x60;, one row per boosted catalog. Listing orders are Crossly purchases of the advertised listing within 7 days of a click by the same buyer; catalog orders are trade orders with that seller within 7 days of a catalog click by the same buyer. Catalog impressions count once per viewer per day.
[**get_sponsored_ad_setting**](AdsApi.md#get_sponsored_ad_setting) | **GET** /v1/sponsored-ads/settings | Ads quick settings: adsPaused, accountDailyCapCents and spentTodayCents, defaultBidStrategy, autoTopup.
[**list_listing_ad_campaigns**](AdsApi.md#list_listing_ad_campaigns) | **GET** /v1/listing-ads/{platform}/campaigns | Your ad campaigns on one marketplace (cached up to 15 minutes; refresh&#x3D;true asks the marketplace now).
[**list_listing_ad_platforms**](AdsApi.md#list_listing_ad_platforms) | **GET** /v1/listing-ads/platforms | The ads registry: each marketplace that sells promotion, its programs (kind, scope, campaign and listing fields), which verbs are wired / need a capture / are unsupported, and whether you are connected there.
[**list_marketplace_ad_campaign_candidates**](AdsApi.md#list_marketplace_ad_campaign_candidates) | **GET** /v1/marketplace-ads/{platform}/campaigns/{campaignId}/candidates | Your live listings on that marketplace that are not in this campaign (otherCampaignId when they sit in another).
[**list_marketplace_ad_campaign_listings**](AdsApi.md#list_marketplace_ad_campaign_listings) | **GET** /v1/marketplace-ads/{platform}/campaigns/{campaignId}/listings | A marketplace campaign&#39;s enrolled listings: price, ad status, rate, the rule that enrolled it. Filters q, status; paged.
[**list_marketplace_ad_rules**](AdsApi.md#list_marketplace_ad_rules) | **GET** /v1/marketplace-ads/rules | The store&#39;s auto-enrol rules for marketplace campaigns, with each one&#39;s last run.
[**list_marketplace_ads**](AdsApi.md#list_marketplace_ads) | **GET** /v1/marketplace-ads | Every marketplace ad campaign in one list: platform, name, program, status, ad rate or budget, listings enrolled, sales while promoted and estimated ad fees over &#x60;days&#x60;. A marketplace Crossly cannot manage yet is one row with its state (not_connected, needs_capture, not_supported, error). Filters q, platform, status; sort platform | name | sales | listings; paged.
[**list_sponsored_ad_billing_history**](AdsApi.md#list_sponsored_ad_billing_history) | **GET** /v1/sponsored-ads/billing/history | Billing history newest first: top-ups (status, receipt number), click charges (how each was paid: ad balance, credit, CBX, written off), credits, refunds and Boost fees. kind filters; before (ISO time) pages; limit ≤ 100.
[**list_sponsored_ad_billing_statements**](AdsApi.md#list_sponsored_ad_billing_statements) | **GET** /v1/sponsored-ads/billing/statements | Months (YYYY-MM) with any ad billing activity, newest first.
[**list_sponsored_ad_boosts**](AdsApi.md#list_sponsored_ad_boosts) | **GET** /v1/sponsored-ads/boosts | Boosted (pay-on-sale) listings: the rate, sales and fees taken so far. A boost lifts organic ranking by up to 10% and costs its rate only when the listing sells on Crossly.
[**list_sponsored_ad_campaigns**](AdsApi.md#list_sponsored_ad_campaigns) | **GET** /v1/sponsored-ads/campaigns | Your Sponsored Listings campaigns with status, pacing (spent today, daily cap reached), budgets, bids, placements and stats for the range (from/to, YYYY-MM-DD; default last 30 days).
[**list_sponsored_ad_listings**](AdsApi.md#list_sponsored_ad_listings) | **GET** /v1/sponsored-ads/listings | Per-listing ad performance across campaigns for a range, plus suggestions: live listings with views but few sales that are not sponsored yet, with a suggested bid.
[**update_ad_offsite**](AdsApi.md#update_ad_offsite) | **PUT** /v1/ads/offsite | Turn offsite ads on or off. Yours alone to set.
[**update_listing_ad_campaign**](AdsApi.md#update_listing_ad_campaign) | **PATCH** /v1/listing-ads/{platform}/campaigns/{campaignId} | Change a marketplace campaign: name, dailyBudgetCents, endsAt (null clears), status paused | running | ended.
[**update_listing_ad_listing_rate**](AdsApi.md#update_listing_ad_listing_rate) | **PUT** /v1/listing-ads/{platform}/listings/{platformListingId}/rate | Change one promoted listing&#39;s ad rate (percent of the sale) in the campaign it is in.
[**update_marketplace_ad_rule**](AdsApi.md#update_marketplace_ad_rule) | **PATCH** /v1/marketplace-ads/rules/{id} | Change an auto-enrol rule: name, campaignId, filters, ratePct, maxRateByMargin, enabled.
[**update_sponsored_ad_billing_auto_topup**](AdsApi.md#update_sponsored_ad_billing_auto_topup) | **PUT** /v1/sponsored-ads/billing/auto-topup | Auto top-up: enabled, thresholdCents (top up when the ad balance drops below it), amountCents (how much). Needs a saved payment method (the first top-up saves it).
[**update_sponsored_ad_boost**](AdsApi.md#update_sponsored_ad_boost) | **PUT** /v1/sponsored-ads/boosts | Boost listings in bulk (platformListingIds, upliftBps 100–2000 &#x3D; 1–20%), or change their rate. Your own live Crossly listings only.
[**update_sponsored_ad_campaign**](AdsApi.md#update_sponsored_ad_campaign) | **PATCH** /v1/sponsored-ads/campaigns/{id} | Edit a campaign. Any of the create fields; listings and keywords, when given, replace the current set. Raising the total budget resumes a campaign stopped by it.
[**update_sponsored_ad_setting**](AdsApi.md#update_sponsored_ad_setting) | **PATCH** /v1/sponsored-ads/settings | Change ads quick settings: adsPaused (pause / resume every ad), accountDailyCapCents (null &#x3D; no cap), defaultBidStrategy (auto | manual) for new campaigns, autoTopup {enabled, thresholdCents?, amountCents?}, railPreference (cash_first | cbx_first, both rails live only).


# **create_ad_offsite_campaign**
> CreateAdOffsiteCampaignResponse create_ad_offsite_campaign(create_ad_offsite_campaign_request)

Launch an offsite campaign for an item.

Creative is built from the structured fields you pass — title, condition as you recorded it, price, image. We generate no prose and invent no claims about condition or authenticity: an ad saying \"mint\" or \"authenticated\" when your listing says neither is a misrepresentation we authored and YOU would take the dispute for. Refuses with 403 when no ad network is wired, rather than returning a campaign that does not exist — a campaign row marked live with nothing behind it would read as spending your money when it is not.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.ad.create_ad_offsite_campaign_request import CreateAdOffsiteCampaignRequest
from crossly.model.common.error import Error
from crossly.model.ad.create_ad_offsite_campaign_response import CreateAdOffsiteCampaignResponse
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
    api_instance = ads_api.AdsApi(api_client)
    create_ad_offsite_campaign_request = CreateAdOffsiteCampaignRequest(
        network="google",
        category="category_example",
        title="title_example",
        price_cents=3.14,
        landing_url="landing_url_example",
        daily_budget_cents=3.14,
        listing_id="listing_id_example",
        condition="condition_example",
        image_url="image_url_example",
    ) # CreateAdOffsiteCampaignRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Launch an offsite campaign for an item.
        api_response = api_instance.create_ad_offsite_campaign(create_ad_offsite_campaign_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->create_ad_offsite_campaign: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_ad_offsite_campaign_request** | **CreateAdOffsiteCampaignRequest**|  |

### Return type

**CreateAdOffsiteCampaignResponse**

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

# **create_ad_offsite_resume**
> CreateAdOffsiteResumeResponse create_ad_offsite_resume()

Clear an auto-pause and resume offsite spend.

Returns 409 when you are not actually paused. The pause reason is worth reading first — resuming without changing anything will usually just trip the floor again over the next window.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.ad.create_ad_offsite_resume_response import CreateAdOffsiteResumeResponse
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
    api_instance = ads_api.AdsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Clear an auto-pause and resume offsite spend.
        api_response = api_instance.create_ad_offsite_resume()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->create_ad_offsite_resume: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**CreateAdOffsiteResumeResponse**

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

# **create_listing_ad_bulk_add**
> CreateListingAdBulkAddResponse create_listing_ad_bulk_add(create_listing_ad_bulk_add_request)

Add listings to a campaign by master listing id: each listing's live row on `platform` joins campaignId (a Crossly campaign uuid, or the marketplace's campaign id). A listing not live there is its own failed result.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.listing.create_listing_ad_bulk_add_response import CreateListingAdBulkAddResponse
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_ad_bulk_add_request import CreateListingAdBulkAddRequest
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
    api_instance = ads_api.AdsApi(api_client)
    create_listing_ad_bulk_add_request = CreateListingAdBulkAddRequest(
        platform="platform_example",
        campaign_id="campaign_id_example",
        listing_ids=[
            "listing_ids_example",
        ],
        rate_pct=3.14,
        bid_cents=3.14,
    ) # CreateListingAdBulkAddRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Add listings to a campaign by master listing id: each listing's live row on `platform` joins campaignId (a Crossly campaign uuid, or the marketplace's campaign id). A listing not live there is its own failed result.
        api_response = api_instance.create_listing_ad_bulk_add(create_listing_ad_bulk_add_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->create_listing_ad_bulk_add: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_listing_ad_bulk_add_request** | **CreateListingAdBulkAddRequest**|  |

### Return type

**CreateListingAdBulkAddResponse**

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

# **create_listing_ad_campaign**
> CreateListingAdCampaignResponse create_listing_ad_campaign(platform, create_listing_ad_campaign_request)

Create a campaign on the marketplace: program (promoted_listing_rate = eBay General, a % of the sale; cpc_campaign = eBay Priority, a daily budget), name, ratePct or dailyBudgetCents, startsAt/endsAt, and the program fields. Idempotency-Key supported.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_ad_campaign_request import CreateListingAdCampaignRequest
from crossly.model.listing.create_listing_ad_campaign_response import CreateListingAdCampaignResponse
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
    api_instance = ads_api.AdsApi(api_client)
    platform = "platform_example" # str | 
    create_listing_ad_campaign_request = CreateListingAdCampaignRequest(
        program="bump",
        name="name_example",
        rate_pct=3.14,
        daily_budget_cents=3.14,
        starts_at="starts_at_example",
        ends_at="ends_at_example",
        fields={
            "key": None,
        },
    ) # CreateListingAdCampaignRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Create a campaign on the marketplace: program (promoted_listing_rate = eBay General, a % of the sale; cpc_campaign = eBay Priority, a daily budget), name, ratePct or dailyBudgetCents, startsAt/endsAt, and the program fields. Idempotency-Key supported.
        api_response = api_instance.create_listing_ad_campaign(platform, create_listing_ad_campaign_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->create_listing_ad_campaign: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **platform** | **str**|  |
 **create_listing_ad_campaign_request** | **CreateListingAdCampaignRequest**|  |

### Return type

**CreateListingAdCampaignResponse**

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

# **create_listing_ad_campaign_listing**
> CreateListingAdCampaignListingResponse create_listing_ad_campaign_listing(platform, campaign_id, create_listing_ad_campaign_listing_request)

Promote listings in a marketplace campaign. platformListingIds are Crossly platform-listing ids on that marketplace; ratePct sets the ad rate (eBay General). One result per listing.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.listing.create_listing_ad_campaign_listing_response import CreateListingAdCampaignListingResponse
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_ad_campaign_listing_request import CreateListingAdCampaignListingRequest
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
    api_instance = ads_api.AdsApi(api_client)
    platform = "platform_example" # str | 
    campaign_id = "campaignId_example" # str | 
    create_listing_ad_campaign_listing_request = CreateListingAdCampaignListingRequest(
        platform_listing_ids=[
            "platform_listing_ids_example",
        ],
        rate_pct=3.14,
    ) # CreateListingAdCampaignListingRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Promote listings in a marketplace campaign. platformListingIds are Crossly platform-listing ids on that marketplace; ratePct sets the ad rate (eBay General). One result per listing.
        api_response = api_instance.create_listing_ad_campaign_listing(platform, campaign_id, create_listing_ad_campaign_listing_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->create_listing_ad_campaign_listing: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **platform** | **str**|  |
 **campaign_id** | **str**|  |
 **create_listing_ad_campaign_listing_request** | **CreateListingAdCampaignListingRequest**|  |

### Return type

**CreateListingAdCampaignListingResponse**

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

# **create_listing_ad_campaign_listing_remove**
> CreateListingAdCampaignListingResponse create_listing_ad_campaign_listing_remove(platform, campaign_id, create_sponsored_ad_boost_remove_request)

Stop promoting listings in a marketplace campaign. One result per listing.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.sponsored.create_sponsored_ad_boost_remove_request import CreateSponsoredAdBoostRemoveRequest
from crossly.model.listing.create_listing_ad_campaign_listing_response import CreateListingAdCampaignListingResponse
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
    api_instance = ads_api.AdsApi(api_client)
    platform = "platform_example" # str | 
    campaign_id = "campaignId_example" # str | 
    create_sponsored_ad_boost_remove_request = CreateSponsoredAdBoostRemoveRequest(
        platform_listing_ids=[
            "platform_listing_ids_example",
        ],
    ) # CreateSponsoredAdBoostRemoveRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Stop promoting listings in a marketplace campaign. One result per listing.
        api_response = api_instance.create_listing_ad_campaign_listing_remove(platform, campaign_id, create_sponsored_ad_boost_remove_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->create_listing_ad_campaign_listing_remove: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **platform** | **str**|  |
 **campaign_id** | **str**|  |
 **create_sponsored_ad_boost_remove_request** | **CreateSponsoredAdBoostRemoveRequest**|  |

### Return type

**CreateListingAdCampaignListingResponse**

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

# **create_marketplace_ad_campaign_enrol**
> CreateMarketplaceAdCampaignEnrolResponse create_marketplace_ad_campaign_enrol(platform, campaign_id, create_marketplace_ad_campaign_enrol_request)

Add and remove listings in a marketplace campaign as one reviewed change: add / remove (Crossly platform-listing ids), ratePct, marginGuard (default on: skip a listing whose price minus the ad fee falls below its break-even floor), lowerRateToMargin, dryRun. Returns the plan (create / edit / remove / unchanged / skip) and, unless dryRun, one outcome per change.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.common.error import Error
from crossly.model.marketplace.create_marketplace_ad_campaign_enrol_response import CreateMarketplaceAdCampaignEnrolResponse
from crossly.model.marketplace.create_marketplace_ad_campaign_enrol_request import CreateMarketplaceAdCampaignEnrolRequest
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
    api_instance = ads_api.AdsApi(api_client)
    platform = "platform_example" # str | 
    campaign_id = "campaignId_example" # str | 
    create_marketplace_ad_campaign_enrol_request = CreateMarketplaceAdCampaignEnrolRequest(
        add=[
            "add_example",
        ],
        remove=[
            "remove_example",
        ],
        rate_pct=3.14,
        margin_guard=True,
        lower_rate_to_margin=True,
        dry_run=True,
    ) # CreateMarketplaceAdCampaignEnrolRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Add and remove listings in a marketplace campaign as one reviewed change: add / remove (Crossly platform-listing ids), ratePct, marginGuard (default on: skip a listing whose price minus the ad fee falls below its break-even floor), lowerRateToMargin, dryRun. Returns the plan (create / edit / remove / unchanged / skip) and, unless dryRun, one outcome per change.
        api_response = api_instance.create_marketplace_ad_campaign_enrol(platform, campaign_id, create_marketplace_ad_campaign_enrol_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->create_marketplace_ad_campaign_enrol: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **platform** | **str**|  |
 **campaign_id** | **str**|  |
 **create_marketplace_ad_campaign_enrol_request** | **CreateMarketplaceAdCampaignEnrolRequest**|  |

### Return type

**CreateMarketplaceAdCampaignEnrolResponse**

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

# **create_marketplace_ad_rule**
> MarketplaceAdRuleResponse create_marketplace_ad_rule(create_marketplace_ad_rule_request)

Create an auto-enrol rule: platform, campaignId, filters (minDaysListed, category, priceMinCents, priceMaxCents, labels), ratePct, maxRateByMargin. It runs daily: matching live listings join the campaign behind the margin guard, and ones it enrolled that stop matching leave. Idempotency-Key supported.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.common.error import Error
from crossly.model.marketplace.create_marketplace_ad_rule_request import CreateMarketplaceAdRuleRequest
from crossly.model.common.marketplace_ad_rule_response import MarketplaceAdRuleResponse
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
    api_instance = ads_api.AdsApi(api_client)
    create_marketplace_ad_rule_request = CreateMarketplaceAdRuleRequest(
        name="name_example",
        platform="platform_example",
        campaign_id="campaign_id_example",
        filters=CreateMarketplaceAdRuleRequestFilters(
            min_days_listed=3.14,
            category="category_example",
            price_min_cents=3.14,
            price_max_cents=3.14,
            labels=[
                "labels_example",
            ],
        ),
        rate_pct=3.14,
        max_rate_by_margin=True,
        enabled=True,
    ) # CreateMarketplaceAdRuleRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Create an auto-enrol rule: platform, campaignId, filters (minDaysListed, category, priceMinCents, priceMaxCents, labels), ratePct, maxRateByMargin. It runs daily: matching live listings join the campaign behind the margin guard, and ones it enrolled that stop matching leave. Idempotency-Key supported.
        api_response = api_instance.create_marketplace_ad_rule(create_marketplace_ad_rule_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->create_marketplace_ad_rule: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_marketplace_ad_rule_request** | **CreateMarketplaceAdRuleRequest**|  |

### Return type

**MarketplaceAdRuleResponse**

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

# **create_marketplace_ad_rule_run**
> CreateMarketplaceAdRuleRunResponse create_marketplace_ad_rule_run(id)

Run an auto-enrol rule now. dryRun=true returns the plan (create / remove / skip with the reason) and changes nothing.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.common.error import Error
from crossly.model.marketplace.create_marketplace_ad_rule_run_request import CreateMarketplaceAdRuleRunRequest
from crossly.model.marketplace.create_marketplace_ad_rule_run_response import CreateMarketplaceAdRuleRunResponse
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
    api_instance = ads_api.AdsApi(api_client)
    id = "id_example" # str | 
    create_marketplace_ad_rule_run_request = CreateMarketplaceAdRuleRunRequest(
        dry_run=True,
    ) # CreateMarketplaceAdRuleRunRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Run an auto-enrol rule now. dryRun=true returns the plan (create / remove / skip with the reason) and changes nothing.
        api_response = api_instance.create_marketplace_ad_rule_run(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->create_marketplace_ad_rule_run: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Run an auto-enrol rule now. dryRun=true returns the plan (create / remove / skip with the reason) and changes nothing.
        api_response = api_instance.create_marketplace_ad_rule_run(id, create_marketplace_ad_rule_run_request=create_marketplace_ad_rule_run_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->create_marketplace_ad_rule_run: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_marketplace_ad_rule_run_request** | **CreateMarketplaceAdRuleRunRequest**|  | [optional]

### Return type

**CreateMarketplaceAdRuleRunResponse**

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

# **create_sponsored_ad_billing_topup_link**
> CreateSponsoredAdBillingTopupLinkResponse create_sponsored_ad_billing_topup_link(create_sponsored_ad_billing_topup_link_request)

A Stripe Checkout link that adds amountCents ($5–$10,000) to the ad balance when the seller pays it. Nothing is charged until they do. Use an Idempotency-Key to get the same link back on a retry.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.common.error import Error
from crossly.model.sponsored.create_sponsored_ad_billing_topup_link_response import CreateSponsoredAdBillingTopupLinkResponse
from crossly.model.sponsored.create_sponsored_ad_billing_topup_link_request import CreateSponsoredAdBillingTopupLinkRequest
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
    api_instance = ads_api.AdsApi(api_client)
    create_sponsored_ad_billing_topup_link_request = CreateSponsoredAdBillingTopupLinkRequest(
        amount_cents=3.14,
        return_url="return_url_example",
    ) # CreateSponsoredAdBillingTopupLinkRequest | 

    # example passing only required values which don't have defaults set
    try:
        # A Stripe Checkout link that adds amountCents ($5–$10,000) to the ad balance when the seller pays it. Nothing is charged until they do. Use an Idempotency-Key to get the same link back on a retry.
        api_response = api_instance.create_sponsored_ad_billing_topup_link(create_sponsored_ad_billing_topup_link_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->create_sponsored_ad_billing_topup_link: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_sponsored_ad_billing_topup_link_request** | **CreateSponsoredAdBillingTopupLinkRequest**|  |

### Return type

**CreateSponsoredAdBillingTopupLinkResponse**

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

# **create_sponsored_ad_boost_remove**
> CreateSponsoredAdBoostRemoveResponse create_sponsored_ad_boost_remove(create_sponsored_ad_boost_remove_request)

Stop boosting listings in bulk.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.sponsored.create_sponsored_ad_boost_remove_request import CreateSponsoredAdBoostRemoveRequest
from crossly.model.common.error import Error
from crossly.model.sponsored.create_sponsored_ad_boost_remove_response import CreateSponsoredAdBoostRemoveResponse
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
    api_instance = ads_api.AdsApi(api_client)
    create_sponsored_ad_boost_remove_request = CreateSponsoredAdBoostRemoveRequest(
        platform_listing_ids=[
            "platform_listing_ids_example",
        ],
    ) # CreateSponsoredAdBoostRemoveRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Stop boosting listings in bulk.
        api_response = api_instance.create_sponsored_ad_boost_remove(create_sponsored_ad_boost_remove_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->create_sponsored_ad_boost_remove: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_sponsored_ad_boost_remove_request** | **CreateSponsoredAdBoostRemoveRequest**|  |

### Return type

**CreateSponsoredAdBoostRemoveResponse**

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

# **create_sponsored_ad_campaign**
> SponsoredAdCampaignResponse create_sponsored_ad_campaign(create_sponsored_ad_campaign_request)

Create a Sponsored Listings campaign: name, dailyBudgetCents (≥100), optional totalBudgetCents, defaultBidCents (5–10000; the max bid under bidStrategy \"auto\"), placements (search, browse, product_page, home_rail, storefront, worlds_surface), goal (sales | visits), optional targetCategories / targetRegions (ISO countries) / targetDevices (mobile, desktop, app), optional startsAt/endsAt, listings [{platformListingId, bidCents?, boostBps? (100–2000, pay-on-sale Boost; null clears)}], keywords [{keyword, matchType broad|phrase|exact, negative?, bidCents?}], worldTargets [{kind showroom|convention, id, bidCents?, status?}] (your showroom or a convention you host, promoted in the Crossly World directory; at least one listing or world target), status active|draft. A catalog boost: targetType \"wholesale_catalog\" + targetCatalogId (your catalog), no listings, keywords or world targets; it ranks Sponsored in the wholesale directory. bidStrategy defaults to your account default. Clicks are charged from your ad funds (ad balance and/or CBX, ad credit first); with none it waits as out_of_budget.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.common.error import Error
from crossly.model.common.sponsored_ad_campaign_response import SponsoredAdCampaignResponse
from crossly.model.sponsored.create_sponsored_ad_campaign_request import CreateSponsoredAdCampaignRequest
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
    api_instance = ads_api.AdsApi(api_client)
    create_sponsored_ad_campaign_request = CreateSponsoredAdCampaignRequest(
        name="name_example",
        goal="sales",
        daily_budget_cents=100,
        total_budget_cents=100,
        default_bid_cents=5,
        bid_strategy="manual",
        starts_at=dateutil_parser('1970-01-01T00:00:00.00Z'),
        ends_at=dateutil_parser('1970-01-01T00:00:00.00Z'),
        placements=[
            CreateSponsoredAdCampaignRequestPlacementsItem("["search","browse","product_page","home_rail"]"),
        ],
        target_categories=[],
        target_regions=[],
        target_devices=[
            CreateSponsoredAdCampaignRequestTargetDevicesItem("[]"),
        ],
        listings=[
            CreateSponsoredAdCampaignRequestListings(
                platform_listing_id="ffffffff-ffff-ffff-ffff-ffffffffffff",
                bid_cents=5,
                status="active",
                boost_bps=100,
            ),
        ],
        keywords=[
            CreateSponsoredAdCampaignRequestKeywords(
                keyword="keyword_example",
                match_type="broad",
                negative=False,
                bid_cents=5,
            ),
        ],
        world_targets=[
            CreateSponsoredAdCampaignRequestWorldTargets(
                kind="showroom",
                id="ffffffff-ffff-ffff-ffff-ffffffffffff",
                bid_cents=5,
                status="active",
            ),
        ],
        target_type="listings",
        target_catalog_id="ffffffff-ffff-ffff-ffff-ffffffffffff",
        status="active",
    ) # CreateSponsoredAdCampaignRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Create a Sponsored Listings campaign: name, dailyBudgetCents (≥100), optional totalBudgetCents, defaultBidCents (5–10000; the max bid under bidStrategy \"auto\"), placements (search, browse, product_page, home_rail, storefront, worlds_surface), goal (sales | visits), optional targetCategories / targetRegions (ISO countries) / targetDevices (mobile, desktop, app), optional startsAt/endsAt, listings [{platformListingId, bidCents?, boostBps? (100–2000, pay-on-sale Boost; null clears)}], keywords [{keyword, matchType broad|phrase|exact, negative?, bidCents?}], worldTargets [{kind showroom|convention, id, bidCents?, status?}] (your showroom or a convention you host, promoted in the Crossly World directory; at least one listing or world target), status active|draft. A catalog boost: targetType \"wholesale_catalog\" + targetCatalogId (your catalog), no listings, keywords or world targets; it ranks Sponsored in the wholesale directory. bidStrategy defaults to your account default. Clicks are charged from your ad funds (ad balance and/or CBX, ad credit first); with none it waits as out_of_budget.
        api_response = api_instance.create_sponsored_ad_campaign(create_sponsored_ad_campaign_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->create_sponsored_ad_campaign: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_sponsored_ad_campaign_request** | **CreateSponsoredAdCampaignRequest**|  |

### Return type

**SponsoredAdCampaignResponse**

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

# **create_sponsored_ad_campaign_duplicate**
> SponsoredAdCampaignResponse create_sponsored_ad_campaign_duplicate(id)

Copy a campaign (settings, listings, keywords) as a new draft.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.common.error import Error
from crossly.model.common.sponsored_ad_campaign_response import SponsoredAdCampaignResponse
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
    api_instance = ads_api.AdsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Copy a campaign (settings, listings, keywords) as a new draft.
        api_response = api_instance.create_sponsored_ad_campaign_duplicate(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->create_sponsored_ad_campaign_duplicate: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**SponsoredAdCampaignResponse**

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

# **create_sponsored_ad_campaign_status**
> SponsoredAdCampaignResponse create_sponsored_ad_campaign_status(id)

Set a campaign active (launch/resume), paused, or ended (final). Resuming with no ad funds to pay for clicks leaves it out_of_budget until you top up.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.common.error import Error
from crossly.model.common.sponsored_ad_campaign_response import SponsoredAdCampaignResponse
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
    api_instance = ads_api.AdsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Set a campaign active (launch/resume), paused, or ended (final). Resuming with no ad funds to pay for clicks leaves it out_of_budget until you top up.
        api_response = api_instance.create_sponsored_ad_campaign_status(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->create_sponsored_ad_campaign_status: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**SponsoredAdCampaignResponse**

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

# **delete_marketplace_ad_rule**
> DeleteStoryResponse delete_marketplace_ad_rule(id)

Delete an auto-enrol rule. Listings it enrolled stay in the campaign.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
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
    api_instance = ads_api.AdsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Delete an auto-enrol rule. Listings it enrolled stay in the campaign.
        api_response = api_instance.delete_marketplace_ad_rule(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->delete_marketplace_ad_rule: %s\n" % e)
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

# **get_ad_offsite**
> GetAdOffsiteResponse get_ad_offsite()

Your offsite-ads opt-in and its terms.

Offsite ads spend your CBX advertising budget on external networks — Google, Meta and similar — at our discretion. Your item gets promoted, and the traffic lands on Crossly. OFF unless you turn it on, and there is no path that enables it on your behalf. Media is passed through AT COST with a separate, disclosed management fee, so you can always see how much of your budget reached the auction. `minReturnBps` is a STOP, not a guarantee: below it, offsite spend auto-pauses and the rest of your budget reverts to on-platform placement. Nobody can honestly promise ad performance; what we can promise is that it stops.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.ad.get_ad_offsite_response import GetAdOffsiteResponse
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
    api_instance = ads_api.AdsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your offsite-ads opt-in and its terms.
        api_response = api_instance.get_ad_offsite()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->get_ad_offsite: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetAdOffsiteResponse**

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

# **get_ad_offsite_eligibility**
> GetAdOffsiteEligibilityResponse get_ad_offsite_eligibility(network, category)

Whether an item can run offsite, and why not.

Reasons: `not_opted_in`, `auto_paused`, `network_not_allowed`, `category_not_allowlisted`, `no_adapter`, `no_budget`. The category check is an ALLOWLIST, so an unclassified category is not eligible. That is not bureaucracy: ad networks suspend the ACCOUNT over a prohibited item, and the account is one shared resource across every merchant using this — so one listing could take offsite ads away from all of them. A blocklist would fail open on the first category nobody thought of.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.ad.get_ad_offsite_eligibility_response import GetAdOffsiteEligibilityResponse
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
    api_instance = ads_api.AdsApi(api_client)
    network = "google" # str | 
    category = "category_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Whether an item can run offsite, and why not.
        api_response = api_instance.get_ad_offsite_eligibility(network, category)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->get_ad_offsite_eligibility: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **network** | **str**|  |
 **category** | **str**|  |

### Return type

**GetAdOffsiteEligibilityResponse**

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

# **get_ad_offsite_report**
> GetAdOffsiteReportResponse get_ad_offsite_report()

What your offsite budget bought — including the misses.

Spend, impressions and clicks are reported whether or not anything converted. A report showing only conversions is a report nobody can audit, and this is a feature where you handed over discretion over your money. `mediaCostCents` versus `managementFeeCents` answers \"how much of my budget reached the auction\" — the two are recorded separately so the answer survives. `spilloverConversions` is sales your ads produced on OTHER sellers' items. Reported so you can see whether offsite traffic is reaching buyers who want your item — a high spillover rate is the signal to turn it off. `returnBps` is attributed revenue as bps of spend; compare it with your `minReturnBps` floor.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.ad.get_ad_offsite_report_response import GetAdOffsiteReportResponse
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
    api_instance = ads_api.AdsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # What your offsite budget bought — including the misses.
        api_response = api_instance.get_ad_offsite_report()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->get_ad_offsite_report: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetAdOffsiteReportResponse**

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

# **get_listing_ad_listing**
> GetListingAdListingResponse get_listing_ad_listing(listing_id)

Every promotion of one listing: its Crossly campaigns and Boost, and each marketplace ad with status, campaign, rate and last sync.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.listing.get_listing_ad_listing_response import GetListingAdListingResponse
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
    api_instance = ads_api.AdsApi(api_client)
    listing_id = "listingId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Every promotion of one listing: its Crossly campaigns and Boost, and each marketplace ad with status, campaign, rate and last sync.
        api_response = api_instance.get_listing_ad_listing(listing_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->get_listing_ad_listing: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **listing_id** | **str**|  |

### Return type

**GetListingAdListingResponse**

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

# **get_marketplace_ad_campaign**
> GetMarketplaceAdCampaignResponse get_marketplace_ad_campaign(platform, campaign_id)

One marketplace campaign with its listings enrolled, sales while promoted and estimated ad fees (30 days).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.common.error import Error
from crossly.model.marketplace.get_marketplace_ad_campaign_response import GetMarketplaceAdCampaignResponse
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
    api_instance = ads_api.AdsApi(api_client)
    platform = "platform_example" # str | 
    campaign_id = "campaignId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # One marketplace campaign with its listings enrolled, sales while promoted and estimated ad fees (30 days).
        api_response = api_instance.get_marketplace_ad_campaign(platform, campaign_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->get_marketplace_ad_campaign: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **platform** | **str**|  |
 **campaign_id** | **str**|  |

### Return type

**GetMarketplaceAdCampaignResponse**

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

# **get_marketplace_ad_rule**
> MarketplaceAdRuleResponse get_marketplace_ad_rule(id)

One auto-enrol rule.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.common.error import Error
from crossly.model.common.marketplace_ad_rule_response import MarketplaceAdRuleResponse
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
    api_instance = ads_api.AdsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # One auto-enrol rule.
        api_response = api_instance.get_marketplace_ad_rule(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->get_marketplace_ad_rule: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**MarketplaceAdRuleResponse**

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

# **get_sponsored_ad_billing**
> GetSponsoredAdBillingResponse get_sponsored_ad_billing()

What pays for your ads: headroom across the billing rails (ad balance and/or CBX), unbilled click spend, settlement charges, daily spend, Boost fees and CBX ad-credit grants; funds is the full funds summary (same as /v1/sponsored-ads/funds). refresh=true re-reads the balance.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.sponsored.get_sponsored_ad_billing_response import GetSponsoredAdBillingResponse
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
    api_instance = ads_api.AdsApi(api_client)
    refresh = True # bool |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # What pays for your ads: headroom across the billing rails (ad balance and/or CBX), unbilled click spend, settlement charges, daily spend, Boost fees and CBX ad-credit grants; funds is the full funds summary (same as /v1/sponsored-ads/funds). refresh=true re-reads the balance.
        api_response = api_instance.get_sponsored_ad_billing(refresh=refresh)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->get_sponsored_ad_billing: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **refresh** | **bool**|  | [optional]

### Return type

**GetSponsoredAdBillingResponse**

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

# **get_sponsored_ad_billing_statement**
> GetSponsoredAdBillingStatementResponse get_sponsored_ad_billing_statement(month)

One month's ads statement: opening and closing ad balance, top-ups, click spend by campaign, how clicks were paid, credits, refunds and Boost fees.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.common.error import Error
from crossly.model.sponsored.get_sponsored_ad_billing_statement_response import GetSponsoredAdBillingStatementResponse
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
    api_instance = ads_api.AdsApi(api_client)
    month = "month_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # One month's ads statement: opening and closing ad balance, top-ups, click spend by campaign, how clicks were paid, credits, refunds and Boost fees.
        api_response = api_instance.get_sponsored_ad_billing_statement(month)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->get_sponsored_ad_billing_statement: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **month** | **str**|  |

### Return type

**GetSponsoredAdBillingStatementResponse**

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

# **get_sponsored_ad_billing_statement_pdf**
> file_type get_sponsored_ad_billing_statement_pdf(month)

One month's ads statement as a PDF.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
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
    api_instance = ads_api.AdsApi(api_client)
    month = "month_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # One month's ads statement as a PDF.
        api_response = api_instance.get_sponsored_ad_billing_statement_pdf(month)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->get_sponsored_ad_billing_statement_pdf: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **month** | **str**|  |

### Return type

**file_type**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/pdf, application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A PDF document. |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_sponsored_ad_billing_topup_receipt**
> file_type get_sponsored_ad_billing_topup_receipt(id)

One ad balance top-up's receipt as a PDF (each top-up in the billing history carries its id and receipt number).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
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
    api_instance = ads_api.AdsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # One ad balance top-up's receipt as a PDF (each top-up in the billing history carries its id and receipt number).
        api_response = api_instance.get_sponsored_ad_billing_topup_receipt(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->get_sponsored_ad_billing_topup_receipt: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**file_type**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/pdf, application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A PDF document. |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_sponsored_ad_campaign**
> SponsoredAdCampaignResponse get_sponsored_ad_campaign(id)

One campaign: settings, its listings (bid, suggested bid, live, per-listing stats) and keywords. A catalog boost (targetType wholesale_catalog) has `catalogs`: per boosted catalog impressions, clicks, spend, attributed trade orders and revenue, CTR and ROAS.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.common.error import Error
from crossly.model.common.sponsored_ad_campaign_response import SponsoredAdCampaignResponse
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
    api_instance = ads_api.AdsApi(api_client)
    id = "id_example" # str | 
    _from = "from_example" # str |  (optional)
    to = "to_example" # str |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # One campaign: settings, its listings (bid, suggested bid, live, per-listing stats) and keywords. A catalog boost (targetType wholesale_catalog) has `catalogs`: per boosted catalog impressions, clicks, spend, attributed trade orders and revenue, CTR and ROAS.
        api_response = api_instance.get_sponsored_ad_campaign(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->get_sponsored_ad_campaign: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # One campaign: settings, its listings (bid, suggested bid, live, per-listing stats) and keywords. A catalog boost (targetType wholesale_catalog) has `catalogs`: per boosted catalog impressions, clicks, spend, attributed trade orders and revenue, CTR and ROAS.
        api_response = api_instance.get_sponsored_ad_campaign(id, _from=_from, to=to)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->get_sponsored_ad_campaign: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **_from** | **str**|  | [optional]
 **to** | **str**|  | [optional]

### Return type

**SponsoredAdCampaignResponse**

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

# **get_sponsored_ad_fund**
> GetSponsoredAdFundResponse get_sponsored_ad_fund()

What can pay for clicks now: the billing rails in effect (ad balance and/or CBX), the ad balance and ad credit, CBX headroom, unbilled clicks, available cents, auto top-up, the saved payment method and the refundable balance. refresh=true re-reads CBX.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.sponsored.get_sponsored_ad_fund_response import GetSponsoredAdFundResponse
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
    api_instance = ads_api.AdsApi(api_client)
    refresh = True # bool |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # What can pay for clicks now: the billing rails in effect (ad balance and/or CBX), the ad balance and ad credit, CBX headroom, unbilled clicks, available cents, auto top-up, the saved payment method and the refundable balance. refresh=true re-reads CBX.
        api_response = api_instance.get_sponsored_ad_fund(refresh=refresh)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->get_sponsored_ad_fund: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **refresh** | **bool**|  | [optional]

### Return type

**GetSponsoredAdFundResponse**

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

# **get_sponsored_ad_report**
> GetSponsoredAdReportResponse get_sponsored_ad_report()

Sponsored report for a range: totals (spend, impressions, clicks, CTR, average CPC, attributed orders and revenue, ROAS), a zero-filled daily series, per-campaign rows (targetType listings | wholesale_catalog) and `catalogs`, one row per boosted catalog. Listing orders are Crossly purchases of the advertised listing within 7 days of a click by the same buyer; catalog orders are trade orders with that seller within 7 days of a catalog click by the same buyer. Catalog impressions count once per viewer per day.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.common.error import Error
from crossly.model.sponsored.get_sponsored_ad_report_response import GetSponsoredAdReportResponse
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
    api_instance = ads_api.AdsApi(api_client)
    _from = "from_example" # str |  (optional)
    to = "to_example" # str |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Sponsored report for a range: totals (spend, impressions, clicks, CTR, average CPC, attributed orders and revenue, ROAS), a zero-filled daily series, per-campaign rows (targetType listings | wholesale_catalog) and `catalogs`, one row per boosted catalog. Listing orders are Crossly purchases of the advertised listing within 7 days of a click by the same buyer; catalog orders are trade orders with that seller within 7 days of a catalog click by the same buyer. Catalog impressions count once per viewer per day.
        api_response = api_instance.get_sponsored_ad_report(_from=_from, to=to)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->get_sponsored_ad_report: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **_from** | **str**|  | [optional]
 **to** | **str**|  | [optional]

### Return type

**GetSponsoredAdReportResponse**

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

# **get_sponsored_ad_setting**
> SponsoredAdResponse get_sponsored_ad_setting()

Ads quick settings: adsPaused, accountDailyCapCents and spentTodayCents, defaultBidStrategy, autoTopup.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.common.sponsored_ad_response import SponsoredAdResponse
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
    api_instance = ads_api.AdsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Ads quick settings: adsPaused, accountDailyCapCents and spentTodayCents, defaultBidStrategy, autoTopup.
        api_response = api_instance.get_sponsored_ad_setting()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->get_sponsored_ad_setting: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**SponsoredAdResponse**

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

# **list_listing_ad_campaigns**
> ListListingAdCampaignsResponse list_listing_ad_campaigns(platform)

Your ad campaigns on one marketplace (cached up to 15 minutes; refresh=true asks the marketplace now).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.common.error import Error
from crossly.model.listing.list_listing_ad_campaigns_response import ListListingAdCampaignsResponse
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
    api_instance = ads_api.AdsApi(api_client)
    platform = "platform_example" # str | 
    refresh = "0" # str |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Your ad campaigns on one marketplace (cached up to 15 minutes; refresh=true asks the marketplace now).
        api_response = api_instance.list_listing_ad_campaigns(platform)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->list_listing_ad_campaigns: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Your ad campaigns on one marketplace (cached up to 15 minutes; refresh=true asks the marketplace now).
        api_response = api_instance.list_listing_ad_campaigns(platform, refresh=refresh)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->list_listing_ad_campaigns: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **platform** | **str**|  |
 **refresh** | **str**|  | [optional]

### Return type

**ListListingAdCampaignsResponse**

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

# **list_listing_ad_platforms**
> ListListingAdPlatformsResponse list_listing_ad_platforms()

The ads registry: each marketplace that sells promotion, its programs (kind, scope, campaign and listing fields), which verbs are wired / need a capture / are unsupported, and whether you are connected there.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.listing.list_listing_ad_platforms_response import ListListingAdPlatformsResponse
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
    api_instance = ads_api.AdsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # The ads registry: each marketplace that sells promotion, its programs (kind, scope, campaign and listing fields), which verbs are wired / need a capture / are unsupported, and whether you are connected there.
        api_response = api_instance.list_listing_ad_platforms()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->list_listing_ad_platforms: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListListingAdPlatformsResponse**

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

# **list_marketplace_ad_campaign_candidates**
> ListMarketplaceAdCampaignCandidatesResponse list_marketplace_ad_campaign_candidates(platform, campaign_id)

Your live listings on that marketplace that are not in this campaign (otherCampaignId when they sit in another).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.marketplace.list_marketplace_ad_campaign_candidates_response import ListMarketplaceAdCampaignCandidatesResponse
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
    api_instance = ads_api.AdsApi(api_client)
    platform = "platform_example" # str | 
    campaign_id = "campaignId_example" # str | 
    q = "q_example" # str |  (optional)
    page = 3.14 # float |  (optional)
    page_size = 3.14 # float |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Your live listings on that marketplace that are not in this campaign (otherCampaignId when they sit in another).
        api_response = api_instance.list_marketplace_ad_campaign_candidates(platform, campaign_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->list_marketplace_ad_campaign_candidates: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Your live listings on that marketplace that are not in this campaign (otherCampaignId when they sit in another).
        api_response = api_instance.list_marketplace_ad_campaign_candidates(platform, campaign_id, q=q, page=page, page_size=page_size)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->list_marketplace_ad_campaign_candidates: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **platform** | **str**|  |
 **campaign_id** | **str**|  |
 **q** | **str**|  | [optional]
 **page** | **float**|  | [optional]
 **page_size** | **float**|  | [optional]

### Return type

**ListMarketplaceAdCampaignCandidatesResponse**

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

# **list_marketplace_ad_campaign_listings**
> ListMarketplaceAdCampaignListingsResponse list_marketplace_ad_campaign_listings(platform, campaign_id)

A marketplace campaign's enrolled listings: price, ad status, rate, the rule that enrolled it. Filters q, status; paged.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.marketplace.list_marketplace_ad_campaign_listings_response import ListMarketplaceAdCampaignListingsResponse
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
    api_instance = ads_api.AdsApi(api_client)
    platform = "platform_example" # str | 
    campaign_id = "campaignId_example" # str | 
    q = "q_example" # str |  (optional)
    status = "live" # str |  (optional)
    page = 3.14 # float |  (optional)
    page_size = 3.14 # float |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # A marketplace campaign's enrolled listings: price, ad status, rate, the rule that enrolled it. Filters q, status; paged.
        api_response = api_instance.list_marketplace_ad_campaign_listings(platform, campaign_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->list_marketplace_ad_campaign_listings: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # A marketplace campaign's enrolled listings: price, ad status, rate, the rule that enrolled it. Filters q, status; paged.
        api_response = api_instance.list_marketplace_ad_campaign_listings(platform, campaign_id, q=q, status=status, page=page, page_size=page_size)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->list_marketplace_ad_campaign_listings: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **platform** | **str**|  |
 **campaign_id** | **str**|  |
 **q** | **str**|  | [optional]
 **status** | **str**|  | [optional]
 **page** | **float**|  | [optional]
 **page_size** | **float**|  | [optional]

### Return type

**ListMarketplaceAdCampaignListingsResponse**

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

# **list_marketplace_ad_rules**
> ListMarketplaceAdRulesResponse list_marketplace_ad_rules()

The store's auto-enrol rules for marketplace campaigns, with each one's last run.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.common.error import Error
from crossly.model.marketplace.list_marketplace_ad_rules_response import ListMarketplaceAdRulesResponse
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
    api_instance = ads_api.AdsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # The store's auto-enrol rules for marketplace campaigns, with each one's last run.
        api_response = api_instance.list_marketplace_ad_rules()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->list_marketplace_ad_rules: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListMarketplaceAdRulesResponse**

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

# **list_marketplace_ads**
> ListMarketplaceAdsResponse list_marketplace_ads()

Every marketplace ad campaign in one list: platform, name, program, status, ad rate or budget, listings enrolled, sales while promoted and estimated ad fees over `days`. A marketplace Crossly cannot manage yet is one row with its state (not_connected, needs_capture, not_supported, error). Filters q, platform, status; sort platform | name | sales | listings; paged.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.common.error import Error
from crossly.model.marketplace.list_marketplace_ads_response import ListMarketplaceAdsResponse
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
    api_instance = ads_api.AdsApi(api_client)
    q = "q_example" # str |  (optional)
    platform = "platform_example" # str |  (optional)
    status = "paused" # str |  (optional)
    sort = "platform" # str |  (optional)
    days = 3.14 # float | Attribution window for sales while promoted, in days. (optional)
    refresh = "0" # str |  (optional)
    page = 3.14 # float |  (optional)
    page_size = 3.14 # float |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Every marketplace ad campaign in one list: platform, name, program, status, ad rate or budget, listings enrolled, sales while promoted and estimated ad fees over `days`. A marketplace Crossly cannot manage yet is one row with its state (not_connected, needs_capture, not_supported, error). Filters q, platform, status; sort platform | name | sales | listings; paged.
        api_response = api_instance.list_marketplace_ads(q=q, platform=platform, status=status, sort=sort, days=days, refresh=refresh, page=page, page_size=page_size)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->list_marketplace_ads: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **q** | **str**|  | [optional]
 **platform** | **str**|  | [optional]
 **status** | **str**|  | [optional]
 **sort** | **str**|  | [optional]
 **days** | **float**| Attribution window for sales while promoted, in days. | [optional]
 **refresh** | **str**|  | [optional]
 **page** | **float**|  | [optional]
 **page_size** | **float**|  | [optional]

### Return type

**ListMarketplaceAdsResponse**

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

# **list_sponsored_ad_billing_history**
> ListSponsoredAdBillingHistoryResponse list_sponsored_ad_billing_history()

Billing history newest first: top-ups (status, receipt number), click charges (how each was paid: ad balance, credit, CBX, written off), credits, refunds and Boost fees. kind filters; before (ISO time) pages; limit ≤ 100.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.common.error import Error
from crossly.model.sponsored.list_sponsored_ad_billing_history_response import ListSponsoredAdBillingHistoryResponse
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
    api_instance = ads_api.AdsApi(api_client)
    kind = "refund" # str |  (optional)
    before = "before_example" # str |  (optional)
    limit = 3.14 # float |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Billing history newest first: top-ups (status, receipt number), click charges (how each was paid: ad balance, credit, CBX, written off), credits, refunds and Boost fees. kind filters; before (ISO time) pages; limit ≤ 100.
        api_response = api_instance.list_sponsored_ad_billing_history(kind=kind, before=before, limit=limit)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->list_sponsored_ad_billing_history: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **kind** | **str**|  | [optional]
 **before** | **str**|  | [optional]
 **limit** | **float**|  | [optional]

### Return type

**ListSponsoredAdBillingHistoryResponse**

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

# **list_sponsored_ad_billing_statements**
> ListSponsoredAdBillingStatementsResponse list_sponsored_ad_billing_statements()

Months (YYYY-MM) with any ad billing activity, newest first.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.common.error import Error
from crossly.model.sponsored.list_sponsored_ad_billing_statements_response import ListSponsoredAdBillingStatementsResponse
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
    api_instance = ads_api.AdsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Months (YYYY-MM) with any ad billing activity, newest first.
        api_response = api_instance.list_sponsored_ad_billing_statements()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->list_sponsored_ad_billing_statements: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListSponsoredAdBillingStatementsResponse**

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

# **list_sponsored_ad_boosts**
> ListSponsoredAdBoostsResponse list_sponsored_ad_boosts()

Boosted (pay-on-sale) listings: the rate, sales and fees taken so far. A boost lifts organic ranking by up to 10% and costs its rate only when the listing sells on Crossly.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.sponsored.list_sponsored_ad_boosts_response import ListSponsoredAdBoostsResponse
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
    api_instance = ads_api.AdsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Boosted (pay-on-sale) listings: the rate, sales and fees taken so far. A boost lifts organic ranking by up to 10% and costs its rate only when the listing sells on Crossly.
        api_response = api_instance.list_sponsored_ad_boosts()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->list_sponsored_ad_boosts: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListSponsoredAdBoostsResponse**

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

# **list_sponsored_ad_campaigns**
> ListSponsoredAdCampaignsResponse list_sponsored_ad_campaigns()

Your Sponsored Listings campaigns with status, pacing (spent today, daily cap reached), budgets, bids, placements and stats for the range (from/to, YYYY-MM-DD; default last 30 days).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.sponsored.list_sponsored_ad_campaigns_response import ListSponsoredAdCampaignsResponse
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
    api_instance = ads_api.AdsApi(api_client)
    _from = "from_example" # str |  (optional)
    to = "to_example" # str |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Your Sponsored Listings campaigns with status, pacing (spent today, daily cap reached), budgets, bids, placements and stats for the range (from/to, YYYY-MM-DD; default last 30 days).
        api_response = api_instance.list_sponsored_ad_campaigns(_from=_from, to=to)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->list_sponsored_ad_campaigns: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **_from** | **str**|  | [optional]
 **to** | **str**|  | [optional]

### Return type

**ListSponsoredAdCampaignsResponse**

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

# **list_sponsored_ad_listings**
> ListSponsoredAdListingsResponse list_sponsored_ad_listings()

Per-listing ad performance across campaigns for a range, plus suggestions: live listings with views but few sales that are not sponsored yet, with a suggested bid.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.common.error import Error
from crossly.model.sponsored.list_sponsored_ad_listings_response import ListSponsoredAdListingsResponse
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
    api_instance = ads_api.AdsApi(api_client)
    _from = "from_example" # str |  (optional)
    to = "to_example" # str |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Per-listing ad performance across campaigns for a range, plus suggestions: live listings with views but few sales that are not sponsored yet, with a suggested bid.
        api_response = api_instance.list_sponsored_ad_listings(_from=_from, to=to)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->list_sponsored_ad_listings: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **_from** | **str**|  | [optional]
 **to** | **str**|  | [optional]

### Return type

**ListSponsoredAdListingsResponse**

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

# **update_ad_offsite**
> UpdateAdOffsiteResponse update_ad_offsite(update_ad_offsite_request)

Turn offsite ads on or off. Yours alone to set.

The toggle. Nothing else in the system sets `enabled` — no onboarding default, no bulk enable, no admin override. `maxOffsiteShareBps` caps how much of your budget may leave the platform, so opting in does not mean discovering the whole thing went to Google. `minReturnBps` sets the floor below which offsite spend auto-pauses: 20000 means we must return $2 of attributed revenue per $1 spent over the window. Toggling either way clears any existing auto-pause, so turning it back on later does not inherit a pause from months ago. When one of your ads brings a buyer who purchases somebody ELSE's item, that is reported to you as spillover so you can judge whether offsite traffic is reaching buyers who want YOUR item, and switch it off if not. It is not credited back — you bought clicks, which is how every ad market works.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.ad.update_ad_offsite_response import UpdateAdOffsiteResponse
from crossly.model.common.error import Error
from crossly.model.ad.update_ad_offsite_request import UpdateAdOffsiteRequest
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
    api_instance = ads_api.AdsApi(api_client)
    update_ad_offsite_request = UpdateAdOffsiteRequest(
        enabled=True,
        max_offsite_share_bps=3.14,
        min_return_bps=3.14,
        return_window_days=3.14,
        allowed_networks=[
            "allowed_networks_example",
        ],
    ) # UpdateAdOffsiteRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Turn offsite ads on or off. Yours alone to set.
        api_response = api_instance.update_ad_offsite(update_ad_offsite_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->update_ad_offsite: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_ad_offsite_request** | **UpdateAdOffsiteRequest**|  |

### Return type

**UpdateAdOffsiteResponse**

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

# **update_listing_ad_campaign**
> CreateListingAdCampaignResponse update_listing_ad_campaign(platform, campaign_id, update_listing_ad_campaign_request)

Change a marketplace campaign: name, dailyBudgetCents, endsAt (null clears), status paused | running | ended.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_ad_campaign_response import CreateListingAdCampaignResponse
from crossly.model.listing.update_listing_ad_campaign_request import UpdateListingAdCampaignRequest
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
    api_instance = ads_api.AdsApi(api_client)
    platform = "platform_example" # str | 
    campaign_id = "campaignId_example" # str | 
    update_listing_ad_campaign_request = UpdateListingAdCampaignRequest(
        name="name_example",
        daily_budget_cents=3.14,
        ends_at="ends_at_example",
        status="paused",
    ) # UpdateListingAdCampaignRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Change a marketplace campaign: name, dailyBudgetCents, endsAt (null clears), status paused | running | ended.
        api_response = api_instance.update_listing_ad_campaign(platform, campaign_id, update_listing_ad_campaign_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->update_listing_ad_campaign: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **platform** | **str**|  |
 **campaign_id** | **str**|  |
 **update_listing_ad_campaign_request** | **UpdateListingAdCampaignRequest**|  |

### Return type

**CreateListingAdCampaignResponse**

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

# **update_listing_ad_listing_rate**
> UpdateListingAdListingRateResponse update_listing_ad_listing_rate(platform, platform_listing_id, update_listing_ad_listing_rate_request)

Change one promoted listing's ad rate (percent of the sale) in the campaign it is in.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.listing.update_listing_ad_listing_rate_request import UpdateListingAdListingRateRequest
from crossly.model.common.error import Error
from crossly.model.listing.update_listing_ad_listing_rate_response import UpdateListingAdListingRateResponse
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
    api_instance = ads_api.AdsApi(api_client)
    platform = "platform_example" # str | 
    platform_listing_id = "platformListingId_example" # str | 
    update_listing_ad_listing_rate_request = UpdateListingAdListingRateRequest(
        rate_pct=3.14,
    ) # UpdateListingAdListingRateRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Change one promoted listing's ad rate (percent of the sale) in the campaign it is in.
        api_response = api_instance.update_listing_ad_listing_rate(platform, platform_listing_id, update_listing_ad_listing_rate_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->update_listing_ad_listing_rate: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **platform** | **str**|  |
 **platform_listing_id** | **str**|  |
 **update_listing_ad_listing_rate_request** | **UpdateListingAdListingRateRequest**|  |

### Return type

**UpdateListingAdListingRateResponse**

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

# **update_marketplace_ad_rule**
> MarketplaceAdRuleResponse update_marketplace_ad_rule(id, update_marketplace_ad_rule_request)

Change an auto-enrol rule: name, campaignId, filters, ratePct, maxRateByMargin, enabled.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.common.error import Error
from crossly.model.marketplace.update_marketplace_ad_rule_request import UpdateMarketplaceAdRuleRequest
from crossly.model.common.marketplace_ad_rule_response import MarketplaceAdRuleResponse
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
    api_instance = ads_api.AdsApi(api_client)
    id = "id_example" # str | 
    update_marketplace_ad_rule_request = UpdateMarketplaceAdRuleRequest(
        name="name_example",
        campaign_id="campaign_id_example",
        filters=CreateMarketplaceAdRuleRequestFilters(
            min_days_listed=3.14,
            category="category_example",
            price_min_cents=3.14,
            price_max_cents=3.14,
            labels=[
                "labels_example",
            ],
        ),
        rate_pct=3.14,
        max_rate_by_margin=True,
        enabled=True,
    ) # UpdateMarketplaceAdRuleRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Change an auto-enrol rule: name, campaignId, filters, ratePct, maxRateByMargin, enabled.
        api_response = api_instance.update_marketplace_ad_rule(id, update_marketplace_ad_rule_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->update_marketplace_ad_rule: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_marketplace_ad_rule_request** | **UpdateMarketplaceAdRuleRequest**|  |

### Return type

**MarketplaceAdRuleResponse**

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

# **update_sponsored_ad_billing_auto_topup**
> SponsoredAdResponse update_sponsored_ad_billing_auto_topup(update_sponsored_ad_billing_auto_topup_request)

Auto top-up: enabled, thresholdCents (top up when the ad balance drops below it), amountCents (how much). Needs a saved payment method (the first top-up saves it).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.common.sponsored_ad_response import SponsoredAdResponse
from crossly.model.common.error import Error
from crossly.model.sponsored.update_sponsored_ad_billing_auto_topup_request import UpdateSponsoredAdBillingAutoTopupRequest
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
    api_instance = ads_api.AdsApi(api_client)
    update_sponsored_ad_billing_auto_topup_request = UpdateSponsoredAdBillingAutoTopupRequest(
        enabled=True,
        threshold_cents=3.14,
        amount_cents=3.14,
    ) # UpdateSponsoredAdBillingAutoTopupRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Auto top-up: enabled, thresholdCents (top up when the ad balance drops below it), amountCents (how much). Needs a saved payment method (the first top-up saves it).
        api_response = api_instance.update_sponsored_ad_billing_auto_topup(update_sponsored_ad_billing_auto_topup_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->update_sponsored_ad_billing_auto_topup: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_sponsored_ad_billing_auto_topup_request** | **UpdateSponsoredAdBillingAutoTopupRequest**|  |

### Return type

**SponsoredAdResponse**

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

# **update_sponsored_ad_boost**
> UpdateSponsoredAdBoostResponse update_sponsored_ad_boost(update_sponsored_ad_boost_request)

Boost listings in bulk (platformListingIds, upliftBps 100–2000 = 1–20%), or change their rate. Your own live Crossly listings only.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.sponsored.update_sponsored_ad_boost_request import UpdateSponsoredAdBoostRequest
from crossly.model.sponsored.update_sponsored_ad_boost_response import UpdateSponsoredAdBoostResponse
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
    api_instance = ads_api.AdsApi(api_client)
    update_sponsored_ad_boost_request = UpdateSponsoredAdBoostRequest(
        platform_listing_ids=[
            "platform_listing_ids_example",
        ],
        uplift_bps=3.14,
    ) # UpdateSponsoredAdBoostRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Boost listings in bulk (platformListingIds, upliftBps 100–2000 = 1–20%), or change their rate. Your own live Crossly listings only.
        api_response = api_instance.update_sponsored_ad_boost(update_sponsored_ad_boost_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->update_sponsored_ad_boost: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_sponsored_ad_boost_request** | **UpdateSponsoredAdBoostRequest**|  |

### Return type

**UpdateSponsoredAdBoostResponse**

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

# **update_sponsored_ad_campaign**
> SponsoredAdCampaignResponse update_sponsored_ad_campaign(id, update_sponsored_ad_campaign_request)

Edit a campaign. Any of the create fields; listings and keywords, when given, replace the current set. Raising the total budget resumes a campaign stopped by it.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.common.error import Error
from crossly.model.common.sponsored_ad_campaign_response import SponsoredAdCampaignResponse
from crossly.model.sponsored.update_sponsored_ad_campaign_request import UpdateSponsoredAdCampaignRequest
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
    api_instance = ads_api.AdsApi(api_client)
    id = "id_example" # str | 
    update_sponsored_ad_campaign_request = UpdateSponsoredAdCampaignRequest(
        name="name_example",
        goal="sales",
        daily_budget_cents=100,
        total_budget_cents=100,
        default_bid_cents=5,
        bid_strategy="manual",
        starts_at=dateutil_parser('1970-01-01T00:00:00.00Z'),
        ends_at=dateutil_parser('1970-01-01T00:00:00.00Z'),
        placements=[
            UpdateSponsoredAdCampaignRequestPlacementsItem("search"),
        ],
        target_categories=[
            "target_categories_example",
        ],
        target_regions=[
            "AE",
        ],
        target_devices=[
            UpdateSponsoredAdCampaignRequestTargetDevicesItem("mobile"),
        ],
        listings=[
            CreateSponsoredAdCampaignRequestListings(
                platform_listing_id="ffffffff-ffff-ffff-ffff-ffffffffffff",
                bid_cents=5,
                status="active",
                boost_bps=100,
            ),
        ],
        keywords=[
            CreateSponsoredAdCampaignRequestKeywords(
                keyword="keyword_example",
                match_type="broad",
                negative=False,
                bid_cents=5,
            ),
        ],
        world_targets=[
            CreateSponsoredAdCampaignRequestWorldTargets(
                kind="showroom",
                id="ffffffff-ffff-ffff-ffff-ffffffffffff",
                bid_cents=5,
                status="active",
            ),
        ],
    ) # UpdateSponsoredAdCampaignRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Edit a campaign. Any of the create fields; listings and keywords, when given, replace the current set. Raising the total budget resumes a campaign stopped by it.
        api_response = api_instance.update_sponsored_ad_campaign(id, update_sponsored_ad_campaign_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->update_sponsored_ad_campaign: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_sponsored_ad_campaign_request** | **UpdateSponsoredAdCampaignRequest**|  |

### Return type

**SponsoredAdCampaignResponse**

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

# **update_sponsored_ad_setting**
> SponsoredAdResponse update_sponsored_ad_setting()

Change ads quick settings: adsPaused (pause / resume every ad), accountDailyCapCents (null = no cap), defaultBidStrategy (auto | manual) for new campaigns, autoTopup {enabled, thresholdCents?, amountCents?}, railPreference (cash_first | cbx_first, both rails live only).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ads_api
from crossly.model.common.sponsored_ad_response import SponsoredAdResponse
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
    api_instance = ads_api.AdsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Change ads quick settings: adsPaused (pause / resume every ad), accountDailyCapCents (null = no cap), defaultBidStrategy (auto | manual) for new campaigns, autoTopup {enabled, thresholdCents?, amountCents?}, railPreference (cash_first | cbx_first, both rails live only).
        api_response = api_instance.update_sponsored_ad_setting()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AdsApi->update_sponsored_ad_setting: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**SponsoredAdResponse**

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

