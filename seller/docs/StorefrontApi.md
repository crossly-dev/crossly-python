# crossly.StorefrontApi

All URIs are relative to *https://crossly.net/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_storefront_consignment_consignor**](StorefrontApi.md#create_storefront_consignment_consignor) | **POST** /v1/storefront/consignment/consignors | Add a consignor and their first agreement (the store’s default terms unless &#x60;agreement&#x60; is sent). A Stripe Connect payout method needs their &#x60;stripeAccountId&#x60;.
[**create_storefront_consignment_consignor_agreement**](StorefrontApi.md#create_storefront_consignment_consignor_agreement) | **POST** /v1/storefront/consignment/consignors/{id}/agreements | A new agreement for a consignor (new terms, or their signature: &#x60;signed&#x60; + &#x60;signatureName&#x60;). Items taken in from now on use it; items already in keep the split they came in on.
[**create_storefront_consignment_consignor_item**](StorefrontApi.md#create_storefront_consignment_consignor_item) | **POST** /v1/storefront/consignment/consignors/{id}/items | Make one of your inventory items this consignor’s, on their current agreement (its sales then book their share as cost of goods).
[**create_storefront_consignment_consignor_payout**](StorefrontApi.md#create_storefront_consignment_consignor_payout) | **POST** /v1/storefront/consignment/consignors/{id}/payouts | Mark money paid to a consignor (&#x60;amountCents&#x60;, at most what is owed). &#x60;method&#x60; manual (default) or stripe_connect_transfer with the &#x60;stripeTransferId&#x60; you made.
[**create_storefront_consignment_intake_accept**](StorefrontApi.md#create_storefront_consignment_intake_accept) | **POST** /v1/storefront/consignment/intakes/{id}/accept | Accept a lot into inventory: one item per &#x60;items&#x60; entry (else &#x60;itemCount&#x60; items from the description), for &#x60;consignorId&#x60; or a new consignor from the sender. Items with photos get a Magic List AI draft (&#x60;magicDraft&#x60;, default true); nothing is published.
[**create_storefront_consignment_intake_decline**](StorefrontApi.md#create_storefront_consignment_intake_decline) | **POST** /v1/storefront/consignment/intakes/{id}/decline | Decline a lot, with an optional &#x60;reason&#x60;.
[**create_storefront_consignment_item_resolve**](StorefrontApi.md#create_storefront_consignment_item_resolve) | **POST** /v1/storefront/consignment/items/{id}/resolve | Settle a consigned item (by inventory item id): returned or donated (archives it), bought_out (you buy it at the floor price: their share is owed), reduced or extended (due again in 30 days).
[**create_storefront_highlight**](StorefrontApi.md#create_storefront_highlight) | **POST** /v1/storefront/highlights | Create a highlight: title (up to 24 characters), optional coverUrl, and optional storyIds (your live or archived stories) to save into it. Up to 50 per store.
[**create_storefront_highlight_item**](StorefrontApi.md#create_storefront_highlight_item) | **POST** /v1/storefront/highlights/{id}/items | Save stories into a highlight (appended in the order given). Each is copied, so it stays after the story expires. A story already in the highlight is skipped.
[**create_storefront_profile_suggest_shelve**](StorefrontApi.md#create_storefront_profile_suggest_shelve) | **POST** /v1/storefront/profile/suggest-shelves | Profile shelves proposed from your top tags and categories (not saved).
[**create_storefront_review_import**](StorefrontApi.md#create_storefront_review_import) | **POST** /v1/storefront/reviews/import | Copy new feedback from eBay and Etsy now (or just &#x60;platform&#x60;). Each result says how many were added and updated, or why it did not run (not connected, already running).
[**create_storefront_review_reply**](StorefrontApi.md#create_storefront_review_reply) | **POST** /v1/storefront/reviews/{id}/reply | Reply to a review in public (2-1000 characters). A Crossly buyer is told about your first reply; posting again edits it. A reply to imported feedback shows on Crossly only.
[**create_storefront_review_suggest_reply**](StorefrontApi.md#create_storefront_review_suggest_reply) | **POST** /v1/storefront/reviews/{id}/suggest-reply | Up to three AI drafts of a reply to a review, on your store’s AI routing (scope review-reply). Nothing is posted.
[**create_storefront_section**](StorefrontApi.md#create_storefront_section) | **POST** /v1/storefront/sections | Add a section at the bottom: kind hero | listings | collections | about | policies | social | announcement | faq (default listings), with its config.
[**create_storefront_site_post**](StorefrontApi.md#create_storefront_site_post) | **POST** /v1/storefront/site/posts | Create a Journal post as a draft: {slug?, content?: {title, excerpt, coverImageUrl, tags, seo, sections}}. The slug comes from the title when omitted.
[**create_storefront_site_post_publish**](StorefrontApi.md#create_storefront_site_post_publish) | **POST** /v1/storefront/site/posts/{id}/publish | Publish a Journal post: its draft goes live at /journal/:slug, in the RSS feed and the sitemap.
[**create_storefront_site_post_unpublish**](StorefrontApi.md#create_storefront_site_post_unpublish) | **POST** /v1/storefront/site/posts/{id}/unpublish | Take a Journal post down (its draft is kept).
[**create_storefront_site_preview**](StorefrontApi.md#create_storefront_site_preview) | **POST** /v1/storefront/site/preview | Resolve an unsaved design page like the live site would: every section with its listings and extras (preview: true).
[**create_storefront_site_publish**](StorefrontApi.md#create_storefront_site_publish) | **POST** /v1/storefront/site/publish | Publish the draft: it becomes the live site and a publish version is kept (the last 30 versions are kept).
[**create_storefront_site_resolve**](StorefrontApi.md#create_storefront_site_resolve) | **POST** /v1/storefront/site/resolve | The live listings a ListingSource (manual, tags, category, smart rule or all) selects from your store, and how many match.
[**create_storefront_site_starter**](StorefrontApi.md#create_storefront_site_starter) | **POST** /v1/storefront/site/starter | Replace the draft with a starter site (vintage, sneakers, streetwear, collectibles, boutique, home, minimal, drop, general). The current draft is kept as a version first.
[**create_storefront_site_suggest**](StorefrontApi.md#create_storefront_site_suggest) | **POST** /v1/storefront/site/suggest | Auto-build: website sections proposed from your top tags and categories (not saved).
[**create_storefront_site_version_restore**](StorefrontApi.md#create_storefront_site_version_restore) | **POST** /v1/storefront/site/versions/{id}/restore | Copy a saved version into the draft (the current draft is kept as a version first). Publish to make it live.
[**create_storefront_trade_site_publish**](StorefrontApi.md#create_storefront_trade_site_publish) | **POST** /v1/storefront/trade-site/publish | Publish the trade site draft (a version is kept).
[**create_storefront_trade_site_resolve**](StorefrontApi.md#create_storefront_trade_site_resolve) | **POST** /v1/storefront/trade-site/resolve | The listings a ListingSource selects on your trade site: only items in your active wholesale catalogs (narrowed further by source.catalogIds), and how many match.
[**create_storefront_trade_site_starter**](StorefrontApi.md#create_storefront_trade_site_starter) | **POST** /v1/storefront/trade-site/starter | Replace the trade site draft with a trade starter (trade_classic, trade_line_sheet, trade_brand_house, trade_apply_first). The current draft is kept as a version first.
[**create_storefront_trade_site_suggest**](StorefrontApi.md#create_storefront_trade_site_suggest) | **POST** /v1/storefront/trade-site/suggest | Trade Auto-build: trade site sections proposed from your wholesale catalogs (a spotlight, a rail per catalog, terms, apply banner). Not saved.
[**delete_storefront_highlight**](StorefrontApi.md#delete_storefront_highlight) | **DELETE** /v1/storefront/highlights/{id} | Delete a highlight and its saved stories. The original stories are unaffected.
[**delete_storefront_highlight_item**](StorefrontApi.md#delete_storefront_highlight_item) | **DELETE** /v1/storefront/highlights/{id}/items/{itemId} | Remove one saved story from a highlight.
[**delete_storefront_section**](StorefrontApi.md#delete_storefront_section) | **DELETE** /v1/storefront/sections/{id} | Remove a section. Listings on a removed shelf stay live.
[**delete_storefront_site_post**](StorefrontApi.md#delete_storefront_site_post) | **DELETE** /v1/storefront/site/posts/{id} | Delete a Journal post.
[**get_storefront**](StorefrontApi.md#get_storefront) | **GET** /v1/storefront | Your storefront design: banner, logo, tagline, bio, theme, SEO title and description, social links, and whether it is published.
[**get_storefront_consignment_consignor**](StorefrontApi.md#get_storefront_consignment_consignor) | **GET** /v1/storefront/consignment/consignors/{id} | One consignor: their agreements (newest &#x3D; current), items (active, sold, ended, with share and due date) and payouts.
[**get_storefront_consignment_consignor_statement**](StorefrontApi.md#get_storefront_consignment_consignor_statement) | **GET** /v1/storefront/consignment/consignors/{id}/statement | A consignor’s statement for &#x60;month&#x60; (YYYY-MM): opening owed, the month’s sales (gross and their share), buyouts and payouts, closing owed.
[**get_storefront_consignment_needs_you**](StorefrontApi.md#get_storefront_consignment_needs_you) | **GET** /v1/storefront/consignment/needs-you | What waits on you: intakes to review and consigned items unsold past their agreement’s duration (each with the action the agreement names).
[**get_storefront_consignment_setting**](StorefrontApi.md#get_storefront_consignment_setting) | **GET** /v1/storefront/consignment/settings | Your store’s consignment settings: whether the public Consign with us page takes lots, whether the shop profile shows its block, the intro, and the default terms (consignor split in basis points, floor price, days kept, what happens when unsold).
[**get_storefront_merch**](StorefrontApi.md#get_storefront_merch) | **GET** /v1/storefront/merch | Your store&#39;s live listings by tag, category, condition and brand, with the price range: what product sources can select.
[**get_storefront_profile**](StorefrontApi.md#get_storefront_profile) | **GET** /v1/storefront/profile | Your shop profile (the Crossly Shop page): banner, logo, tagline, bio, accent, announcement, shelves, blocks and All items options.
[**get_storefront_review_summary**](StorefrontApi.md#get_storefront_review_summary) | **GET** /v1/storefront/reviews/summary | The store’s rating across every source (average, count, per source) and, for eBay and Etsy, whether the store can import their feedback, how many reviews were copied and when.
[**get_storefront_shipping**](StorefrontApi.md#get_storefront_shipping) | **GET** /v1/storefront/shipping | Your Crossly shipping policy (domestic and international services, which countries you ship to) and the default ship-from address of the store named by X-Storefront-Id (else your default store).
[**get_storefront_site**](StorefrontApi.md#get_storefront_site) | **GET** /v1/storefront/site | Your store website: the draft design, what is live, when each changed, whether the site is switched on, and its custom domain.
[**get_storefront_site_post**](StorefrontApi.md#get_storefront_site_post) | **GET** /v1/storefront/site/posts/{id} | One Journal post: its draft, what is live, status and dates.
[**get_storefront_trade_site**](StorefrontApi.md#get_storefront_trade_site) | **GET** /v1/storefront/trade-site | Your store&#39;s trade (wholesale) site at /site/:slug/trade: the draft, what is live, whether it is on and its gating (public | prices_private | approved_only).
[**list_storefront_consignment_consignors**](StorefrontApi.md#list_storefront_consignment_consignors) | **GET** /v1/storefront/consignment/consignors | Your consignors with items, sold and owed (cents). Filters: &#x60;q&#x60; (name, email, phone), &#x60;status&#x60; (active | archived | all), &#x60;owed&#x60; (owed | all), &#x60;page&#x60;, &#x60;pageSize&#x60; (≤ 100).
[**list_storefront_consignment_intakes**](StorefrontApi.md#list_storefront_consignment_intakes) | **GET** /v1/storefront/consignment/intakes | Lots sent through your public Consign with us page. &#x60;status&#x60; pending (default) | accepted | declined | all, &#x60;page&#x60;, &#x60;pageSize&#x60;.
[**list_storefront_highlights**](StorefrontApi.md#list_storefront_highlights) | **GET** /v1/storefront/highlights | Your store’s story highlights in display order, each with its saved stories (media, overlays, product tie-in, when posted). Empty highlights included.
[**list_storefront_reviews**](StorefrontApi.md#list_storefront_reviews) | **GET** /v1/storefront/reviews | Your store’s reviews, Crossly and imported (eBay, Etsy), newest first. Filters: &#x60;q&#x60; (text or item), &#x60;source&#x60; (crossly | ebay | etsy | all), &#x60;rating&#x60; (1-5 | all), &#x60;reply&#x60; (needs | replied | all), &#x60;visibility&#x60; (shown | hidden | featured | all), &#x60;sort&#x60; (newest | oldest | lowest | highest), &#x60;page&#x60;, &#x60;pageSize&#x60; (≤ 100).
[**list_storefront_sections**](StorefrontApi.md#list_storefront_sections) | **GET** /v1/storefront/sections | Your storefront sections in display order: kind, title, visible, config, and listing ids for listings shelves.
[**list_storefront_site_posts**](StorefrontApi.md#list_storefront_site_posts) | **GET** /v1/storefront/site/posts | Your website&#39;s Journal posts (drafts and published), newest change first.
[**list_storefront_site_versions**](StorefrontApi.md#list_storefront_site_versions) | **GET** /v1/storefront/site/versions | Saved versions of the website, newest first (publish, restore and template points; up to 30).
[**list_storefront_story_archive**](StorefrontApi.md#list_storefront_story_archive) | **GET** /v1/storefront/stories/archive | Your stories, live and expired, newest first: what can be saved to a highlight. Paginated: pass before &#x3D; meta.nextCursor of the previous page.
[**update_storefront**](StorefrontApi.md#update_storefront) | **PUT** /v1/storefront | Update your storefront design. Omitted fields are unchanged, null clears. published&#x3D;false keeps the design as a draft and buyers see the standard storefront.
[**update_storefront_consignment_consignor**](StorefrontApi.md#update_storefront_consignment_consignor) | **PATCH** /v1/storefront/consignment/consignors/{id} | Change a consignor’s contact, payout method, notes or default split, or archive them (&#x60;archived: true&#x60;).
[**update_storefront_consignment_setting**](StorefrontApi.md#update_storefront_consignment_setting) | **PATCH** /v1/storefront/consignment/settings | Change the consignment settings: &#x60;accepting&#x60;, &#x60;showOnProfile&#x60;, &#x60;intro&#x60;, &#x60;terms&#x60; { splitBps, minPriceCents, durationDays, unsoldAction }.
[**update_storefront_highlight**](StorefrontApi.md#update_storefront_highlight) | **PATCH** /v1/storefront/highlights/{id} | Rename a highlight or change its cover (coverUrl null &#x3D; use the first story).
[**update_storefront_highlight_item_order**](StorefrontApi.md#update_storefront_highlight_item_order) | **PUT** /v1/storefront/highlights/{id}/items/order | Set the order of a highlight’s saved stories: every item id, first to last.
[**update_storefront_highlight_order**](StorefrontApi.md#update_storefront_highlight_order) | **PUT** /v1/storefront/highlights/order | Set the highlight order in one call: every highlight id, first to last.
[**update_storefront_profile**](StorefrontApi.md#update_storefront_profile) | **PUT** /v1/storefront/profile | Replace your shop profile (a complete ShopProfile). Saved straight away.
[**update_storefront_review**](StorefrontApi.md#update_storefront_review) | **PATCH** /v1/storefront/reviews/{id} | Take a review off your showcase (&#x60;hidden&#x60;) or pin it to its front (&#x60;featured&#x60;). Hiding never removes a review from your public list or your rating.
[**update_storefront_section**](StorefrontApi.md#update_storefront_section) | **PATCH** /v1/storefront/sections/{id} | Rename, show/hide, refill (listings shelves) or reconfigure a section.
[**update_storefront_section_reorder**](StorefrontApi.md#update_storefront_section_reorder) | **PUT** /v1/storefront/sections/reorder | Set the section order in one atomic call: every section id, top to bottom.
[**update_storefront_shipping**](StorefrontApi.md#update_storefront_shipping) | **PUT** /v1/storefront/shipping | Set your shipping policy (international.enabled, shipsTo worldwide or ISO codes, excludes) and/or the default ship-from address of the store named by X-Storefront-Id, else your default store (any country; 422 for a sanctioned origin).
[**update_storefront_site_draft**](StorefrontApi.md#update_storefront_site_draft) | **PUT** /v1/storefront/site/draft | Save the website draft (a complete SiteDesign). Validated strictly (a bad field is a 400 naming its path) and sanitized; buyers see nothing until you publish.
[**update_storefront_site_enabled**](StorefrontApi.md#update_storefront_site_enabled) | **PUT** /v1/storefront/site/enabled | Switch the website on or off. On requires a publish first; off makes /site/:slug 404 and the custom domain show the shop profile.
[**update_storefront_site_post**](StorefrontApi.md#update_storefront_site_post) | **PUT** /v1/storefront/site/posts/{id} | Save a Journal post&#39;s draft (complete content) and/or change its slug. Validated strictly and sanitized; buyers see nothing until you publish.
[**update_storefront_trade_site_draft**](StorefrontApi.md#update_storefront_trade_site_draft) | **PUT** /v1/storefront/trade-site/draft | Save the trade site draft (a complete SiteDesign; trade sections included). Validated strictly and sanitized.
[**update_storefront_trade_site_enabled**](StorefrontApi.md#update_storefront_trade_site_enabled) | **PUT** /v1/storefront/trade-site/enabled | Switch the trade site on (needs a publish first) or off.
[**update_storefront_trade_site_gating**](StorefrontApi.md#update_storefront_trade_site_gating) | **PUT** /v1/storefront/trade-site/gating | Who sees the trade site: public (everyone, with prices), prices_private (everyone, prices for approved buyers) or approved_only (approved buyers; others get the apply page).


# **create_storefront_consignment_consignor**
> CreateStorefrontConsignmentConsignorResponse create_storefront_consignment_consignor()

Add a consignor and their first agreement (the store’s default terms unless `agreement` is sent). A Stripe Connect payout method needs their `stripeAccountId`.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.storefront.create_storefront_consignment_consignor_request import CreateStorefrontConsignmentConsignorRequest
from crossly.model.storefront.create_storefront_consignment_consignor_response import CreateStorefrontConsignmentConsignorResponse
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
    api_instance = storefront_api.StorefrontApi(api_client)
    create_storefront_consignment_consignor_request = CreateStorefrontConsignmentConsignorRequest(
        name="name_example",
        email="email_example",
        phone="phone_example",
        payout_method="manual",
        stripe_account_id="stripe_account_id_example",
        notes="notes_example",
        agreement=CreateStorefrontConsignmentConsignorAgreementRequest(
            terms=CreateStorefrontConsignmentConsignorAgreementRequestTerms(
                split_bps=3.14,
                min_price_cents=3.14,
                duration_days=3.14,
                unsold_action="reduce",
            ),
            signature_name="signature_name_example",
            signed=True,
        ),
    ) # CreateStorefrontConsignmentConsignorRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Add a consignor and their first agreement (the store’s default terms unless `agreement` is sent). A Stripe Connect payout method needs their `stripeAccountId`.
        api_response = api_instance.create_storefront_consignment_consignor(create_storefront_consignment_consignor_request=create_storefront_consignment_consignor_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->create_storefront_consignment_consignor: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_storefront_consignment_consignor_request** | **CreateStorefrontConsignmentConsignorRequest**|  | [optional]

### Return type

**CreateStorefrontConsignmentConsignorResponse**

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

# **create_storefront_consignment_consignor_agreement**
> CreateStorefrontConsignmentConsignorAgreementResponse create_storefront_consignment_consignor_agreement(id)

A new agreement for a consignor (new terms, or their signature: `signed` + `signatureName`). Items taken in from now on use it; items already in keep the split they came in on.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.storefront.create_storefront_consignment_consignor_agreement_response import CreateStorefrontConsignmentConsignorAgreementResponse
from crossly.model.storefront.create_storefront_consignment_consignor_agreement_request import CreateStorefrontConsignmentConsignorAgreementRequest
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
    api_instance = storefront_api.StorefrontApi(api_client)
    id = "id_example" # str | 
    create_storefront_consignment_consignor_agreement_request = CreateStorefrontConsignmentConsignorAgreementRequest(
        terms=CreateStorefrontConsignmentConsignorAgreementRequestTerms(
            split_bps=3.14,
            min_price_cents=3.14,
            duration_days=3.14,
            unsold_action="reduce",
        ),
        signature_name="signature_name_example",
        signed=True,
    ) # CreateStorefrontConsignmentConsignorAgreementRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # A new agreement for a consignor (new terms, or their signature: `signed` + `signatureName`). Items taken in from now on use it; items already in keep the split they came in on.
        api_response = api_instance.create_storefront_consignment_consignor_agreement(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->create_storefront_consignment_consignor_agreement: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # A new agreement for a consignor (new terms, or their signature: `signed` + `signatureName`). Items taken in from now on use it; items already in keep the split they came in on.
        api_response = api_instance.create_storefront_consignment_consignor_agreement(id, create_storefront_consignment_consignor_agreement_request=create_storefront_consignment_consignor_agreement_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->create_storefront_consignment_consignor_agreement: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_storefront_consignment_consignor_agreement_request** | **CreateStorefrontConsignmentConsignorAgreementRequest**|  | [optional]

### Return type

**CreateStorefrontConsignmentConsignorAgreementResponse**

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

# **create_storefront_consignment_consignor_item**
> DeleteLiveClipResponse create_storefront_consignment_consignor_item(id)

Make one of your inventory items this consignor’s, on their current agreement (its sales then book their share as cost of goods).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.common.error import Error
from crossly.model.live.delete_live_clip_response import DeleteLiveClipResponse
from crossly.model.vault.list_vault_market_supply_declared_values_item import ListVaultMarketSupplyDeclaredValuesItem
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
    api_instance = storefront_api.StorefrontApi(api_client)
    id = "id_example" # str | 
    list_vault_market_supply_declared_values_item = ListVaultMarketSupplyDeclaredValuesItem(
        inventory_item_id="inventory_item_id_example",
    ) # ListVaultMarketSupplyDeclaredValuesItem |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Make one of your inventory items this consignor’s, on their current agreement (its sales then book their share as cost of goods).
        api_response = api_instance.create_storefront_consignment_consignor_item(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->create_storefront_consignment_consignor_item: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Make one of your inventory items this consignor’s, on their current agreement (its sales then book their share as cost of goods).
        api_response = api_instance.create_storefront_consignment_consignor_item(id, list_vault_market_supply_declared_values_item=list_vault_market_supply_declared_values_item)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->create_storefront_consignment_consignor_item: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **list_vault_market_supply_declared_values_item** | **ListVaultMarketSupplyDeclaredValuesItem**|  | [optional]

### Return type

**DeleteLiveClipResponse**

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

# **create_storefront_consignment_consignor_payout**
> CreateStorefrontConsignmentConsignorPayoutResponse create_storefront_consignment_consignor_payout(id)

Mark money paid to a consignor (`amountCents`, at most what is owed). `method` manual (default) or stripe_connect_transfer with the `stripeTransferId` you made.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.storefront.create_storefront_consignment_consignor_payout_response import CreateStorefrontConsignmentConsignorPayoutResponse
from crossly.model.common.error import Error
from crossly.model.storefront.create_storefront_consignment_consignor_payout_request import CreateStorefrontConsignmentConsignorPayoutRequest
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
    api_instance = storefront_api.StorefrontApi(api_client)
    id = "id_example" # str | 
    create_storefront_consignment_consignor_payout_request = CreateStorefrontConsignmentConsignorPayoutRequest(
        amount_cents=3.14,
        method="manual",
        stripe_transfer_id="stripe_transfer_id_example",
        note="note_example",
        paid_at="paid_at_example",
    ) # CreateStorefrontConsignmentConsignorPayoutRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Mark money paid to a consignor (`amountCents`, at most what is owed). `method` manual (default) or stripe_connect_transfer with the `stripeTransferId` you made.
        api_response = api_instance.create_storefront_consignment_consignor_payout(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->create_storefront_consignment_consignor_payout: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Mark money paid to a consignor (`amountCents`, at most what is owed). `method` manual (default) or stripe_connect_transfer with the `stripeTransferId` you made.
        api_response = api_instance.create_storefront_consignment_consignor_payout(id, create_storefront_consignment_consignor_payout_request=create_storefront_consignment_consignor_payout_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->create_storefront_consignment_consignor_payout: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_storefront_consignment_consignor_payout_request** | **CreateStorefrontConsignmentConsignorPayoutRequest**|  | [optional]

### Return type

**CreateStorefrontConsignmentConsignorPayoutResponse**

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

# **create_storefront_consignment_intake_accept**
> CreateStorefrontConsignmentIntakeAcceptResponse create_storefront_consignment_intake_accept(id)

Accept a lot into inventory: one item per `items` entry (else `itemCount` items from the description), for `consignorId` or a new consignor from the sender. Items with photos get a Magic List AI draft (`magicDraft`, default true); nothing is published.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.storefront.create_storefront_consignment_intake_accept_response import CreateStorefrontConsignmentIntakeAcceptResponse
from crossly.model.storefront.create_storefront_consignment_intake_accept_request import CreateStorefrontConsignmentIntakeAcceptRequest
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
    api_instance = storefront_api.StorefrontApi(api_client)
    id = "id_example" # str | 
    create_storefront_consignment_intake_accept_request = CreateStorefrontConsignmentIntakeAcceptRequest(
        consignor_id="consignor_id_example",
        items=[
            CreateStorefrontConsignmentIntakeAcceptRequestItems(
                title="title_example",
                photos=[
                    "photos_example",
                ],
            ),
        ],
        magic_draft=True,
    ) # CreateStorefrontConsignmentIntakeAcceptRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Accept a lot into inventory: one item per `items` entry (else `itemCount` items from the description), for `consignorId` or a new consignor from the sender. Items with photos get a Magic List AI draft (`magicDraft`, default true); nothing is published.
        api_response = api_instance.create_storefront_consignment_intake_accept(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->create_storefront_consignment_intake_accept: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Accept a lot into inventory: one item per `items` entry (else `itemCount` items from the description), for `consignorId` or a new consignor from the sender. Items with photos get a Magic List AI draft (`magicDraft`, default true); nothing is published.
        api_response = api_instance.create_storefront_consignment_intake_accept(id, create_storefront_consignment_intake_accept_request=create_storefront_consignment_intake_accept_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->create_storefront_consignment_intake_accept: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_storefront_consignment_intake_accept_request** | **CreateStorefrontConsignmentIntakeAcceptRequest**|  | [optional]

### Return type

**CreateStorefrontConsignmentIntakeAcceptResponse**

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

# **create_storefront_consignment_intake_decline**
> CreateStorefrontConsignmentIntakeDeclineResponse create_storefront_consignment_intake_decline(id)

Decline a lot, with an optional `reason`.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.storefront.create_storefront_consignment_intake_decline_request import CreateStorefrontConsignmentIntakeDeclineRequest
from crossly.model.common.error import Error
from crossly.model.storefront.create_storefront_consignment_intake_decline_response import CreateStorefrontConsignmentIntakeDeclineResponse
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
    api_instance = storefront_api.StorefrontApi(api_client)
    id = "id_example" # str | 
    create_storefront_consignment_intake_decline_request = CreateStorefrontConsignmentIntakeDeclineRequest(
        reason="reason_example",
    ) # CreateStorefrontConsignmentIntakeDeclineRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Decline a lot, with an optional `reason`.
        api_response = api_instance.create_storefront_consignment_intake_decline(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->create_storefront_consignment_intake_decline: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Decline a lot, with an optional `reason`.
        api_response = api_instance.create_storefront_consignment_intake_decline(id, create_storefront_consignment_intake_decline_request=create_storefront_consignment_intake_decline_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->create_storefront_consignment_intake_decline: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_storefront_consignment_intake_decline_request** | **CreateStorefrontConsignmentIntakeDeclineRequest**|  | [optional]

### Return type

**CreateStorefrontConsignmentIntakeDeclineResponse**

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

# **create_storefront_consignment_item_resolve**
> CreateStorefrontConsignmentItemResolveResponse create_storefront_consignment_item_resolve(id)

Settle a consigned item (by inventory item id): returned or donated (archives it), bought_out (you buy it at the floor price: their share is owed), reduced or extended (due again in 30 days).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.storefront.create_storefront_consignment_item_resolve_response import CreateStorefrontConsignmentItemResolveResponse
from crossly.model.storefront.create_storefront_consignment_item_resolve_request import CreateStorefrontConsignmentItemResolveRequest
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
    api_instance = storefront_api.StorefrontApi(api_client)
    id = "id_example" # str | 
    create_storefront_consignment_item_resolve_request = CreateStorefrontConsignmentItemResolveRequest(
        resolution="returned",
    ) # CreateStorefrontConsignmentItemResolveRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Settle a consigned item (by inventory item id): returned or donated (archives it), bought_out (you buy it at the floor price: their share is owed), reduced or extended (due again in 30 days).
        api_response = api_instance.create_storefront_consignment_item_resolve(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->create_storefront_consignment_item_resolve: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Settle a consigned item (by inventory item id): returned or donated (archives it), bought_out (you buy it at the floor price: their share is owed), reduced or extended (due again in 30 days).
        api_response = api_instance.create_storefront_consignment_item_resolve(id, create_storefront_consignment_item_resolve_request=create_storefront_consignment_item_resolve_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->create_storefront_consignment_item_resolve: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_storefront_consignment_item_resolve_request** | **CreateStorefrontConsignmentItemResolveRequest**|  | [optional]

### Return type

**CreateStorefrontConsignmentItemResolveResponse**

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

# **create_storefront_highlight**
> CreateStorefrontHighlightResponse create_storefront_highlight()

Create a highlight: title (up to 24 characters), optional coverUrl, and optional storyIds (your live or archived stories) to save into it. Up to 50 per store.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.storefront.create_storefront_highlight_response import CreateStorefrontHighlightResponse
from crossly.model.common.error import Error
from crossly.model.storefront.create_storefront_highlight_request import CreateStorefrontHighlightRequest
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
    api_instance = storefront_api.StorefrontApi(api_client)
    create_storefront_highlight_request = CreateStorefrontHighlightRequest(
        title="title_example",
        cover_url="cover_url_example",
        story_ids=[
            "story_ids_example",
        ],
    ) # CreateStorefrontHighlightRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Create a highlight: title (up to 24 characters), optional coverUrl, and optional storyIds (your live or archived stories) to save into it. Up to 50 per store.
        api_response = api_instance.create_storefront_highlight(create_storefront_highlight_request=create_storefront_highlight_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->create_storefront_highlight: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_storefront_highlight_request** | **CreateStorefrontHighlightRequest**|  | [optional]

### Return type

**CreateStorefrontHighlightResponse**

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

# **create_storefront_highlight_item**
> StorefrontHighlightResponse create_storefront_highlight_item(id)

Save stories into a highlight (appended in the order given). Each is copied, so it stays after the story expires. A story already in the highlight is skipped.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.common.storefront_highlight_response import StorefrontHighlightResponse
from crossly.model.common.error import Error
from crossly.model.storefront.create_storefront_highlight_item_request import CreateStorefrontHighlightItemRequest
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
    api_instance = storefront_api.StorefrontApi(api_client)
    id = "id_example" # str | 
    create_storefront_highlight_item_request = CreateStorefrontHighlightItemRequest(
        story_ids=[
            "story_ids_example",
        ],
    ) # CreateStorefrontHighlightItemRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Save stories into a highlight (appended in the order given). Each is copied, so it stays after the story expires. A story already in the highlight is skipped.
        api_response = api_instance.create_storefront_highlight_item(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->create_storefront_highlight_item: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Save stories into a highlight (appended in the order given). Each is copied, so it stays after the story expires. A story already in the highlight is skipped.
        api_response = api_instance.create_storefront_highlight_item(id, create_storefront_highlight_item_request=create_storefront_highlight_item_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->create_storefront_highlight_item: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_storefront_highlight_item_request** | **CreateStorefrontHighlightItemRequest**|  | [optional]

### Return type

**StorefrontHighlightResponse**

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

# **create_storefront_profile_suggest_shelve**
> CreateStorefrontProfileSuggestShelveResponse create_storefront_profile_suggest_shelve()

Profile shelves proposed from your top tags and categories (not saved).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.storefront.create_storefront_profile_suggest_shelve_response import CreateStorefrontProfileSuggestShelveResponse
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
    api_instance = storefront_api.StorefrontApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Profile shelves proposed from your top tags and categories (not saved).
        api_response = api_instance.create_storefront_profile_suggest_shelve()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->create_storefront_profile_suggest_shelve: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**CreateStorefrontProfileSuggestShelveResponse**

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

# **create_storefront_review_import**
> CreateStorefrontReviewImportResponse create_storefront_review_import()

Copy new feedback from eBay and Etsy now (or just `platform`). Each result says how many were added and updated, or why it did not run (not connected, already running).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.storefront.create_storefront_review_import_response import CreateStorefrontReviewImportResponse
from crossly.model.common.error import Error
from crossly.model.storefront.create_storefront_review_import_request import CreateStorefrontReviewImportRequest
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
    api_instance = storefront_api.StorefrontApi(api_client)
    create_storefront_review_import_request = CreateStorefrontReviewImportRequest(
        platform="ebay",
    ) # CreateStorefrontReviewImportRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Copy new feedback from eBay and Etsy now (or just `platform`). Each result says how many were added and updated, or why it did not run (not connected, already running).
        api_response = api_instance.create_storefront_review_import(create_storefront_review_import_request=create_storefront_review_import_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->create_storefront_review_import: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_storefront_review_import_request** | **CreateStorefrontReviewImportRequest**|  | [optional]

### Return type

**CreateStorefrontReviewImportResponse**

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

# **create_storefront_review_reply**
> UpdateStorefrontReviewResponse create_storefront_review_reply(id)

Reply to a review in public (2-1000 characters). A Crossly buyer is told about your first reply; posting again edits it. A reply to imported feedback shows on Crossly only.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.common.error import Error
from crossly.model.storefront.update_storefront_review_response import UpdateStorefrontReviewResponse
from crossly.model.common.body_request import BodyRequest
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
    api_instance = storefront_api.StorefrontApi(api_client)
    id = "id_example" # str | 
    body_request = BodyRequest(
        body="body_example",
    ) # BodyRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Reply to a review in public (2-1000 characters). A Crossly buyer is told about your first reply; posting again edits it. A reply to imported feedback shows on Crossly only.
        api_response = api_instance.create_storefront_review_reply(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->create_storefront_review_reply: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Reply to a review in public (2-1000 characters). A Crossly buyer is told about your first reply; posting again edits it. A reply to imported feedback shows on Crossly only.
        api_response = api_instance.create_storefront_review_reply(id, body_request=body_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->create_storefront_review_reply: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **body_request** | **BodyRequest**|  | [optional]

### Return type

**UpdateStorefrontReviewResponse**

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

# **create_storefront_review_suggest_reply**
> CreateStorefrontReviewSuggestReplyResponse create_storefront_review_suggest_reply(id)

Up to three AI drafts of a reply to a review, on your store’s AI routing (scope review-reply). Nothing is posted.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.storefront.create_storefront_review_suggest_reply_request import CreateStorefrontReviewSuggestReplyRequest
from crossly.model.common.error import Error
from crossly.model.storefront.create_storefront_review_suggest_reply_response import CreateStorefrontReviewSuggestReplyResponse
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
    api_instance = storefront_api.StorefrontApi(api_client)
    id = "id_example" # str | 
    create_storefront_review_suggest_reply_request = CreateStorefrontReviewSuggestReplyRequest(
        tone="minimal",
    ) # CreateStorefrontReviewSuggestReplyRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Up to three AI drafts of a reply to a review, on your store’s AI routing (scope review-reply). Nothing is posted.
        api_response = api_instance.create_storefront_review_suggest_reply(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->create_storefront_review_suggest_reply: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Up to three AI drafts of a reply to a review, on your store’s AI routing (scope review-reply). Nothing is posted.
        api_response = api_instance.create_storefront_review_suggest_reply(id, create_storefront_review_suggest_reply_request=create_storefront_review_suggest_reply_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->create_storefront_review_suggest_reply: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_storefront_review_suggest_reply_request** | **CreateStorefrontReviewSuggestReplyRequest**|  | [optional]

### Return type

**CreateStorefrontReviewSuggestReplyResponse**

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

# **create_storefront_section**
> StorefrontSectionResponse create_storefront_section()

Add a section at the bottom: kind hero | listings | collections | about | policies | social | announcement | faq (default listings), with its config.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.storefront.create_storefront_section_request import CreateStorefrontSectionRequest
from crossly.model.common.error import Error
from crossly.model.common.storefront_section_response import StorefrontSectionResponse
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
    api_instance = storefront_api.StorefrontApi(api_client)
    create_storefront_section_request = CreateStorefrontSectionRequest(
        kind="listings",
        title="title_example",
        listing_ids=[
            "listing_ids_example",
        ],
        config={
            "key": None,
        },
        visible=True,
    ) # CreateStorefrontSectionRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Add a section at the bottom: kind hero | listings | collections | about | policies | social | announcement | faq (default listings), with its config.
        api_response = api_instance.create_storefront_section(create_storefront_section_request=create_storefront_section_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->create_storefront_section: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_storefront_section_request** | **CreateStorefrontSectionRequest**|  | [optional]

### Return type

**StorefrontSectionResponse**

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

# **create_storefront_site_post**
> StorefrontSitePostResponse create_storefront_site_post()

Create a Journal post as a draft: {slug?, content?: {title, excerpt, coverImageUrl, tags, seo, sections}}. The slug comes from the title when omitted.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.storefront.create_storefront_site_post_request import CreateStorefrontSitePostRequest
from crossly.model.common.storefront_site_post_response import StorefrontSitePostResponse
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
    api_instance = storefront_api.StorefrontApi(api_client)
    create_storefront_site_post_request = CreateStorefrontSitePostRequest(
        slug="slug_example",
        content=None,
    ) # CreateStorefrontSitePostRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Create a Journal post as a draft: {slug?, content?: {title, excerpt, coverImageUrl, tags, seo, sections}}. The slug comes from the title when omitted.
        api_response = api_instance.create_storefront_site_post(create_storefront_site_post_request=create_storefront_site_post_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->create_storefront_site_post: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_storefront_site_post_request** | **CreateStorefrontSitePostRequest**|  | [optional]

### Return type

**StorefrontSitePostResponse**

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

# **create_storefront_site_post_publish**
> StorefrontSitePostResponse create_storefront_site_post_publish(id)

Publish a Journal post: its draft goes live at /journal/:slug, in the RSS feed and the sitemap.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.common.storefront_site_post_response import StorefrontSitePostResponse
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
    api_instance = storefront_api.StorefrontApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Publish a Journal post: its draft goes live at /journal/:slug, in the RSS feed and the sitemap.
        api_response = api_instance.create_storefront_site_post_publish(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->create_storefront_site_post_publish: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**StorefrontSitePostResponse**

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

# **create_storefront_site_post_unpublish**
> StorefrontSitePostResponse create_storefront_site_post_unpublish(id)

Take a Journal post down (its draft is kept).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.common.storefront_site_post_response import StorefrontSitePostResponse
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
    api_instance = storefront_api.StorefrontApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Take a Journal post down (its draft is kept).
        api_response = api_instance.create_storefront_site_post_unpublish(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->create_storefront_site_post_unpublish: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**StorefrontSitePostResponse**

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

# **create_storefront_site_preview**
> CreateStorefrontSitePreviewResponse create_storefront_site_preview()

Resolve an unsaved design page like the live site would: every section with its listings and extras (preview: true).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.storefront.create_storefront_site_preview_response import CreateStorefrontSitePreviewResponse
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
    api_instance = storefront_api.StorefrontApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Resolve an unsaved design page like the live site would: every section with its listings and extras (preview: true).
        api_response = api_instance.create_storefront_site_preview()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->create_storefront_site_preview: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**CreateStorefrontSitePreviewResponse**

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

# **create_storefront_site_publish**
> StorefrontResponse2 create_storefront_site_publish()

Publish the draft: it becomes the live site and a publish version is kept (the last 30 versions are kept).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.common.storefront_response2 import StorefrontResponse2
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
    api_instance = storefront_api.StorefrontApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Publish the draft: it becomes the live site and a publish version is kept (the last 30 versions are kept).
        api_response = api_instance.create_storefront_site_publish()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->create_storefront_site_publish: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**StorefrontResponse2**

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

# **create_storefront_site_resolve**
> CreateStorefrontSiteResolveResponse create_storefront_site_resolve()

The live listings a ListingSource (manual, tags, category, smart rule or all) selects from your store, and how many match.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.common.error import Error
from crossly.model.storefront.create_storefront_site_resolve_response import CreateStorefrontSiteResolveResponse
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
    api_instance = storefront_api.StorefrontApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # The live listings a ListingSource (manual, tags, category, smart rule or all) selects from your store, and how many match.
        api_response = api_instance.create_storefront_site_resolve()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->create_storefront_site_resolve: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**CreateStorefrontSiteResolveResponse**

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

# **create_storefront_site_starter**
> StorefrontResponse2 create_storefront_site_starter()

Replace the draft with a starter site (vintage, sneakers, streetwear, collectibles, boutique, home, minimal, drop, general). The current draft is kept as a version first.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.common.storefront_response2 import StorefrontResponse2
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
    api_instance = storefront_api.StorefrontApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Replace the draft with a starter site (vintage, sneakers, streetwear, collectibles, boutique, home, minimal, drop, general). The current draft is kept as a version first.
        api_response = api_instance.create_storefront_site_starter()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->create_storefront_site_starter: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**StorefrontResponse2**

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

# **create_storefront_site_suggest**
> CreateStorefrontSiteSuggestResponse create_storefront_site_suggest()

Auto-build: website sections proposed from your top tags and categories (not saved).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.common.error import Error
from crossly.model.storefront.create_storefront_site_suggest_response import CreateStorefrontSiteSuggestResponse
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
    api_instance = storefront_api.StorefrontApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Auto-build: website sections proposed from your top tags and categories (not saved).
        api_response = api_instance.create_storefront_site_suggest()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->create_storefront_site_suggest: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**CreateStorefrontSiteSuggestResponse**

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

# **create_storefront_site_version_restore**
> StorefrontResponse3 create_storefront_site_version_restore(id)

Copy a saved version into the draft (the current draft is kept as a version first). Publish to make it live.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.common.storefront_response3 import StorefrontResponse3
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
    api_instance = storefront_api.StorefrontApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Copy a saved version into the draft (the current draft is kept as a version first). Publish to make it live.
        api_response = api_instance.create_storefront_site_version_restore(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->create_storefront_site_version_restore: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**StorefrontResponse3**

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

# **create_storefront_trade_site_publish**
> StorefrontResponse2 create_storefront_trade_site_publish()

Publish the trade site draft (a version is kept).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.common.storefront_response2 import StorefrontResponse2
from crossly.model.common.error import Error
from crossly.model.storefront.create_storefront_trade_site_publish_request import CreateStorefrontTradeSitePublishRequest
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
    api_instance = storefront_api.StorefrontApi(api_client)
    create_storefront_trade_site_publish_request = CreateStorefrontTradeSitePublishRequest(
        label="label_example",
    ) # CreateStorefrontTradeSitePublishRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Publish the trade site draft (a version is kept).
        api_response = api_instance.create_storefront_trade_site_publish(create_storefront_trade_site_publish_request=create_storefront_trade_site_publish_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->create_storefront_trade_site_publish: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_storefront_trade_site_publish_request** | **CreateStorefrontTradeSitePublishRequest**|  | [optional]

### Return type

**StorefrontResponse2**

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

# **create_storefront_trade_site_resolve**
> CreateStorefrontSiteResolveResponse create_storefront_trade_site_resolve()

The listings a ListingSource selects on your trade site: only items in your active wholesale catalogs (narrowed further by source.catalogIds), and how many match.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.storefront.create_storefront_trade_site_resolve_request import CreateStorefrontTradeSiteResolveRequest
from crossly.model.common.error import Error
from crossly.model.storefront.create_storefront_site_resolve_response import CreateStorefrontSiteResolveResponse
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
    api_instance = storefront_api.StorefrontApi(api_client)
    create_storefront_trade_site_resolve_request = CreateStorefrontTradeSiteResolveRequest(
        source=None,
    ) # CreateStorefrontTradeSiteResolveRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # The listings a ListingSource selects on your trade site: only items in your active wholesale catalogs (narrowed further by source.catalogIds), and how many match.
        api_response = api_instance.create_storefront_trade_site_resolve(create_storefront_trade_site_resolve_request=create_storefront_trade_site_resolve_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->create_storefront_trade_site_resolve: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_storefront_trade_site_resolve_request** | **CreateStorefrontTradeSiteResolveRequest**|  | [optional]

### Return type

**CreateStorefrontSiteResolveResponse**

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

# **create_storefront_trade_site_starter**
> StorefrontResponse2 create_storefront_trade_site_starter()

Replace the trade site draft with a trade starter (trade_classic, trade_line_sheet, trade_brand_house, trade_apply_first). The current draft is kept as a version first.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.common.storefront_response2 import StorefrontResponse2
from crossly.model.common.error import Error
from crossly.model.storefront.create_storefront_trade_site_starter_request import CreateStorefrontTradeSiteStarterRequest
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
    api_instance = storefront_api.StorefrontApi(api_client)
    create_storefront_trade_site_starter_request = CreateStorefrontTradeSiteStarterRequest(
        starter_id="trade_classic",
    ) # CreateStorefrontTradeSiteStarterRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Replace the trade site draft with a trade starter (trade_classic, trade_line_sheet, trade_brand_house, trade_apply_first). The current draft is kept as a version first.
        api_response = api_instance.create_storefront_trade_site_starter(create_storefront_trade_site_starter_request=create_storefront_trade_site_starter_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->create_storefront_trade_site_starter: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_storefront_trade_site_starter_request** | **CreateStorefrontTradeSiteStarterRequest**|  | [optional]

### Return type

**StorefrontResponse2**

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

# **create_storefront_trade_site_suggest**
> CreateStorefrontSiteSuggestResponse create_storefront_trade_site_suggest()

Trade Auto-build: trade site sections proposed from your wholesale catalogs (a spotlight, a rail per catalog, terms, apply banner). Not saved.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.common.error import Error
from crossly.model.storefront.create_storefront_site_suggest_response import CreateStorefrontSiteSuggestResponse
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
    api_instance = storefront_api.StorefrontApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Trade Auto-build: trade site sections proposed from your wholesale catalogs (a spotlight, a rail per catalog, terms, apply banner). Not saved.
        api_response = api_instance.create_storefront_trade_site_suggest()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->create_storefront_trade_site_suggest: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**CreateStorefrontSiteSuggestResponse**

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

# **delete_storefront_highlight**
> DeleteStoryResponse delete_storefront_highlight(id)

Delete a highlight and its saved stories. The original stories are unaffected.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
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
    api_instance = storefront_api.StorefrontApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Delete a highlight and its saved stories. The original stories are unaffected.
        api_response = api_instance.delete_storefront_highlight(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->delete_storefront_highlight: %s\n" % e)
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

# **delete_storefront_highlight_item**
> StorefrontHighlightResponse delete_storefront_highlight_item(id, item_id)

Remove one saved story from a highlight.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.common.storefront_highlight_response import StorefrontHighlightResponse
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
    api_instance = storefront_api.StorefrontApi(api_client)
    id = "id_example" # str | 
    item_id = "itemId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Remove one saved story from a highlight.
        api_response = api_instance.delete_storefront_highlight_item(id, item_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->delete_storefront_highlight_item: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **item_id** | **str**|  |

### Return type

**StorefrontHighlightResponse**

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

# **delete_storefront_section**
> DeleteLiveClipResponse delete_storefront_section(id)

Remove a section. Listings on a removed shelf stay live.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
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
    api_instance = storefront_api.StorefrontApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Remove a section. Listings on a removed shelf stay live.
        api_response = api_instance.delete_storefront_section(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->delete_storefront_section: %s\n" % e)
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

# **delete_storefront_site_post**
> DeleteLiveClipResponse delete_storefront_site_post(id)

Delete a Journal post.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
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
    api_instance = storefront_api.StorefrontApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Delete a Journal post.
        api_response = api_instance.delete_storefront_site_post(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->delete_storefront_site_post: %s\n" % e)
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

# **get_storefront**
> GetStorefrontResponse get_storefront()

Your storefront design: banner, logo, tagline, bio, theme, SEO title and description, social links, and whether it is published.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.storefront.get_storefront_response import GetStorefrontResponse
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
    api_instance = storefront_api.StorefrontApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your storefront design: banner, logo, tagline, bio, theme, SEO title and description, social links, and whether it is published.
        api_response = api_instance.get_storefront()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->get_storefront: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetStorefrontResponse**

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

# **get_storefront_consignment_consignor**
> GetStorefrontConsignmentConsignorResponse get_storefront_consignment_consignor(id)

One consignor: their agreements (newest = current), items (active, sold, ended, with share and due date) and payouts.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.common.error import Error
from crossly.model.storefront.get_storefront_consignment_consignor_response import GetStorefrontConsignmentConsignorResponse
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
    api_instance = storefront_api.StorefrontApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # One consignor: their agreements (newest = current), items (active, sold, ended, with share and due date) and payouts.
        api_response = api_instance.get_storefront_consignment_consignor(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->get_storefront_consignment_consignor: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetStorefrontConsignmentConsignorResponse**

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

# **get_storefront_consignment_consignor_statement**
> GetStorefrontConsignmentConsignorStatementResponse get_storefront_consignment_consignor_statement(id, month)

A consignor’s statement for `month` (YYYY-MM): opening owed, the month’s sales (gross and their share), buyouts and payouts, closing owed.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.common.error import Error
from crossly.model.storefront.get_storefront_consignment_consignor_statement_response import GetStorefrontConsignmentConsignorStatementResponse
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
    api_instance = storefront_api.StorefrontApi(api_client)
    id = "id_example" # str | 
    month = "month_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # A consignor’s statement for `month` (YYYY-MM): opening owed, the month’s sales (gross and their share), buyouts and payouts, closing owed.
        api_response = api_instance.get_storefront_consignment_consignor_statement(id, month)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->get_storefront_consignment_consignor_statement: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **month** | **str**|  |

### Return type

**GetStorefrontConsignmentConsignorStatementResponse**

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

# **get_storefront_consignment_needs_you**
> GetStorefrontConsignmentNeedsYouResponse get_storefront_consignment_needs_you()

What waits on you: intakes to review and consigned items unsold past their agreement’s duration (each with the action the agreement names).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.storefront.get_storefront_consignment_needs_you_response import GetStorefrontConsignmentNeedsYouResponse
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
    api_instance = storefront_api.StorefrontApi(api_client)
    limit = 3.14 # float |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # What waits on you: intakes to review and consigned items unsold past their agreement’s duration (each with the action the agreement names).
        api_response = api_instance.get_storefront_consignment_needs_you(limit=limit)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->get_storefront_consignment_needs_you: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **limit** | **float**|  | [optional]

### Return type

**GetStorefrontConsignmentNeedsYouResponse**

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

# **get_storefront_consignment_setting**
> GetStorefrontConsignmentSettingResponse get_storefront_consignment_setting()

Your store’s consignment settings: whether the public Consign with us page takes lots, whether the shop profile shows its block, the intro, and the default terms (consignor split in basis points, floor price, days kept, what happens when unsold).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.common.error import Error
from crossly.model.storefront.get_storefront_consignment_setting_response import GetStorefrontConsignmentSettingResponse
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
    api_instance = storefront_api.StorefrontApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your store’s consignment settings: whether the public Consign with us page takes lots, whether the shop profile shows its block, the intro, and the default terms (consignor split in basis points, floor price, days kept, what happens when unsold).
        api_response = api_instance.get_storefront_consignment_setting()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->get_storefront_consignment_setting: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetStorefrontConsignmentSettingResponse**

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

# **get_storefront_merch**
> GetStorefrontMerchResponse get_storefront_merch()

Your store's live listings by tag, category, condition and brand, with the price range: what product sources can select.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.common.error import Error
from crossly.model.storefront.get_storefront_merch_response import GetStorefrontMerchResponse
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
    api_instance = storefront_api.StorefrontApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your store's live listings by tag, category, condition and brand, with the price range: what product sources can select.
        api_response = api_instance.get_storefront_merch()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->get_storefront_merch: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetStorefrontMerchResponse**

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

# **get_storefront_profile**
> GetStorefrontProfileResponse get_storefront_profile()

Your shop profile (the Crossly Shop page): banner, logo, tagline, bio, accent, announcement, shelves, blocks and All items options.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.storefront.get_storefront_profile_response import GetStorefrontProfileResponse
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
    api_instance = storefront_api.StorefrontApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your shop profile (the Crossly Shop page): banner, logo, tagline, bio, accent, announcement, shelves, blocks and All items options.
        api_response = api_instance.get_storefront_profile()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->get_storefront_profile: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetStorefrontProfileResponse**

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

# **get_storefront_review_summary**
> GetStorefrontReviewSummaryResponse get_storefront_review_summary()

The store’s rating across every source (average, count, per source) and, for eBay and Etsy, whether the store can import their feedback, how many reviews were copied and when.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.common.error import Error
from crossly.model.storefront.get_storefront_review_summary_response import GetStorefrontReviewSummaryResponse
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
    api_instance = storefront_api.StorefrontApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # The store’s rating across every source (average, count, per source) and, for eBay and Etsy, whether the store can import their feedback, how many reviews were copied and when.
        api_response = api_instance.get_storefront_review_summary()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->get_storefront_review_summary: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetStorefrontReviewSummaryResponse**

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

# **get_storefront_shipping**
> GetStorefrontShippingResponse get_storefront_shipping()

Your Crossly shipping policy (domestic and international services, which countries you ship to) and the default ship-from address of the store named by X-Storefront-Id (else your default store).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.common.error import Error
from crossly.model.storefront.get_storefront_shipping_response import GetStorefrontShippingResponse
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
    api_instance = storefront_api.StorefrontApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your Crossly shipping policy (domestic and international services, which countries you ship to) and the default ship-from address of the store named by X-Storefront-Id (else your default store).
        api_response = api_instance.get_storefront_shipping()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->get_storefront_shipping: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetStorefrontShippingResponse**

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

# **get_storefront_site**
> StorefrontResponse3 get_storefront_site()

Your store website: the draft design, what is live, when each changed, whether the site is switched on, and its custom domain.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.common.storefront_response3 import StorefrontResponse3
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
    api_instance = storefront_api.StorefrontApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your store website: the draft design, what is live, when each changed, whether the site is switched on, and its custom domain.
        api_response = api_instance.get_storefront_site()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->get_storefront_site: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**StorefrontResponse3**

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

# **get_storefront_site_post**
> StorefrontSitePostResponse get_storefront_site_post(id)

One Journal post: its draft, what is live, status and dates.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.common.storefront_site_post_response import StorefrontSitePostResponse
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
    api_instance = storefront_api.StorefrontApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # One Journal post: its draft, what is live, status and dates.
        api_response = api_instance.get_storefront_site_post(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->get_storefront_site_post: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**StorefrontSitePostResponse**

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

# **get_storefront_trade_site**
> StorefrontResponse3 get_storefront_trade_site()

Your store's trade (wholesale) site at /site/:slug/trade: the draft, what is live, whether it is on and its gating (public | prices_private | approved_only).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.common.storefront_response3 import StorefrontResponse3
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
    api_instance = storefront_api.StorefrontApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your store's trade (wholesale) site at /site/:slug/trade: the draft, what is live, whether it is on and its gating (public | prices_private | approved_only).
        api_response = api_instance.get_storefront_trade_site()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->get_storefront_trade_site: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**StorefrontResponse3**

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

# **list_storefront_consignment_consignors**
> ListStorefrontConsignmentConsignorsResponse list_storefront_consignment_consignors()

Your consignors with items, sold and owed (cents). Filters: `q` (name, email, phone), `status` (active | archived | all), `owed` (owed | all), `page`, `pageSize` (≤ 100).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.common.error import Error
from crossly.model.storefront.list_storefront_consignment_consignors_response import ListStorefrontConsignmentConsignorsResponse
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
    api_instance = storefront_api.StorefrontApi(api_client)
    q = "q_example" # str |  (optional)
    status = "active" # str |  (optional)
    owed = "all" # str | owed = something is owed to them right now. (optional)
    page = 3.14 # float |  (optional)
    page_size = 3.14 # float |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Your consignors with items, sold and owed (cents). Filters: `q` (name, email, phone), `status` (active | archived | all), `owed` (owed | all), `page`, `pageSize` (≤ 100).
        api_response = api_instance.list_storefront_consignment_consignors(q=q, status=status, owed=owed, page=page, page_size=page_size)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->list_storefront_consignment_consignors: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **q** | **str**|  | [optional]
 **status** | **str**|  | [optional]
 **owed** | **str**| owed &#x3D; something is owed to them right now. | [optional]
 **page** | **float**|  | [optional]
 **page_size** | **float**|  | [optional]

### Return type

**ListStorefrontConsignmentConsignorsResponse**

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

# **list_storefront_consignment_intakes**
> ListStorefrontConsignmentIntakesResponse list_storefront_consignment_intakes()

Lots sent through your public Consign with us page. `status` pending (default) | accepted | declined | all, `page`, `pageSize`.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.storefront.list_storefront_consignment_intakes_response import ListStorefrontConsignmentIntakesResponse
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
    api_instance = storefront_api.StorefrontApi(api_client)
    status = "all" # str |  (optional)
    page = 3.14 # float |  (optional)
    page_size = 3.14 # float |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Lots sent through your public Consign with us page. `status` pending (default) | accepted | declined | all, `page`, `pageSize`.
        api_response = api_instance.list_storefront_consignment_intakes(status=status, page=page, page_size=page_size)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->list_storefront_consignment_intakes: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **status** | **str**|  | [optional]
 **page** | **float**|  | [optional]
 **page_size** | **float**|  | [optional]

### Return type

**ListStorefrontConsignmentIntakesResponse**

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

# **list_storefront_highlights**
> ListStorefrontHighlightsResponse list_storefront_highlights()

Your store’s story highlights in display order, each with its saved stories (media, overlays, product tie-in, when posted). Empty highlights included.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.storefront.list_storefront_highlights_response import ListStorefrontHighlightsResponse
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
    api_instance = storefront_api.StorefrontApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your store’s story highlights in display order, each with its saved stories (media, overlays, product tie-in, when posted). Empty highlights included.
        api_response = api_instance.list_storefront_highlights()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->list_storefront_highlights: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListStorefrontHighlightsResponse**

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

# **list_storefront_reviews**
> ListStorefrontReviewsResponse list_storefront_reviews()

Your store’s reviews, Crossly and imported (eBay, Etsy), newest first. Filters: `q` (text or item), `source` (crossly | ebay | etsy | all), `rating` (1-5 | all), `reply` (needs | replied | all), `visibility` (shown | hidden | featured | all), `sort` (newest | oldest | lowest | highest), `page`, `pageSize` (≤ 100).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.storefront.list_storefront_reviews_response import ListStorefrontReviewsResponse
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
    api_instance = storefront_api.StorefrontApi(api_client)
    q = "q_example" # str |  (optional)
    source = "all" # str | REVIEW_SOURCES, or all. (optional)
    rating = "all" # str |  (optional)
    reply = "all" # str | needs = no reply yet; replied = has one. (optional)
    visibility = "all" # str | shown = on the showcase; hidden = taken off it; featured = pinned. (optional)
    sort = "newest" # str |  (optional)
    page = 3.14 # float |  (optional)
    page_size = 3.14 # float |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Your store’s reviews, Crossly and imported (eBay, Etsy), newest first. Filters: `q` (text or item), `source` (crossly | ebay | etsy | all), `rating` (1-5 | all), `reply` (needs | replied | all), `visibility` (shown | hidden | featured | all), `sort` (newest | oldest | lowest | highest), `page`, `pageSize` (≤ 100).
        api_response = api_instance.list_storefront_reviews(q=q, source=source, rating=rating, reply=reply, visibility=visibility, sort=sort, page=page, page_size=page_size)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->list_storefront_reviews: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **q** | **str**|  | [optional]
 **source** | **str**| REVIEW_SOURCES, or all. | [optional]
 **rating** | **str**|  | [optional]
 **reply** | **str**| needs &#x3D; no reply yet; replied &#x3D; has one. | [optional]
 **visibility** | **str**| shown &#x3D; on the showcase; hidden &#x3D; taken off it; featured &#x3D; pinned. | [optional]
 **sort** | **str**|  | [optional]
 **page** | **float**|  | [optional]
 **page_size** | **float**|  | [optional]

### Return type

**ListStorefrontReviewsResponse**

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

# **list_storefront_sections**
> StorefrontResponse4 list_storefront_sections()

Your storefront sections in display order: kind, title, visible, config, and listing ids for listings shelves.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.common.error import Error
from crossly.model.common.storefront_response4 import StorefrontResponse4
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
    api_instance = storefront_api.StorefrontApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your storefront sections in display order: kind, title, visible, config, and listing ids for listings shelves.
        api_response = api_instance.list_storefront_sections()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->list_storefront_sections: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**StorefrontResponse4**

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

# **list_storefront_site_posts**
> ListStorefrontSitePostsResponse list_storefront_site_posts()

Your website's Journal posts (drafts and published), newest change first.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.common.error import Error
from crossly.model.storefront.list_storefront_site_posts_response import ListStorefrontSitePostsResponse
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
    api_instance = storefront_api.StorefrontApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your website's Journal posts (drafts and published), newest change first.
        api_response = api_instance.list_storefront_site_posts()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->list_storefront_site_posts: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListStorefrontSitePostsResponse**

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

# **list_storefront_site_versions**
> ListStorefrontSiteVersionsResponse list_storefront_site_versions()

Saved versions of the website, newest first (publish, restore and template points; up to 30).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.common.error import Error
from crossly.model.storefront.list_storefront_site_versions_response import ListStorefrontSiteVersionsResponse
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
    api_instance = storefront_api.StorefrontApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Saved versions of the website, newest first (publish, restore and template points; up to 30).
        api_response = api_instance.list_storefront_site_versions()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->list_storefront_site_versions: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListStorefrontSiteVersionsResponse**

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

# **list_storefront_story_archive**
> ListStorefrontStoryArchiveResponse list_storefront_story_archive()

Your stories, live and expired, newest first: what can be saved to a highlight. Paginated: pass before = meta.nextCursor of the previous page.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.common.error import Error
from crossly.model.storefront.list_storefront_story_archive_response import ListStorefrontStoryArchiveResponse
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
    api_instance = storefront_api.StorefrontApi(api_client)
    before = "before_example" # str |  (optional)
    limit = 3.14 # float |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Your stories, live and expired, newest first: what can be saved to a highlight. Paginated: pass before = meta.nextCursor of the previous page.
        api_response = api_instance.list_storefront_story_archive(before=before, limit=limit)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->list_storefront_story_archive: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **before** | **str**|  | [optional]
 **limit** | **float**|  | [optional]

### Return type

**ListStorefrontStoryArchiveResponse**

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

# **update_storefront**
> GetStorefrontResponse update_storefront()

Update your storefront design. Omitted fields are unchanged, null clears. published=false keeps the design as a draft and buyers see the standard storefront.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.storefront.get_storefront_response import GetStorefrontResponse
from crossly.model.common.error import Error
from crossly.model.storefront.update_storefront_request import UpdateStorefrontRequest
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
    api_instance = storefront_api.StorefrontApi(api_client)
    update_storefront_request = UpdateStorefrontRequest(
        banner_image_url="banner_image_url_example",
        logo_image_url="logo_image_url_example",
        tagline="tagline_example",
        bio="bio_example",
        theme=UpdateStorefrontRequestTheme(
            primary_color="primary_color_example",
            accent_color="accent_color_example",
            background_color="background_color_example",
            text_color="text_color_example",
            font="system",
            density="compact",
            button_style="square",
        ),
        seo_title="seo_title_example",
        seo_description="seo_description_example",
        social_links=GetStorefrontResponseDataSocialLinks(
            facebook="facebook_example",
            website="website_example",
            x="x_example",
            instagram="instagram_example",
            tiktok="tiktok_example",
            youtube="youtube_example",
            pinterest="pinterest_example",
        ),
        published=True,
    ) # UpdateStorefrontRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Update your storefront design. Omitted fields are unchanged, null clears. published=false keeps the design as a draft and buyers see the standard storefront.
        api_response = api_instance.update_storefront(update_storefront_request=update_storefront_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->update_storefront: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_storefront_request** | **UpdateStorefrontRequest**|  | [optional]

### Return type

**GetStorefrontResponse**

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

# **update_storefront_consignment_consignor**
> CreateStorefrontConsignmentConsignorResponse update_storefront_consignment_consignor(id)

Change a consignor’s contact, payout method, notes or default split, or archive them (`archived: true`).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.storefront.update_storefront_consignment_consignor_request import UpdateStorefrontConsignmentConsignorRequest
from crossly.model.storefront.create_storefront_consignment_consignor_response import CreateStorefrontConsignmentConsignorResponse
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
    api_instance = storefront_api.StorefrontApi(api_client)
    id = "id_example" # str | 
    update_storefront_consignment_consignor_request = UpdateStorefrontConsignmentConsignorRequest(
        name="name_example",
        email="email_example",
        notes="notes_example",
        phone="phone_example",
        payout_method="manual",
        stripe_account_id="stripe_account_id_example",
        default_split_bps=3.14,
        archived=True,
    ) # UpdateStorefrontConsignmentConsignorRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Change a consignor’s contact, payout method, notes or default split, or archive them (`archived: true`).
        api_response = api_instance.update_storefront_consignment_consignor(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->update_storefront_consignment_consignor: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Change a consignor’s contact, payout method, notes or default split, or archive them (`archived: true`).
        api_response = api_instance.update_storefront_consignment_consignor(id, update_storefront_consignment_consignor_request=update_storefront_consignment_consignor_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->update_storefront_consignment_consignor: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_storefront_consignment_consignor_request** | **UpdateStorefrontConsignmentConsignorRequest**|  | [optional]

### Return type

**CreateStorefrontConsignmentConsignorResponse**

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

# **update_storefront_consignment_setting**
> GetStorefrontConsignmentSettingResponse update_storefront_consignment_setting()

Change the consignment settings: `accepting`, `showOnProfile`, `intro`, `terms` { splitBps, minPriceCents, durationDays, unsoldAction }.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.storefront.update_storefront_consignment_setting_request import UpdateStorefrontConsignmentSettingRequest
from crossly.model.common.error import Error
from crossly.model.storefront.get_storefront_consignment_setting_response import GetStorefrontConsignmentSettingResponse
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
    api_instance = storefront_api.StorefrontApi(api_client)
    update_storefront_consignment_setting_request = UpdateStorefrontConsignmentSettingRequest(
        accepting=True,
        show_on_profile=True,
        intro="intro_example",
        terms=CreateStorefrontConsignmentConsignorAgreementRequestTerms(
            split_bps=3.14,
            min_price_cents=3.14,
            duration_days=3.14,
            unsold_action="reduce",
        ),
    ) # UpdateStorefrontConsignmentSettingRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Change the consignment settings: `accepting`, `showOnProfile`, `intro`, `terms` { splitBps, minPriceCents, durationDays, unsoldAction }.
        api_response = api_instance.update_storefront_consignment_setting(update_storefront_consignment_setting_request=update_storefront_consignment_setting_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->update_storefront_consignment_setting: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_storefront_consignment_setting_request** | **UpdateStorefrontConsignmentSettingRequest**|  | [optional]

### Return type

**GetStorefrontConsignmentSettingResponse**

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

# **update_storefront_highlight**
> StorefrontHighlightResponse update_storefront_highlight(id)

Rename a highlight or change its cover (coverUrl null = use the first story).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.common.storefront_highlight_response import StorefrontHighlightResponse
from crossly.model.storefront.update_storefront_highlight_request import UpdateStorefrontHighlightRequest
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
    api_instance = storefront_api.StorefrontApi(api_client)
    id = "id_example" # str | 
    update_storefront_highlight_request = UpdateStorefrontHighlightRequest(
        title="title_example",
        cover_url="cover_url_example",
    ) # UpdateStorefrontHighlightRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Rename a highlight or change its cover (coverUrl null = use the first story).
        api_response = api_instance.update_storefront_highlight(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->update_storefront_highlight: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Rename a highlight or change its cover (coverUrl null = use the first story).
        api_response = api_instance.update_storefront_highlight(id, update_storefront_highlight_request=update_storefront_highlight_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->update_storefront_highlight: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_storefront_highlight_request** | **UpdateStorefrontHighlightRequest**|  | [optional]

### Return type

**StorefrontHighlightResponse**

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

# **update_storefront_highlight_item_order**
> StorefrontHighlightResponse update_storefront_highlight_item_order(id)

Set the order of a highlight’s saved stories: every item id, first to last.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.common.storefront_highlight_response import StorefrontHighlightResponse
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
    api_instance = storefront_api.StorefrontApi(api_client)
    id = "id_example" # str | 
    create_sale_bulk_delete_request = CreateSaleBulkDeleteRequest(
        ids=[
            "ids_example",
        ],
    ) # CreateSaleBulkDeleteRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Set the order of a highlight’s saved stories: every item id, first to last.
        api_response = api_instance.update_storefront_highlight_item_order(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->update_storefront_highlight_item_order: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Set the order of a highlight’s saved stories: every item id, first to last.
        api_response = api_instance.update_storefront_highlight_item_order(id, create_sale_bulk_delete_request=create_sale_bulk_delete_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->update_storefront_highlight_item_order: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_sale_bulk_delete_request** | **CreateSaleBulkDeleteRequest**|  | [optional]

### Return type

**StorefrontHighlightResponse**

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

# **update_storefront_highlight_order**
> ListStorefrontHighlightsResponse update_storefront_highlight_order()

Set the highlight order in one call: every highlight id, first to last.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.storefront.list_storefront_highlights_response import ListStorefrontHighlightsResponse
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
    api_instance = storefront_api.StorefrontApi(api_client)
    create_sale_bulk_delete_request = CreateSaleBulkDeleteRequest(
        ids=[
            "ids_example",
        ],
    ) # CreateSaleBulkDeleteRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Set the highlight order in one call: every highlight id, first to last.
        api_response = api_instance.update_storefront_highlight_order(create_sale_bulk_delete_request=create_sale_bulk_delete_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->update_storefront_highlight_order: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_sale_bulk_delete_request** | **CreateSaleBulkDeleteRequest**|  | [optional]

### Return type

**ListStorefrontHighlightsResponse**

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

# **update_storefront_profile**
> UpdateStorefrontProfileResponse update_storefront_profile()

Replace your shop profile (a complete ShopProfile). Saved straight away.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.storefront.update_storefront_profile_response import UpdateStorefrontProfileResponse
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
    api_instance = storefront_api.StorefrontApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Replace your shop profile (a complete ShopProfile). Saved straight away.
        api_response = api_instance.update_storefront_profile()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->update_storefront_profile: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**UpdateStorefrontProfileResponse**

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

# **update_storefront_review**
> UpdateStorefrontReviewResponse update_storefront_review(id)

Take a review off your showcase (`hidden`) or pin it to its front (`featured`). Hiding never removes a review from your public list or your rating.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.storefront.update_storefront_review_request import UpdateStorefrontReviewRequest
from crossly.model.common.error import Error
from crossly.model.storefront.update_storefront_review_response import UpdateStorefrontReviewResponse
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
    api_instance = storefront_api.StorefrontApi(api_client)
    id = "id_example" # str | 
    update_storefront_review_request = UpdateStorefrontReviewRequest(
        hidden=True,
        featured=True,
    ) # UpdateStorefrontReviewRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Take a review off your showcase (`hidden`) or pin it to its front (`featured`). Hiding never removes a review from your public list or your rating.
        api_response = api_instance.update_storefront_review(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->update_storefront_review: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Take a review off your showcase (`hidden`) or pin it to its front (`featured`). Hiding never removes a review from your public list or your rating.
        api_response = api_instance.update_storefront_review(id, update_storefront_review_request=update_storefront_review_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->update_storefront_review: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_storefront_review_request** | **UpdateStorefrontReviewRequest**|  | [optional]

### Return type

**UpdateStorefrontReviewResponse**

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

# **update_storefront_section**
> StorefrontSectionResponse update_storefront_section(id)

Rename, show/hide, refill (listings shelves) or reconfigure a section.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.storefront.update_storefront_section_request import UpdateStorefrontSectionRequest
from crossly.model.common.error import Error
from crossly.model.common.storefront_section_response import StorefrontSectionResponse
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
    api_instance = storefront_api.StorefrontApi(api_client)
    id = "id_example" # str | 
    update_storefront_section_request = UpdateStorefrontSectionRequest(
        title="title_example",
        listing_ids=[
            "listing_ids_example",
        ],
        visible=True,
        position=3.14,
        config={
            "key": None,
        },
    ) # UpdateStorefrontSectionRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Rename, show/hide, refill (listings shelves) or reconfigure a section.
        api_response = api_instance.update_storefront_section(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->update_storefront_section: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Rename, show/hide, refill (listings shelves) or reconfigure a section.
        api_response = api_instance.update_storefront_section(id, update_storefront_section_request=update_storefront_section_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->update_storefront_section: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_storefront_section_request** | **UpdateStorefrontSectionRequest**|  | [optional]

### Return type

**StorefrontSectionResponse**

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

# **update_storefront_section_reorder**
> StorefrontResponse4 update_storefront_section_reorder(create_sale_bulk_delete_request)

Set the section order in one atomic call: every section id, top to bottom.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.common.create_sale_bulk_delete_request import CreateSaleBulkDeleteRequest
from crossly.model.common.error import Error
from crossly.model.common.storefront_response4 import StorefrontResponse4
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
    api_instance = storefront_api.StorefrontApi(api_client)
    create_sale_bulk_delete_request = CreateSaleBulkDeleteRequest(
        ids=[
            "ids_example",
        ],
    ) # CreateSaleBulkDeleteRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Set the section order in one atomic call: every section id, top to bottom.
        api_response = api_instance.update_storefront_section_reorder(create_sale_bulk_delete_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->update_storefront_section_reorder: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_sale_bulk_delete_request** | **CreateSaleBulkDeleteRequest**|  |

### Return type

**StorefrontResponse4**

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

# **update_storefront_shipping**
> GetStorefrontShippingResponse update_storefront_shipping(update_storefront_shipping_request)

Set your shipping policy (international.enabled, shipsTo worldwide or ISO codes, excludes) and/or the default ship-from address of the store named by X-Storefront-Id, else your default store (any country; 422 for a sanctioned origin).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.storefront.update_storefront_shipping_request import UpdateStorefrontShippingRequest
from crossly.model.common.error import Error
from crossly.model.storefront.get_storefront_shipping_response import GetStorefrontShippingResponse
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
    api_instance = storefront_api.StorefrontApi(api_client)
    update_storefront_shipping_request = UpdateStorefrontShippingRequest(
        shipping_policy=UpdateStorefrontShippingRequestShippingPolicy(
            handling_time_days=3.14,
            domestic=UpdateStorefrontShippingRequestShippingPolicyDomestic(
                cost_type="free",
                carriers=[
                    UpdateStorefrontShippingRequestShippingPolicyDomesticCarriersItem("USPS"),
                ],
                flat_rate_cents=3.14,
                additional_item_cents=3.14,
                services=[
                    {
                        "key": None,
                    },
                ],
                calculated=UpdateStorefrontShippingRequestShippingPolicyDomesticCalculated(
                    enabled=True,
                    services=[
                        "services_example",
                    ],
                    handling_fee_cents=3.14,
                    auto_purchase_label=True,
                ),
                free_over_cents=3.14,
            ),
            international=UpdateStorefrontShippingRequestShippingPolicyInternational(
                cost_type="free",
                flat_rate_cents=3.14,
                additional_item_cents=3.14,
                carriers=[
                    UpdateStorefrontShippingRequestShippingPolicyInternationalCarriersItem("USPS"),
                ],
                excluded_regions=[
                    "excluded_regions_example",
                ],
                enabled=True,
                ships_to=None,
                excludes=[
                    "excludes_example",
                ],
                services=[
                    {
                        "key": None,
                    },
                ],
                import_charges_note=True,
            ),
            local_pickup=True,
            pickup_instructions="pickup_instructions_example",
            courier=UpdateStorefrontShippingRequestShippingPolicyCourier(
                enabled=True,
                radius_miles=3.14,
                fee_cents=3.14,
                cutoff_local="cutoff_local_example",
            ),
            freight=UpdateStorefrontShippingRequestShippingPolicyFreight(
                enabled=True,
                pallet_threshold_lbs=3.14,
                quote_only=True,
            ),
            origin=UpdateStorefrontShippingRequestShippingPolicyOrigin(
                postal_code="postal_code_example",
                country="country_example",
            ),
            package_info=UpdateStorefrontShippingRequestShippingPolicyPackageInfo(
                weight_oz=3.14,
                length_in=3.14,
                width_in=3.14,
                height_in=3.14,
            ),
            location_rules=UpdateStorefrontShippingRequestShippingPolicyLocationRules(
                version=3.14,
                include=[
                    None,
                ],
                exclude=[
                    None,
                ],
                on_unsupported="block",
                source="legacy",
            ),
        ),
        ship_from=UpdateStorefrontShippingRequestShipFrom(
            full_name="full_name_example",
            street1="street1_example",
            city="city_example",
            company="company_example",
            street2="street2_example",
            state="state_example",
            zip="zip_example",
            country="country_example",
            phone="phone_example",
        ),
    ) # UpdateStorefrontShippingRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Set your shipping policy (international.enabled, shipsTo worldwide or ISO codes, excludes) and/or the default ship-from address of the store named by X-Storefront-Id, else your default store (any country; 422 for a sanctioned origin).
        api_response = api_instance.update_storefront_shipping(update_storefront_shipping_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->update_storefront_shipping: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_storefront_shipping_request** | **UpdateStorefrontShippingRequest**|  |

### Return type

**GetStorefrontShippingResponse**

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

# **update_storefront_site_draft**
> StorefrontResponse2 update_storefront_site_draft()

Save the website draft (a complete SiteDesign). Validated strictly (a bad field is a 400 naming its path) and sanitized; buyers see nothing until you publish.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.common.storefront_response2 import StorefrontResponse2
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
    api_instance = storefront_api.StorefrontApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Save the website draft (a complete SiteDesign). Validated strictly (a bad field is a 400 naming its path) and sanitized; buyers see nothing until you publish.
        api_response = api_instance.update_storefront_site_draft()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->update_storefront_site_draft: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**StorefrontResponse2**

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

# **update_storefront_site_enabled**
> StorefrontResponse3 update_storefront_site_enabled()

Switch the website on or off. On requires a publish first; off makes /site/:slug 404 and the custom domain show the shop profile.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.common.storefront_response3 import StorefrontResponse3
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
    api_instance = storefront_api.StorefrontApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Switch the website on or off. On requires a publish first; off makes /site/:slug 404 and the custom domain show the shop profile.
        api_response = api_instance.update_storefront_site_enabled()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->update_storefront_site_enabled: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**StorefrontResponse3**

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

# **update_storefront_site_post**
> StorefrontSitePostResponse update_storefront_site_post(id)

Save a Journal post's draft (complete content) and/or change its slug. Validated strictly and sanitized; buyers see nothing until you publish.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.storefront.create_storefront_site_post_request import CreateStorefrontSitePostRequest
from crossly.model.common.storefront_site_post_response import StorefrontSitePostResponse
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
    api_instance = storefront_api.StorefrontApi(api_client)
    id = "id_example" # str | 
    create_storefront_site_post_request = CreateStorefrontSitePostRequest(
        slug="slug_example",
        content=None,
    ) # CreateStorefrontSitePostRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Save a Journal post's draft (complete content) and/or change its slug. Validated strictly and sanitized; buyers see nothing until you publish.
        api_response = api_instance.update_storefront_site_post(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->update_storefront_site_post: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Save a Journal post's draft (complete content) and/or change its slug. Validated strictly and sanitized; buyers see nothing until you publish.
        api_response = api_instance.update_storefront_site_post(id, create_storefront_site_post_request=create_storefront_site_post_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->update_storefront_site_post: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_storefront_site_post_request** | **CreateStorefrontSitePostRequest**|  | [optional]

### Return type

**StorefrontSitePostResponse**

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

# **update_storefront_trade_site_draft**
> StorefrontResponse2 update_storefront_trade_site_draft()

Save the trade site draft (a complete SiteDesign; trade sections included). Validated strictly and sanitized.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.common.storefront_response2 import StorefrontResponse2
from crossly.model.common.error import Error
from crossly.model.storefront.update_storefront_trade_site_draft_request import UpdateStorefrontTradeSiteDraftRequest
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
    api_instance = storefront_api.StorefrontApi(api_client)
    update_storefront_trade_site_draft_request = UpdateStorefrontTradeSiteDraftRequest(
        design=None,
    ) # UpdateStorefrontTradeSiteDraftRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Save the trade site draft (a complete SiteDesign; trade sections included). Validated strictly and sanitized.
        api_response = api_instance.update_storefront_trade_site_draft(update_storefront_trade_site_draft_request=update_storefront_trade_site_draft_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->update_storefront_trade_site_draft: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_storefront_trade_site_draft_request** | **UpdateStorefrontTradeSiteDraftRequest**|  | [optional]

### Return type

**StorefrontResponse2**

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

# **update_storefront_trade_site_enabled**
> StorefrontResponse3 update_storefront_trade_site_enabled()

Switch the trade site on (needs a publish first) or off.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.common.storefront_response3 import StorefrontResponse3
from crossly.model.common.error import Error
from crossly.model.common.enabled_request import EnabledRequest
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
    api_instance = storefront_api.StorefrontApi(api_client)
    enabled_request = EnabledRequest(
        enabled=True,
    ) # EnabledRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Switch the trade site on (needs a publish first) or off.
        api_response = api_instance.update_storefront_trade_site_enabled(enabled_request=enabled_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->update_storefront_trade_site_enabled: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **enabled_request** | **EnabledRequest**|  | [optional]

### Return type

**StorefrontResponse3**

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

# **update_storefront_trade_site_gating**
> StorefrontResponse3 update_storefront_trade_site_gating()

Who sees the trade site: public (everyone, with prices), prices_private (everyone, prices for approved buyers) or approved_only (approved buyers; others get the apply page).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.storefront.update_storefront_trade_site_gating_request import UpdateStorefrontTradeSiteGatingRequest
from crossly.model.common.storefront_response3 import StorefrontResponse3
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
    api_instance = storefront_api.StorefrontApi(api_client)
    update_storefront_trade_site_gating_request = UpdateStorefrontTradeSiteGatingRequest(
        gating="public",
    ) # UpdateStorefrontTradeSiteGatingRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Who sees the trade site: public (everyone, with prices), prices_private (everyone, prices for approved buyers) or approved_only (approved buyers; others get the apply page).
        api_response = api_instance.update_storefront_trade_site_gating(update_storefront_trade_site_gating_request=update_storefront_trade_site_gating_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->update_storefront_trade_site_gating: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_storefront_trade_site_gating_request** | **UpdateStorefrontTradeSiteGatingRequest**|  | [optional]

### Return type

**StorefrontResponse3**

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

