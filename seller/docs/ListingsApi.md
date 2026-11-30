# crossly.ListingsApi

All URIs are relative to *https://crossly.net/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_ai_detection_dispute**](ListingsApi.md#create_ai_detection_dispute) | **POST** /v1/ai-detections/{id}/dispute | Dispute an AI-image detection on your photo (sends it to Crossly review).
[**create_event**](ListingsApi.md#create_event) | **POST** /v1/events | Create an event. A draft unless publish:true. Linked listings, the live show, the drop and the discount code must all be yours.
[**create_event_publish**](ListingsApi.md#create_event_publish) | **POST** /v1/events/{id}/publish | Publish an event: its page goes live, and with notifyFollowers your followers are told once.
[**create_listing**](ListingsApi.md#create_listing) | **POST** /v1/listings | Create a listing and fan out crosspost jobs across platforms.
[**create_listing_bulk**](ListingsApi.md#create_listing_bulk) | **POST** /v1/listings/bulk | Create up to 50 listings in one call, with a result per item.
[**create_listing_bulk_check_status**](ListingsApi.md#create_listing_bulk_check_status) | **POST** /v1/listings/bulk-check-status | Check listing status on platforms
[**create_listing_bulk_crosspost**](ListingsApi.md#create_listing_bulk_crosspost) | **POST** /v1/listings/bulk-crosspost | Bulk crosspost (no delist phase)
[**create_listing_bulk_delete**](ListingsApi.md#create_listing_bulk_delete) | **POST** /v1/listings/bulk-delete | Bulk archive + delist
[**create_listing_bulk_delist**](ListingsApi.md#create_listing_bulk_delist) | **POST** /v1/listings/bulk-delist | Bulk delist from platforms
[**create_listing_bulk_delist_preview**](ListingsApi.md#create_listing_bulk_delist_preview) | **POST** /v1/listings/bulk-delist-preview | Preview which marketplaces a delist would touch
[**create_listing_bulk_hard_delete**](ListingsApi.md#create_listing_bulk_hard_delete) | **POST** /v1/listings/bulk-hard-delete | Permanently delete listings (live ones need allowLive)
[**create_listing_bulk_relist**](ListingsApi.md#create_listing_bulk_relist) | **POST** /v1/listings/bulk-relist | Bulk relist across platforms
[**create_listing_bulk_update**](ListingsApi.md#create_listing_bulk_update) | **POST** /v1/listings/bulk-update | Bulk update listing fields
[**create_listing_by_id**](ListingsApi.md#create_listing_by_id) | **POST** /v1/listings/by-ids | Fetch hydrated listings by ID
[**create_listing_check_duplicate**](ListingsApi.md#create_listing_check_duplicate) | **POST** /v1/listings/check-duplicates | Check whether the seller already owns something matching this title/photo, and what to do about it.
[**create_listing_combine**](ListingsApi.md#create_listing_combine) | **POST** /v1/listings/combine | Combine duplicate listings into one: sums their stock, delists and archives the rest.
[**create_listing_discrepancy_resolve**](ListingsApi.md#create_listing_discrepancy_resolve) | **POST** /v1/listings/{id}/discrepancies/{discrepancyId}/resolve | Resolve a detected marketplace-drift discrepancy: accept the platform value, push ours back, relist to apply it, or dismiss.
[**create_listing_import_by_url**](ListingsApi.md#create_listing_import_by_url) | **POST** /v1/listings/{id}/import-by-url | Attach a real platform listing to this listing by pasting its live URL.
[**create_listing_magic_fill**](ListingsApi.md#create_listing_magic_fill) | **POST** /v1/listings/{id}/magic-fill | Auto-fill empty fields on one platform tab from the master listing + AI/deterministic taxonomy resolution.
[**create_listing_merge**](ListingsApi.md#create_listing_merge) | **POST** /v1/listings/merge | Merge the same item listed on different marketplaces into one listing; all stay live.
[**create_listing_tag_bulk**](ListingsApi.md#create_listing_tag_bulk) | **POST** /v1/listings/tags/bulk | Add and/or remove tags on many listings (yours only; max 30 tags a listing, 40 chars a tag). &#x60;dryRun&#x60; reports what would change.
[**create_listing_tag_rename**](ListingsApi.md#create_listing_tag_rename) | **POST** /v1/listings/tags/rename | Rename a tag on every listing; merges into &#x60;to&#x60; when it already exists.
[**create_live_stream**](ListingsApi.md#create_live_stream) | **POST** /v1/live-streams | Schedule a live show: title, start time, optional cover, category and the listings to feature (becomes the lineup, in order).
[**create_live_stream_connection**](ListingsApi.md#create_live_stream_connection) | **POST** /v1/live-streams/{id}/connection | The show’s video connection, minted on first call and identical after: RTMP(S) server + stream key, SRT URL, WHIP URL for browser publishing (null where the ingest has none) and the HLS playback URL. configured&#x3D;false (with a reason) when the deployment has no streaming provider.
[**create_live_stream_connection_rotate**](ListingsApi.md#create_live_stream_connection_rotate) | **POST** /v1/live-streams/{id}/connection/rotate | Replace the show’s stream key (e.g. after it was shown on screen). Refused while the show is live.
[**create_live_stream_end**](ListingsApi.md#create_live_stream_end) | **POST** /v1/live-streams/{id}/end | End the show. Idempotent.
[**create_live_stream_pin_launch**](ListingsApi.md#create_live_stream_pin_launch) | **POST** /v1/live-streams/{id}/pin-launch | Pin one of your live NFT launches on your live show; viewers mint it from the stream. Returns &#x60;{ ok }&#x60;.
[**create_live_stream_start**](ListingsApi.md#create_live_stream_start) | **POST** /v1/live-streams/{id}/start | Go live: the show’s status becomes live and followers are notified once. Idempotent while live; refused once ended.
[**create_passport**](ListingsApi.md#create_passport) | **POST** /v1/passports | Register a product passport for a Crossly listing or an inventory item you sell, optionally bound to an NFC tag UID (hex). Active at once. Returns the URL to write to the NFC tag or print as a QR; ownership then follows the item’s sales. For several items with photos and labels, use the drafts flow (POST /passports/drafts).
[**create_passport_draft**](ListingsApi.md#create_passport_draft) | **POST** /v1/passports/drafts | Start a passport draft for up to 100 inventory items (or Crossly listings): one draft passport per item with its code reserved. Items whose every unit already has a passport come back in skipped.
[**create_passport_draft_activate**](ListingsApi.md#create_passport_draft_activate) | **POST** /v1/passports/drafts/{id}/activate | Activate every passport of a draft: their pages open for anyone who scans the tag or QR. Closes the draft’s capture link.
[**create_passport_draft_capture_link**](ListingsApi.md#create_passport_draft_capture_link) | **POST** /v1/passports/drafts/{id}/capture-link | A link (and its QR as SVG) any phone opens with no sign-in to add photos, serials and NFC tags to this draft. Open 30 minutes after its last use, 4 hours at most; minting a new one closes the old.
[**create_passport_print**](ListingsApi.md#create_passport_print) | **POST** /v1/passports/print | Print passport labels: sent to your printer agent (the Crossly desktop app includes one) when it is online and prints the template, else a signed PDF link with the reason. Templates: sticker-2in, sticker-1in, label-4x6, hang-tag, sheet-letter, sheet-a4, transfer-card.
[**create_passport_revoke**](ListingsApi.md#create_passport_revoke) | **POST** /v1/passports/{id}/revoke | Revoke a passport (a lost or misprinted tag). Refused once the item has sold — the passport is then part of its history.
[**create_passport_tag**](ListingsApi.md#create_passport_tag) | **POST** /v1/passports/{id}/tag | Bind (or re-bind) a passport to the NFC tag you wrote its nfcUrl to: the tag UID (hex), and whether you locked the tag read-only. Refused once the item has sold, for a locked tag, or a tag already on another item.
[**create_rental_bulk_rentable**](ListingsApi.md#create_rental_bulk_rentable) | **POST** /v1/rentals/bulk-rentable | Make up to 200 Crossly listings rentable with the same options (a day rate, or a share of each price).
[**create_shop_limit_request**](ListingsApi.md#create_shop_limit_request) | **POST** /v1/shop-limits/requests | Ask for a higher Crossly Shop selling limit.
[**create_story**](ListingsApi.md#create_story) | **POST** /v1/stories | Share a story: 1–10 slides played in order. Each slide is a photo or video plus optional overlays (positions are fractions of the 9:16 frame). Listing stickers must be your own Crossly listings and also tag the slide; @mentions must be real shops. audience: everyone | followers; expiresInHours: 6, 12, 24 or 48.
[**create_variation_group**](ListingsApi.md#create_variation_group) | **POST** /v1/variation-groups | Group listings you already have: a variation (one product, an axis such as Size) or a purchase-rule group (\&quot;buy any 3\&quot;).
[**create_variation_group_generate**](ListingsApi.md#create_variation_group_generate) | **POST** /v1/variation-groups/generate | Turn one listing into a variation group: each new value becomes its own listing (a copy, with its own price, quantity and SKU) and all of them one group.
[**create_variation_group_generate_matrix**](ListingsApi.md#create_variation_group_generate_matrix) | **POST** /v1/variation-groups/generate-matrix | Turn one listing into a variation group over up to three axes (Size × Color): each other cell is a listing you already have (listingId) or a new copy of this one with its own price, quantity and SKU.
[**create_variation_group_publish**](ListingsApi.md#create_variation_group_publish) | **POST** /v1/variation-groups/{id}/publish | Publish a variation group per platform: one listing with a variation picker where the platform supports it (eBay, Shopify, Etsy), one per option elsewhere. Each platform reports its own outcome.
[**create_video_studio_finalize**](ListingsApi.md#create_video_studio_finalize) | **POST** /v1/video-studio/finalize | Check an uploaded listing video (exists, MP4, size) and, with listingId, set it as that listing&#39;s video.
[**create_video_studio_upload_url**](ListingsApi.md#create_video_studio_upload_url) | **POST** /v1/video-studio/upload-url | Presign an R2 PUT (video/mp4, 15 min) for a listing video; finalize it after the upload.
[**delete_event**](ListingsApi.md#delete_event) | **DELETE** /v1/events/{id} | Delete a draft, or cancel a published event (its page then says it was called off).
[**delete_listing**](ListingsApi.md#delete_listing) | **DELETE** /v1/listings/{id} | Delist a listing (optionally narrowed to specific platforms via ?platforms&#x3D;).
[**delete_listing_tag**](ListingsApi.md#delete_listing_tag) | **DELETE** /v1/listings/tags/{tag} | Remove a tag (any case) from every listing.
[**delete_live_stream_pin_launch**](ListingsApi.md#delete_live_stream_pin_launch) | **DELETE** /v1/live-streams/{id}/pin-launch | Unpin the launch from your live show. Returns &#x60;{ ok }&#x60;.
[**delete_rental_offer**](ListingsApi.md#delete_rental_offer) | **DELETE** /v1/rentals/offers/{platformListingId} | Stop offering a listing for rent (existing bookings stand).
[**delete_story**](ListingsApi.md#delete_story) | **DELETE** /v1/stories/{id} | Take one story slide down before it expires.
[**delete_variation_group**](ListingsApi.md#delete_variation_group) | **DELETE** /v1/variation-groups/{id} | Dissolve a group. Its options stay as ordinary listings.
[**get_event**](ListingsApi.md#get_event) | **GET** /v1/events/{id} | One of your events.
[**get_event_analytic**](ListingsApi.md#get_event_analytic) | **GET** /v1/events/{id}/analytics | Views, RSVPs, and what the linked listings sold on Crossly during the event (orders, units, revenue in cents).
[**get_listing**](ListingsApi.md#get_listing) | **GET** /v1/listings/{id} | Get one listing with its platform rows.
[**get_listing_facet**](ListingsApi.md#get_listing_facet) | **GET** /v1/listings/facets | Distinct brands + categories across listings + inventory.
[**get_listing_readiness**](ListingsApi.md#get_listing_readiness) | **GET** /v1/listings/{id}/readiness | Check whether a listing has everything each marketplace requires before publishing.
[**get_listing_sku_exist**](ListingsApi.md#get_listing_sku_exist) | **GET** /v1/listings/sku-exists | Check whether a SKU is already used by one of this user&#39;s items.
[**get_live_stream_recap**](ListingsApi.md#get_live_stream_recap) | **GET** /v1/live-streams/{id}/recap | The show’s numbers: duration, peak viewers, items sold and gross, tips, chat messages, auctions run, lineup size and the replay URL.
[**get_passport**](ListingsApi.md#get_passport) | **GET** /v1/passports/{id} | One passport: its item and every listing of it, the event history (created, printed, tag bound, transferred, claimed…), scans per day for 30 days, custody, grading.
[**get_passport_draft**](ListingsApi.md#get_passport_draft) | **GET** /v1/passports/drafts/{id} | A passport draft and its passports (photos, serial, tag and label state of each).
[**get_passport_print**](ListingsApi.md#get_passport_print) | **GET** /v1/passports/print/{jobId} | Where a passport print job sent to your agent is: queued, sent, done, failed, expired or duplicate.
[**get_pricing_setting**](ListingsApi.md#get_pricing_setting) | **GET** /v1/pricing/settings | Selling options: own-price match (Crossly sells your items at your own lower price for the same item on another marketplace; dollar-priced copies only) and layaway (buyers may put items on layaway). Both on by default.
[**get_pricing_sold_comp**](ListingsApi.md#get_pricing_sold_comp) | **GET** /v1/pricing/sold-comps | What one catalog product (market_sku_id, in one condition) actually sold for across Crossly in the last 180 days: median, p25/p75, p10/p90 (null under 10 sales), sale count, last sold, and days from listing to sale (median, p25, p75). Pass marketSkuId (+ optional condition) or one of your listingIds. comps is null until there are 3+ sales from 2+ sellers; holdCode says why there is nothing (no_market_sku, mixed_inventory, below_privacy_floor) — the same reasons a sold_median reprice rule holds.
[**get_rental_policy**](ListingsApi.md#get_rental_policy) | **GET** /v1/rentals/policy | The return and payment policies a rental inherits from Settings › Policies, resolved for the store (or for one listing with ?listingId): preset ids and names, the level each came from, the return line, protections, arrival photos, the deposit claim window in days, a required deposit in basis points, accepted methods, and editPath.
[**get_rental_setting**](ListingsApi.md#get_rental_setting) | **GET** /v1/rentals/settings | The store’s rental defaults (every item inherits them) and its payout timing.
[**get_shop_limit**](ListingsApi.md#get_shop_limit) | **GET** /v1/shop-limits | Your Crossly Shop selling limit: live listings and listed value, used of limit, per store, and the next step.
[**get_stockx_catalog**](ListingsApi.md#get_stockx_catalog) | **GET** /v1/stockx/catalog | Search the StockX catalog (style code, SKU or words) to pick the product a StockX ask is on.
[**get_stockx_catalog_variant_market_data**](ListingsApi.md#get_stockx_catalog_variant_market_data) | **GET** /v1/stockx/catalog/{productId}/variants/{variantId}/market-data | Lowest ask, highest bid and suggested prices for one StockX size.
[**list_event_attendees**](ListingsApi.md#list_event_attendees) | **GET** /v1/events/{id}/attendees | Who RSVPd: display name, avatar, going or interested, and when. No contact details.
[**list_events**](ListingsApi.md#list_events) | **GET** /v1/events | Your events (launches, sales, live shows, drops, meetups, pop-ups, workshops, parties): schedule, status, phase, and going/interested counts.
[**list_listing_ai_detections**](ListingsApi.md#list_listing_ai_detections) | **GET** /v1/listings/{id}/ai-detections | Crossly&#39;s AI-image detections for a listing&#39;s photos.
[**list_listing_discrepancies**](ListingsApi.md#list_listing_discrepancies) | **GET** /v1/listings/{id}/discrepancies | List detected marketplace-drift discrepancies for a listing.
[**list_listing_ids**](ListingsApi.md#list_listing_ids) | **GET** /v1/listings/ids | Filter listings → return matching id list (no pagination).
[**list_listing_tag_suggest**](ListingsApi.md#list_listing_tag_suggest) | **GET** /v1/listings/tags/suggest | Deterministic tag suggestions for one listing (brand, category, size, condition, colors, style tags, era words in the title); &#x60;known&#x60; &#x3D; you already use the tag.
[**list_listing_tags**](ListingsApi.md#list_listing_tags) | **GET** /v1/listings/tags | Your listing tags with how many listings carry each, most used first (case-insensitive; &#x60;q&#x60; filters).
[**list_listings**](ListingsApi.md#list_listings) | **GET** /v1/listings | List active platform listings.
[**list_live_streams**](ListingsApi.md#list_live_streams) | **GET** /v1/live-streams | Your live shows, newest scheduled first: status, cover, category, connection method and peak viewers.
[**list_passport_events**](ListingsApi.md#list_passport_events) | **GET** /v1/passports/{id}/events | A passport’s event history, newest first (never a buyer or a price).
[**list_passport_print_targets**](ListingsApi.md#list_passport_print_targets) | **GET** /v1/passports/print-targets | Your printer agents (online, printers, default) and the passport label templates each can print.
[**list_passports**](ListingsApi.md#list_passports) | **GET** /v1/passports | Product passports you registered (optionally for one Crossly listing): the code and URL each tag carries.
[**list_rental_offers**](ListingsApi.md#list_rental_offers) | **GET** /v1/rentals/offers | What you offer for rent. Each offer carries &#x60;policy&#x60;: the return and payment policies it inherits from Settings › Policies, resolved (preset ids and names, the level they came from, protections, claim window, deposit, accepted methods, and editPath), with &#x60;returnPolicyOverride&#x60; when the offer writes its own return text.
[**list_stockx_catalog_variants**](ListingsApi.md#list_stockx_catalog_variants) | **GET** /v1/stockx/catalog/{productId}/variants | List the sizes (variants) of a StockX catalog product.
[**list_stories**](ListingsApi.md#list_stories) | **GET** /v1/stories | Your active story slides (newest run first, each run in play order), with their overlays: text, listing stickers, @mentions, links, emoji and drawing.
[**update_event**](ListingsApi.md#update_event) | **PATCH** /v1/events/{id} | Edit an event. Omitted fields are unchanged; null clears.
[**update_hotspot**](ListingsApi.md#update_hotspot) | **PUT** /v1/hotspots | Tag your listings at points on a story or lookbook photo (shop the look). Replaces that photo’s tags; at most 12.
[**update_listing**](ListingsApi.md#update_listing) | **PATCH** /v1/listings/{id} | Edit a listing and fan out update jobs to existing platform listings.
[**update_listing_assignee**](ListingsApi.md#update_listing_assignee) | **PATCH** /v1/listings/assignee | Assign many listings to a teammate, round robin across several, or unassign them (null).
[**update_listing_assignee_by_id**](ListingsApi.md#update_listing_assignee_by_id) | **PATCH** /v1/listings/{id}/assignee | Assign one listing to a teammate, or unassign it (null).
[**update_listing_custom**](ListingsApi.md#update_listing_custom) | **PUT** /v1/listings/{id}/customs | Set a listing’s customs: HS code (6–10 digits), country of origin, and countries this item must not ship to on Crossly. Omitted fields are left alone; null (or [] for restrictedCountries) clears.
[**update_listing_platform_listing**](ListingsApi.md#update_listing_platform_listing) | **PATCH** /v1/listings/{id}/platform-listings/{plId} | Set one marketplace copy&#39;s price (e.g. the ebay.com copy of a listing also live on ebay.co.uk), in that copy&#39;s own currency.
[**update_live_stream**](ListingsApi.md#update_live_stream) | **PATCH** /v1/live-streams/{id} | Edit a show that has not ended: title, description, cover, category, start time (not once live) or connection method (browser | phone | encoder).
[**update_live_stream_lineup**](ListingsApi.md#update_live_stream_lineup) | **PUT** /v1/live-streams/{id}/lineup | Set a live show’s lineup: your Crossly listings, in the order you will sell them. Buyers see it before they join; a sale of a lineup item while the show is live is recorded at its replay moment.
[**update_passport**](ListingsApi.md#update_passport) | **PATCH** /v1/passports/{id} | Change what a passport says (title, condition, maker, year, materials, notes) or add photo URLs (photos append: a passport keeps the ones it was registered with).
[**update_passport_draft**](ListingsApi.md#update_passport_draft) | **PATCH** /v1/passports/drafts/{id} | Move a draft to a step, pick its label template, add items or remove draft passports.
[**update_pricing_setting**](ListingsApi.md#update_pricing_setting) | **PUT** /v1/pricing/settings | Turn own-price match and/or layaway on or off for every one of your stores. One store: PUT /v1/storefronts/{id}/settings.
[**update_rental_offer**](ListingsApi.md#update_rental_offer) | **PUT** /v1/rentals/offers/{platformListingId} | Offer a Crossly listing for rent: day rate, optional week rate, deposit, min/max days, turnaround buffer, rent-only (off sale while offered), seller approval, unavailable date ranges (blackoutRanges, inclusive YYYY-MM-DD) and a return policy. Keeps the listing’s own rental terms in step. Needs a ship-from address.
[**update_rental_setting**](ListingsApi.md#update_rental_setting) | **PUT** /v1/rentals/settings | Set the store’s rental defaults and payout timing (on_start needs 3 rentals that came back).
[**update_variation_group**](ListingsApi.md#update_variation_group) | **PATCH** /v1/variation-groups/{id} | Retitle a group, rename its axis, or change a group&#39;s purchase rule (written into every member&#39;s description).


# **create_ai_detection_dispute**
> CreateAiDetectionDisputeResponse create_ai_detection_dispute(id)

Dispute an AI-image detection on your photo (sends it to Crossly review).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.ai.create_ai_detection_dispute_response import CreateAiDetectionDisputeResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Dispute an AI-image detection on your photo (sends it to Crossly review).
        api_response = api_instance.create_ai_detection_dispute(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_ai_detection_dispute: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**CreateAiDetectionDisputeResponse**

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

# **create_event**
> EventResponse create_event(create_event_request)

Create an event. A draft unless publish:true. Linked listings, the live show, the drop and the discount code must all be yours.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.event.create_event_request import CreateEventRequest
from crossly.model.common.error import Error
from crossly.model.common.event_response import EventResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    create_event_request = CreateEventRequest(
        kind="sale",
        title="title_example",
        starts_at="starts_at_example",
        publish=True,
        description="description_example",
        cover_image_url="cover_image_url_example",
        ends_at="ends_at_example",
        location_type="online",
        location_text="location_text_example",
        location_url="location_url_example",
        rsvp_enabled=True,
        capacity=3.14,
        listing_ids=[
            "listing_ids_example",
        ],
        live_stream_id="live_stream_id_example",
        drop_ref=TypeId2(
            type="brand",
            id="id_example",
        ),
        discount_code_id="discount_code_id_example",
        feature_on_storefront=True,
        notify_followers=True,
        world_config={
            "key": None,
        },
    ) # CreateEventRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Create an event. A draft unless publish:true. Linked listings, the live show, the drop and the discount code must all be yours.
        api_response = api_instance.create_event(create_event_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_event: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_event_request** | **CreateEventRequest**|  |

### Return type

**EventResponse**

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

# **create_event_publish**
> EventResponse create_event_publish(id)

Publish an event: its page goes live, and with notifyFollowers your followers are told once.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.common.event_response import EventResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Publish an event: its page goes live, and with notifyFollowers your followers are told once.
        api_response = api_instance.create_event_publish(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_event_publish: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**EventResponse**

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

# **create_listing**
> CreateListingResponse create_listing(create_listing_request)

Create a listing and fan out crosspost jobs across platforms.

Listing fields go in `data`. Channel apps can also send `categoryId` (GET /v1/categories/search), `itemSpecifics` (validated against GET /v1/categories/:id/aspects; `warnings` lists soft problems), `condition`, `brand`, per-marketplace `overrides` and `policies` (preset ids from GET /v1/policies), folded in the way the web form does: an override replaces the master value on that marketplace, anything derived only fills blanks.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.create_listing_request import CreateListingRequest
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_response import CreateListingResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    create_listing_request = CreateListingRequest(
        platforms=[
            "platforms_example",
        ],
        data={
            "key": None,
        },
        client_reference_id="client_reference_id_example",
        package_weight_and_size=None,
        listing_policies=None,
        shipping_details=None,
        dispatch_time_max=None,
        shipping_package_details=None,
        policies=CreateListingRequestPolicies(
            return_preset_id="return_preset_id_example",
            shipping_preset_id="shipping_preset_id_example",
            payment_preset_id="payment_preset_id_example",
        ),
        category_id="category_id_example",
        item_specifics={
            "key": None,
        },
        strict_item_specifics=True,
        condition="new",
        brand="brand_example",
        overrides={
            "key": None,
        },
        supplier=CreateListingRequestSupplier(
            name="name_example",
            kind="wholesale",
            product_url="product_url_example",
            product_id="product_id_example",
            sku="sku_example",
            handling_time_days=3.14,
            ship_from_region="ship_from_region_example",
        ),
        ai_media_urls=[
            "ai_media_urls_example",
        ],
        ai_media_declared=True,
        inventory_item_id="inventory_item_id_example",
        create_inventory_item=True,
        inventory_item_quantity=3.14,
        composition_quantity=3.14,
        storefront_id="storefront_id_example",
        automation_assigned_rule_ids=[
            "automation_assigned_rule_ids_example",
        ],
        automation_blocked_rule_ids=[
            "automation_blocked_rule_ids_example",
        ],
        automation_assigned_chain_ids=[
            "automation_assigned_chain_ids_example",
        ],
        automation_blocked_chain_ids=[
            "automation_blocked_chain_ids_example",
        ],
        workflow_assigned_ids=[
            "workflow_assigned_ids_example",
        ],
        workflow_blocked_ids=[
            "workflow_blocked_ids_example",
        ],
    ) # CreateListingRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Create a listing and fan out crosspost jobs across platforms.
        api_response = api_instance.create_listing(create_listing_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_listing_request** | **CreateListingRequest**|  |

### Return type

**CreateListingResponse**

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

# **create_listing_bulk**
> CreateListingBulkResponse create_listing_bulk(create_listing_bulk_request)

Create up to 50 listings in one call, with a result per item.

Each item is a POST /v1/listings body plus a required `clientReferenceId` (your id for it). Items run in order and independently: `data[i].status` is `created`, `existing` (that reference was already used — the listing is returned, nothing is created) or `error` with the code the single route would give. `error` means no listing exists for the item. A listing that was saved but could not be sent to a platform (e.g. no weight) is `created`, with that platform in `skipped` (reason, code, details). `meta` counts each. Retrying a batch only creates what is missing.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.create_listing_bulk_request import CreateListingBulkRequest
from crossly.model.listing.create_listing_bulk_response import CreateListingBulkResponse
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
    api_instance = listings_api.ListingsApi(api_client)
    create_listing_bulk_request = CreateListingBulkRequest(
        items=[
            None,
        ],
    ) # CreateListingBulkRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Create up to 50 listings in one call, with a result per item.
        api_response = api_instance.create_listing_bulk(create_listing_bulk_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_bulk: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_listing_bulk_request** | **CreateListingBulkRequest**|  |

### Return type

**CreateListingBulkResponse**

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

# **create_listing_bulk_check_status**
> CreateListingBulkDeleteResponse create_listing_bulk_check_status(create_listing_bulk_delete_request)

Check listing status on platforms

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.create_listing_bulk_delete_response import CreateListingBulkDeleteResponse
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_bulk_delete_request import CreateListingBulkDeleteRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    create_listing_bulk_delete_request = CreateListingBulkDeleteRequest(
        listing_ids=[
            "listing_ids_example",
        ],
        allow_live=True,
        dry_run=True,
        filters=CreateListingBulkDeleteRequestFilters(
            listed_more_than_days=3.14,
            no_sale_days=3.14,
            price_min=3.14,
            price_max=3.14,
            views_less_than=3.14,
            favorites_less_than=3.14,
            quantity_available_less_than_or_equal=3.14,
            listed_on_less_than=3.14,
            listed_on_at_least=3.14,
            brand_contains="brand_contains_example",
            has_any_labels=[
                "has_any_labels_example",
            ],
            has_none_labels=[
                "has_none_labels_example",
            ],
            condition="condition_example",
        ),
    ) # CreateListingBulkDeleteRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Check listing status on platforms
        api_response = api_instance.create_listing_bulk_check_status(create_listing_bulk_delete_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_bulk_check_status: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_listing_bulk_delete_request** | **CreateListingBulkDeleteRequest**|  |

### Return type

**CreateListingBulkDeleteResponse**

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

# **create_listing_bulk_crosspost**
> CreateListingBulkDeleteResponse create_listing_bulk_crosspost(create_listing_bulk_relist_request)

Bulk crosspost (no delist phase)

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.create_listing_bulk_delete_response import CreateListingBulkDeleteResponse
from crossly.model.listing.create_listing_bulk_relist_request import CreateListingBulkRelistRequest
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
    api_instance = listings_api.ListingsApi(api_client)
    create_listing_bulk_relist_request = CreateListingBulkRelistRequest(
        listing_ids=[
            "listing_ids_example",
        ],
        platforms=[
            "platforms_example",
        ],
        confirm_over_free_quota=True,
        filters=CreateListingBulkDeleteRequestFilters(
            listed_more_than_days=3.14,
            no_sale_days=3.14,
            price_min=3.14,
            price_max=3.14,
            views_less_than=3.14,
            favorites_less_than=3.14,
            quantity_available_less_than_or_equal=3.14,
            listed_on_less_than=3.14,
            listed_on_at_least=3.14,
            brand_contains="brand_contains_example",
            has_any_labels=[
                "has_any_labels_example",
            ],
            has_none_labels=[
                "has_none_labels_example",
            ],
            condition="condition_example",
        ),
    ) # CreateListingBulkRelistRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Bulk crosspost (no delist phase)
        api_response = api_instance.create_listing_bulk_crosspost(create_listing_bulk_relist_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_bulk_crosspost: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_listing_bulk_relist_request** | **CreateListingBulkRelistRequest**|  |

### Return type

**CreateListingBulkDeleteResponse**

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

# **create_listing_bulk_delete**
> CreateListingBulkDeleteResponse create_listing_bulk_delete(create_listing_bulk_delete_request)

Bulk archive + delist

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.create_listing_bulk_delete_response import CreateListingBulkDeleteResponse
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_bulk_delete_request import CreateListingBulkDeleteRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    create_listing_bulk_delete_request = CreateListingBulkDeleteRequest(
        listing_ids=[
            "listing_ids_example",
        ],
        allow_live=True,
        dry_run=True,
        filters=CreateListingBulkDeleteRequestFilters(
            listed_more_than_days=3.14,
            no_sale_days=3.14,
            price_min=3.14,
            price_max=3.14,
            views_less_than=3.14,
            favorites_less_than=3.14,
            quantity_available_less_than_or_equal=3.14,
            listed_on_less_than=3.14,
            listed_on_at_least=3.14,
            brand_contains="brand_contains_example",
            has_any_labels=[
                "has_any_labels_example",
            ],
            has_none_labels=[
                "has_none_labels_example",
            ],
            condition="condition_example",
        ),
    ) # CreateListingBulkDeleteRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Bulk archive + delist
        api_response = api_instance.create_listing_bulk_delete(create_listing_bulk_delete_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_bulk_delete: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_listing_bulk_delete_request** | **CreateListingBulkDeleteRequest**|  |

### Return type

**CreateListingBulkDeleteResponse**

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

# **create_listing_bulk_delist**
> CreateListingBulkDeleteResponse create_listing_bulk_delist(create_listing_bulk_delete_request)

Bulk delist from platforms

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.create_listing_bulk_delete_response import CreateListingBulkDeleteResponse
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_bulk_delete_request import CreateListingBulkDeleteRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    create_listing_bulk_delete_request = CreateListingBulkDeleteRequest(
        listing_ids=[
            "listing_ids_example",
        ],
        allow_live=True,
        dry_run=True,
        filters=CreateListingBulkDeleteRequestFilters(
            listed_more_than_days=3.14,
            no_sale_days=3.14,
            price_min=3.14,
            price_max=3.14,
            views_less_than=3.14,
            favorites_less_than=3.14,
            quantity_available_less_than_or_equal=3.14,
            listed_on_less_than=3.14,
            listed_on_at_least=3.14,
            brand_contains="brand_contains_example",
            has_any_labels=[
                "has_any_labels_example",
            ],
            has_none_labels=[
                "has_none_labels_example",
            ],
            condition="condition_example",
        ),
    ) # CreateListingBulkDeleteRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Bulk delist from platforms
        api_response = api_instance.create_listing_bulk_delist(create_listing_bulk_delete_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_bulk_delist: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_listing_bulk_delete_request** | **CreateListingBulkDeleteRequest**|  |

### Return type

**CreateListingBulkDeleteResponse**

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

# **create_listing_bulk_delist_preview**
> CreateListingBulkDelistPreviewResponse create_listing_bulk_delist_preview(create_listing_bulk_delete_request)

Preview which marketplaces a delist would touch

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.create_listing_bulk_delist_preview_response import CreateListingBulkDelistPreviewResponse
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_bulk_delete_request import CreateListingBulkDeleteRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    create_listing_bulk_delete_request = CreateListingBulkDeleteRequest(
        listing_ids=[
            "listing_ids_example",
        ],
        allow_live=True,
        dry_run=True,
        filters=CreateListingBulkDeleteRequestFilters(
            listed_more_than_days=3.14,
            no_sale_days=3.14,
            price_min=3.14,
            price_max=3.14,
            views_less_than=3.14,
            favorites_less_than=3.14,
            quantity_available_less_than_or_equal=3.14,
            listed_on_less_than=3.14,
            listed_on_at_least=3.14,
            brand_contains="brand_contains_example",
            has_any_labels=[
                "has_any_labels_example",
            ],
            has_none_labels=[
                "has_none_labels_example",
            ],
            condition="condition_example",
        ),
    ) # CreateListingBulkDeleteRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Preview which marketplaces a delist would touch
        api_response = api_instance.create_listing_bulk_delist_preview(create_listing_bulk_delete_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_bulk_delist_preview: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_listing_bulk_delete_request** | **CreateListingBulkDeleteRequest**|  |

### Return type

**CreateListingBulkDelistPreviewResponse**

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

# **create_listing_bulk_hard_delete**
> CreateListingBulkHardDeleteResponse create_listing_bulk_hard_delete(create_listing_bulk_delete_request)

Permanently delete listings (live ones need allowLive)

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_bulk_delete_request import CreateListingBulkDeleteRequest
from crossly.model.listing.create_listing_bulk_hard_delete_response import CreateListingBulkHardDeleteResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    create_listing_bulk_delete_request = CreateListingBulkDeleteRequest(
        listing_ids=[
            "listing_ids_example",
        ],
        allow_live=True,
        dry_run=True,
        filters=CreateListingBulkDeleteRequestFilters(
            listed_more_than_days=3.14,
            no_sale_days=3.14,
            price_min=3.14,
            price_max=3.14,
            views_less_than=3.14,
            favorites_less_than=3.14,
            quantity_available_less_than_or_equal=3.14,
            listed_on_less_than=3.14,
            listed_on_at_least=3.14,
            brand_contains="brand_contains_example",
            has_any_labels=[
                "has_any_labels_example",
            ],
            has_none_labels=[
                "has_none_labels_example",
            ],
            condition="condition_example",
        ),
    ) # CreateListingBulkDeleteRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Permanently delete listings (live ones need allowLive)
        api_response = api_instance.create_listing_bulk_hard_delete(create_listing_bulk_delete_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_bulk_hard_delete: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_listing_bulk_delete_request** | **CreateListingBulkDeleteRequest**|  |

### Return type

**CreateListingBulkHardDeleteResponse**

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

# **create_listing_bulk_relist**
> CreateListingBulkDeleteResponse create_listing_bulk_relist(create_listing_bulk_relist_request)

Bulk relist across platforms

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.create_listing_bulk_delete_response import CreateListingBulkDeleteResponse
from crossly.model.listing.create_listing_bulk_relist_request import CreateListingBulkRelistRequest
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
    api_instance = listings_api.ListingsApi(api_client)
    create_listing_bulk_relist_request = CreateListingBulkRelistRequest(
        listing_ids=[
            "listing_ids_example",
        ],
        platforms=[
            "platforms_example",
        ],
        confirm_over_free_quota=True,
        filters=CreateListingBulkDeleteRequestFilters(
            listed_more_than_days=3.14,
            no_sale_days=3.14,
            price_min=3.14,
            price_max=3.14,
            views_less_than=3.14,
            favorites_less_than=3.14,
            quantity_available_less_than_or_equal=3.14,
            listed_on_less_than=3.14,
            listed_on_at_least=3.14,
            brand_contains="brand_contains_example",
            has_any_labels=[
                "has_any_labels_example",
            ],
            has_none_labels=[
                "has_none_labels_example",
            ],
            condition="condition_example",
        ),
    ) # CreateListingBulkRelistRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Bulk relist across platforms
        api_response = api_instance.create_listing_bulk_relist(create_listing_bulk_relist_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_bulk_relist: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_listing_bulk_relist_request** | **CreateListingBulkRelistRequest**|  |

### Return type

**CreateListingBulkDeleteResponse**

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

# **create_listing_bulk_update**
> CreateListingBulkUpdateResponse create_listing_bulk_update(create_listing_bulk_update_request)

Bulk update listing fields

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_bulk_update_response import CreateListingBulkUpdateResponse
from crossly.model.listing.create_listing_bulk_update_request import CreateListingBulkUpdateRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    create_listing_bulk_update_request = CreateListingBulkUpdateRequest(
        listing_ids=[
            "listing_ids_example",
        ],
        updates=CreateListingBulkUpdateRequestUpdates(
            title=CreateListingBulkUpdateRequestUpdatesTitle(
                action="set",
                value="value_example",
                find="find_example",
                replace="replace_example",
            ),
            description=CreateListingBulkUpdateRequestUpdatesTitle(
                action="set",
                value="value_example",
                find="find_example",
                replace="replace_example",
            ),
            price=CreateListingBulkUpdateRequestUpdatesPrice(
                action="set",
                value=3.14,
                rounding="none",
            ),
        ),
        allow_live=True,
        dry_run=True,
        filters=CreateListingBulkDeleteRequestFilters(
            listed_more_than_days=3.14,
            no_sale_days=3.14,
            price_min=3.14,
            price_max=3.14,
            views_less_than=3.14,
            favorites_less_than=3.14,
            quantity_available_less_than_or_equal=3.14,
            listed_on_less_than=3.14,
            listed_on_at_least=3.14,
            brand_contains="brand_contains_example",
            has_any_labels=[
                "has_any_labels_example",
            ],
            has_none_labels=[
                "has_none_labels_example",
            ],
            condition="condition_example",
        ),
    ) # CreateListingBulkUpdateRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Bulk update listing fields
        api_response = api_instance.create_listing_bulk_update(create_listing_bulk_update_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_bulk_update: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_listing_bulk_update_request** | **CreateListingBulkUpdateRequest**|  |

### Return type

**CreateListingBulkUpdateResponse**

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

# **create_listing_by_id**
> CreateListingByIdResponse create_listing_by_id(create_listing_by_id_request)

Fetch hydrated listings by ID

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.create_listing_by_id_response import CreateListingByIdResponse
from crossly.model.listing.create_listing_by_id_request import CreateListingByIdRequest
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
    api_instance = listings_api.ListingsApi(api_client)
    create_listing_by_id_request = CreateListingByIdRequest(
        ids=[
            "ids_example",
        ],
    ) # CreateListingByIdRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Fetch hydrated listings by ID
        api_response = api_instance.create_listing_by_id(create_listing_by_id_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_by_id: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_listing_by_id_request** | **CreateListingByIdRequest**|  |

### Return type

**CreateListingByIdResponse**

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

# **create_listing_check_duplicate**
> CreateListingCheckDuplicateResponse create_listing_check_duplicate()

Check whether the seller already owns something matching this title/photo, and what to do about it.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.create_listing_check_duplicate_request import CreateListingCheckDuplicateRequest
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_check_duplicate_response import CreateListingCheckDuplicateResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    create_listing_check_duplicate_request = CreateListingCheckDuplicateRequest(
        title="title_example",
        images=[
            "images_example",
        ],
        size="size_example",
    ) # CreateListingCheckDuplicateRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Check whether the seller already owns something matching this title/photo, and what to do about it.
        api_response = api_instance.create_listing_check_duplicate(create_listing_check_duplicate_request=create_listing_check_duplicate_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_check_duplicate: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_listing_check_duplicate_request** | **CreateListingCheckDuplicateRequest**|  | [optional]

### Return type

**CreateListingCheckDuplicateResponse**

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

# **create_listing_combine**
> CreateListingCombineResponse create_listing_combine(create_listing_merge_request)

Combine duplicate listings into one: sums their stock, delists and archives the rest.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_merge_request import CreateListingMergeRequest
from crossly.model.listing.create_listing_combine_response import CreateListingCombineResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    create_listing_merge_request = CreateListingMergeRequest(
        keep_listing_id="keep_listing_id_example",
        merge_listing_ids=[
            "merge_listing_ids_example",
        ],
    ) # CreateListingMergeRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Combine duplicate listings into one: sums their stock, delists and archives the rest.
        api_response = api_instance.create_listing_combine(create_listing_merge_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_combine: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_listing_merge_request** | **CreateListingMergeRequest**|  |

### Return type

**CreateListingCombineResponse**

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

# **create_listing_discrepancy_resolve**
> CreateListingDiscrepancyResolveResponse create_listing_discrepancy_resolve(id, discrepancy_id, create_listing_discrepancy_resolve_request)

Resolve a detected marketplace-drift discrepancy: accept the platform value, push ours back, relist to apply it, or dismiss.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.create_listing_discrepancy_resolve_response import CreateListingDiscrepancyResolveResponse
from crossly.model.listing.create_listing_discrepancy_resolve_request import CreateListingDiscrepancyResolveRequest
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
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 
    discrepancy_id = "discrepancyId_example" # str | 
    create_listing_discrepancy_resolve_request = CreateListingDiscrepancyResolveRequest(
        action="relist",
    ) # CreateListingDiscrepancyResolveRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Resolve a detected marketplace-drift discrepancy: accept the platform value, push ours back, relist to apply it, or dismiss.
        api_response = api_instance.create_listing_discrepancy_resolve(id, discrepancy_id, create_listing_discrepancy_resolve_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_discrepancy_resolve: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **discrepancy_id** | **str**|  |
 **create_listing_discrepancy_resolve_request** | **CreateListingDiscrepancyResolveRequest**|  |

### Return type

**CreateListingDiscrepancyResolveResponse**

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

# **create_listing_import_by_url**
> CreateListingImportByUrlResponse create_listing_import_by_url(id, create_listing_import_by_url_request)

Attach a real platform listing to this listing by pasting its live URL.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.create_listing_import_by_url_request import CreateListingImportByUrlRequest
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_import_by_url_response import CreateListingImportByUrlResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 
    create_listing_import_by_url_request = CreateListingImportByUrlRequest(
        platform="platform_example",
        url="url_example",
        account_slot=3.14,
    ) # CreateListingImportByUrlRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Attach a real platform listing to this listing by pasting its live URL.
        api_response = api_instance.create_listing_import_by_url(id, create_listing_import_by_url_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_import_by_url: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_listing_import_by_url_request** | **CreateListingImportByUrlRequest**|  |

### Return type

**CreateListingImportByUrlResponse**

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

# **create_listing_magic_fill**
> CreateListingMagicFillResponse create_listing_magic_fill(id, create_listing_magic_fill_request)

Auto-fill empty fields on one platform tab from the master listing + AI/deterministic taxonomy resolution.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.create_listing_magic_fill_response import CreateListingMagicFillResponse
from crossly.model.listing.create_listing_magic_fill_request import CreateListingMagicFillRequest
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
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 
    create_listing_magic_fill_request = CreateListingMagicFillRequest(
        platform="platform_example",
        note="note_example",
    ) # CreateListingMagicFillRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Auto-fill empty fields on one platform tab from the master listing + AI/deterministic taxonomy resolution.
        api_response = api_instance.create_listing_magic_fill(id, create_listing_magic_fill_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_magic_fill: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_listing_magic_fill_request** | **CreateListingMagicFillRequest**|  |

### Return type

**CreateListingMagicFillResponse**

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

# **create_listing_merge**
> CreateListingMergeResponse create_listing_merge(create_listing_merge_request)

Merge the same item listed on different marketplaces into one listing; all stay live.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_merge_response import CreateListingMergeResponse
from crossly.model.listing.create_listing_merge_request import CreateListingMergeRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    create_listing_merge_request = CreateListingMergeRequest(
        keep_listing_id="keep_listing_id_example",
        merge_listing_ids=[
            "merge_listing_ids_example",
        ],
    ) # CreateListingMergeRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Merge the same item listed on different marketplaces into one listing; all stay live.
        api_response = api_instance.create_listing_merge(create_listing_merge_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_merge: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_listing_merge_request** | **CreateListingMergeRequest**|  |

### Return type

**CreateListingMergeResponse**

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

# **create_listing_tag_bulk**
> CreateListingTagBulkResponse create_listing_tag_bulk(create_listing_tag_bulk_request)

Add and/or remove tags on many listings (yours only; max 30 tags a listing, 40 chars a tag). `dryRun` reports what would change.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.create_listing_tag_bulk_request import CreateListingTagBulkRequest
from crossly.model.listing.create_listing_tag_bulk_response import CreateListingTagBulkResponse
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
    api_instance = listings_api.ListingsApi(api_client)
    create_listing_tag_bulk_request = CreateListingTagBulkRequest(
        listing_ids=[
            "listing_ids_example",
        ],
        add=[
            "add_example",
        ],
        remove=[
            "remove_example",
        ],
        dry_run=True,
    ) # CreateListingTagBulkRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Add and/or remove tags on many listings (yours only; max 30 tags a listing, 40 chars a tag). `dryRun` reports what would change.
        api_response = api_instance.create_listing_tag_bulk(create_listing_tag_bulk_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_tag_bulk: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_listing_tag_bulk_request** | **CreateListingTagBulkRequest**|  |

### Return type

**CreateListingTagBulkResponse**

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

# **create_listing_tag_rename**
> CreateListingTagRenameResponse create_listing_tag_rename(create_listing_tag_rename_request)

Rename a tag on every listing; merges into `to` when it already exists.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.create_listing_tag_rename_response import CreateListingTagRenameResponse
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_tag_rename_request import CreateListingTagRenameRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    create_listing_tag_rename_request = CreateListingTagRenameRequest(
        _from="_from_example",
        to="to_example",
    ) # CreateListingTagRenameRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Rename a tag on every listing; merges into `to` when it already exists.
        api_response = api_instance.create_listing_tag_rename(create_listing_tag_rename_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_tag_rename: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_listing_tag_rename_request** | **CreateListingTagRenameRequest**|  |

### Return type

**CreateListingTagRenameResponse**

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

# **create_live_stream**
> LiveStreamResponse create_live_stream(create_live_stream_request)

Schedule a live show: title, start time, optional cover, category and the listings to feature (becomes the lineup, in order).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.common.live_stream_response import LiveStreamResponse
from crossly.model.live.create_live_stream_request import CreateLiveStreamRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    create_live_stream_request = CreateLiveStreamRequest(
        title="title_example",
        scheduled_at="scheduled_at_example",
        description="description_example",
        cover_image_url="cover_image_url_example",
        category="category_example",
        platform_listing_ids=[
            "platform_listing_ids_example",
        ],
    ) # CreateLiveStreamRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Schedule a live show: title, start time, optional cover, category and the listings to feature (becomes the lineup, in order).
        api_response = api_instance.create_live_stream(create_live_stream_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_live_stream: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_live_stream_request** | **CreateLiveStreamRequest**|  |

### Return type

**LiveStreamResponse**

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

# **create_live_stream_connection**
> CreateLiveStreamConnectionResponse create_live_stream_connection(id)

The show’s video connection, minted on first call and identical after: RTMP(S) server + stream key, SRT URL, WHIP URL for browser publishing (null where the ingest has none) and the HLS playback URL. configured=false (with a reason) when the deployment has no streaming provider.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.live.create_live_stream_connection_response import CreateLiveStreamConnectionResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # The show’s video connection, minted on first call and identical after: RTMP(S) server + stream key, SRT URL, WHIP URL for browser publishing (null where the ingest has none) and the HLS playback URL. configured=false (with a reason) when the deployment has no streaming provider.
        api_response = api_instance.create_live_stream_connection(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_live_stream_connection: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**CreateLiveStreamConnectionResponse**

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

# **create_live_stream_connection_rotate**
> CreateLiveStreamConnectionResponse create_live_stream_connection_rotate(id)

Replace the show’s stream key (e.g. after it was shown on screen). Refused while the show is live.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.live.create_live_stream_connection_response import CreateLiveStreamConnectionResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Replace the show’s stream key (e.g. after it was shown on screen). Refused while the show is live.
        api_response = api_instance.create_live_stream_connection_rotate(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_live_stream_connection_rotate: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**CreateLiveStreamConnectionResponse**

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

# **create_live_stream_end**
> LiveStreamResponse create_live_stream_end(id)

End the show. Idempotent.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.common.live_stream_response import LiveStreamResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # End the show. Idempotent.
        api_response = api_instance.create_live_stream_end(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_live_stream_end: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**LiveStreamResponse**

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

# **create_live_stream_pin_launch**
> OkResponse create_live_stream_pin_launch(id)

Pin one of your live NFT launches on your live show; viewers mint it from the stream. Returns `{ ok }`.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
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
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Pin one of your live NFT launches on your live show; viewers mint it from the stream. Returns `{ ok }`.
        api_response = api_instance.create_live_stream_pin_launch(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_live_stream_pin_launch: %s\n" % e)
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

# **create_live_stream_start**
> LiveStreamResponse create_live_stream_start(id)

Go live: the show’s status becomes live and followers are notified once. Idempotent while live; refused once ended.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.common.live_stream_response import LiveStreamResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Go live: the show’s status becomes live and followers are notified once. Idempotent while live; refused once ended.
        api_response = api_instance.create_live_stream_start(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_live_stream_start: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**LiveStreamResponse**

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

# **create_passport**
> PassportResponse create_passport(create_passport_request)

Register a product passport for a Crossly listing or an inventory item you sell, optionally bound to an NFC tag UID (hex). Active at once. Returns the URL to write to the NFC tag or print as a QR; ownership then follows the item’s sales. For several items with photos and labels, use the drafts flow (POST /passports/drafts).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.passport_response import PassportResponse
from crossly.model.common.error import Error
from crossly.model.passport.create_passport_request import CreatePassportRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    create_passport_request = CreatePassportRequest(
        platform_listing_id="platform_listing_id_example",
        inventory_item_id="inventory_item_id_example",
        tag_uid="tag_uid_example",
    ) # CreatePassportRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Register a product passport for a Crossly listing or an inventory item you sell, optionally bound to an NFC tag UID (hex). Active at once. Returns the URL to write to the NFC tag or print as a QR; ownership then follows the item’s sales. For several items with photos and labels, use the drafts flow (POST /passports/drafts).
        api_response = api_instance.create_passport(create_passport_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_passport: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_passport_request** | **CreatePassportRequest**|  |

### Return type

**PassportResponse**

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

# **create_passport_draft**
> PassportDraftResponse create_passport_draft()

Start a passport draft for up to 100 inventory items (or Crossly listings): one draft passport per item with its code reserved. Items whose every unit already has a passport come back in skipped.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.common.passport_draft_response import PassportDraftResponse
from crossly.model.passport.create_passport_draft_request import CreatePassportDraftRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    create_passport_draft_request = CreatePassportDraftRequest(
        inventory_item_ids=[
            "inventory_item_ids_example",
        ],
        platform_listing_ids=[
            "platform_listing_ids_example",
        ],
    ) # CreatePassportDraftRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Start a passport draft for up to 100 inventory items (or Crossly listings): one draft passport per item with its code reserved. Items whose every unit already has a passport come back in skipped.
        api_response = api_instance.create_passport_draft(create_passport_draft_request=create_passport_draft_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_passport_draft: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_passport_draft_request** | **CreatePassportDraftRequest**|  | [optional]

### Return type

**PassportDraftResponse**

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

# **create_passport_draft_activate**
> PassportDraftResponse create_passport_draft_activate(id)

Activate every passport of a draft: their pages open for anyone who scans the tag or QR. Closes the draft’s capture link.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.common.passport_draft_response import PassportDraftResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Activate every passport of a draft: their pages open for anyone who scans the tag or QR. Closes the draft’s capture link.
        api_response = api_instance.create_passport_draft_activate(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_passport_draft_activate: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**PassportDraftResponse**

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

# **create_passport_draft_capture_link**
> CreatePassportDraftCaptureLinkResponse create_passport_draft_capture_link(id)

A link (and its QR as SVG) any phone opens with no sign-in to add photos, serials and NFC tags to this draft. Open 30 minutes after its last use, 4 hours at most; minting a new one closes the old.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.passport.create_passport_draft_capture_link_response import CreatePassportDraftCaptureLinkResponse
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
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # A link (and its QR as SVG) any phone opens with no sign-in to add photos, serials and NFC tags to this draft. Open 30 minutes after its last use, 4 hours at most; minting a new one closes the old.
        api_response = api_instance.create_passport_draft_capture_link(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_passport_draft_capture_link: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**CreatePassportDraftCaptureLinkResponse**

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

# **create_passport_print**
> CreatePassportPrintResponse create_passport_print()

Print passport labels: sent to your printer agent (the Crossly desktop app includes one) when it is online and prints the template, else a signed PDF link with the reason. Templates: sticker-2in, sticker-1in, label-4x6, hang-tag, sheet-letter, sheet-a4, transfer-card.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.passport.create_passport_print_request import CreatePassportPrintRequest
from crossly.model.passport.create_passport_print_response import CreatePassportPrintResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    create_passport_print_request = CreatePassportPrintRequest(
        passport_ids=[
            "passport_ids_example",
        ],
        template="template_example",
        agent_id="agent_id_example",
        printer_name="printer_name_example",
        copies=3.14,
        pdf_only=True,
    ) # CreatePassportPrintRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Print passport labels: sent to your printer agent (the Crossly desktop app includes one) when it is online and prints the template, else a signed PDF link with the reason. Templates: sticker-2in, sticker-1in, label-4x6, hang-tag, sheet-letter, sheet-a4, transfer-card.
        api_response = api_instance.create_passport_print(create_passport_print_request=create_passport_print_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_passport_print: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_passport_print_request** | **CreatePassportPrintRequest**|  | [optional]

### Return type

**CreatePassportPrintResponse**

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

# **create_passport_revoke**
> PassportResponse create_passport_revoke(id)

Revoke a passport (a lost or misprinted tag). Refused once the item has sold — the passport is then part of its history.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.passport_response import PassportResponse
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
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Revoke a passport (a lost or misprinted tag). Refused once the item has sold — the passport is then part of its history.
        api_response = api_instance.create_passport_revoke(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_passport_revoke: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**PassportResponse**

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

# **create_passport_tag**
> PassportResponse create_passport_tag(id, create_passport_tag_request)

Bind (or re-bind) a passport to the NFC tag you wrote its nfcUrl to: the tag UID (hex), and whether you locked the tag read-only. Refused once the item has sold, for a locked tag, or a tag already on another item.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.passport_response import PassportResponse
from crossly.model.common.error import Error
from crossly.model.passport.create_passport_tag_request import CreatePassportTagRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 
    create_passport_tag_request = CreatePassportTagRequest(
        tag_uid="tag_uid_example",
        locked=True,
        written=True,
    ) # CreatePassportTagRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Bind (or re-bind) a passport to the NFC tag you wrote its nfcUrl to: the tag UID (hex), and whether you locked the tag read-only. Refused once the item has sold, for a locked tag, or a tag already on another item.
        api_response = api_instance.create_passport_tag(id, create_passport_tag_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_passport_tag: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_passport_tag_request** | **CreatePassportTagRequest**|  |

### Return type

**PassportResponse**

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

# **create_rental_bulk_rentable**
> CreateRentalBulkRentableResponse create_rental_bulk_rentable(create_rental_bulk_rentable_request)

Make up to 200 Crossly listings rentable with the same options (a day rate, or a share of each price).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.rental.create_rental_bulk_rentable_request import CreateRentalBulkRentableRequest
from crossly.model.common.error import Error
from crossly.model.rental.create_rental_bulk_rentable_response import CreateRentalBulkRentableResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    create_rental_bulk_rentable_request = CreateRentalBulkRentableRequest(
        listing_ids=[
            "listing_ids_example",
        ],
        options={
            "key": None,
        },
        percent_of_price_bps=3.14,
    ) # CreateRentalBulkRentableRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Make up to 200 Crossly listings rentable with the same options (a day rate, or a share of each price).
        api_response = api_instance.create_rental_bulk_rentable(create_rental_bulk_rentable_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_rental_bulk_rentable: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_rental_bulk_rentable_request** | **CreateRentalBulkRentableRequest**|  |

### Return type

**CreateRentalBulkRentableResponse**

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

# **create_shop_limit_request**
> CreateShopLimitRequestResponse create_shop_limit_request(create_shop_limit_request_request)

Ask for a higher Crossly Shop selling limit.

One pending request at a time (409 otherwise). Approved on the spot when your last 90 days are clean (no auto-cancelled orders, disputes lost or chargebacks lost) and every number asked is at most twice your current limit; otherwise Crossly staff review it. `valueCents` is US cents.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.shop.create_shop_limit_request_response import CreateShopLimitRequestResponse
from crossly.model.shop.create_shop_limit_request_request import CreateShopLimitRequestRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    create_shop_limit_request_request = CreateShopLimitRequestRequest(
        listings=0,
        value_cents=0,
        reason="reason_example",
    ) # CreateShopLimitRequestRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Ask for a higher Crossly Shop selling limit.
        api_response = api_instance.create_shop_limit_request(create_shop_limit_request_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_shop_limit_request: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_shop_limit_request_request** | **CreateShopLimitRequestRequest**|  |

### Return type

**CreateShopLimitRequestResponse**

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

# **create_story**
> CreateStoryResponse create_story(create_story_request)

Share a story: 1–10 slides played in order. Each slide is a photo or video plus optional overlays (positions are fractions of the 9:16 frame). Listing stickers must be your own Crossly listings and also tag the slide; @mentions must be real shops. audience: everyone | followers; expiresInHours: 6, 12, 24 or 48.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.common.create_story_response import CreateStoryResponse
from crossly.model.common.create_story_request import CreateStoryRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    create_story_request = CreateStoryRequest(
        slides=[
            CreateStoryRequestSlides(
                media_url="media_url_example",
                media_kind="image",
                caption="caption_example",
                tagged_listing_ids=[
                    "tagged_listing_ids_example",
                ],
                overlays=[
                    None,
                ],
                fit="cover",
                media_transform=ListStorefrontHighlightsItemItemsMediaTransform(
                    scale=3.14,
                    x=3.14,
                    y=3.14,
                ),
            ),
        ],
        audience="followers",
        expires_in_hours=3.14,
    ) # CreateStoryRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Share a story: 1–10 slides played in order. Each slide is a photo or video plus optional overlays (positions are fractions of the 9:16 frame). Listing stickers must be your own Crossly listings and also tag the slide; @mentions must be real shops. audience: everyone | followers; expiresInHours: 6, 12, 24 or 48.
        api_response = api_instance.create_story(create_story_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_story: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_story_request** | **CreateStoryRequest**|  |

### Return type

**CreateStoryResponse**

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

# **create_variation_group**
> CreateVariationGroupResponse create_variation_group(create_variation_group_request)

Group listings you already have: a variation (one product, an axis such as Size) or a purchase-rule group (\"buy any 3\").

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.variation.create_variation_group_request import CreateVariationGroupRequest
from crossly.model.common.error import Error
from crossly.model.variation.create_variation_group_response import CreateVariationGroupResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    create_variation_group_request = CreateVariationGroupRequest(
        members=[
            CreateVariationGroupRequestMembers(
                listing_id="listing_id_example",
                axis_value="axis_value_example",
                options={
                    "key": None,
                },
            ),
        ],
        kind="variation",
        title="title_example",
        axis_name="axis_name_example",
        axes=[
            CreateVariationGroupGenerateMatrixRequestAxes(
                name="name_example",
                values=[
                    "values_example",
                ],
            ),
        ],
        rule=CreateVariationGroupRequestRule(
            min_qty=3.14,
            min_spend_cents=3.14,
            note="note_example",
            allow_pair_with_any_item=True,
        ),
    ) # CreateVariationGroupRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Group listings you already have: a variation (one product, an axis such as Size) or a purchase-rule group (\"buy any 3\").
        api_response = api_instance.create_variation_group(create_variation_group_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_variation_group: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_variation_group_request** | **CreateVariationGroupRequest**|  |

### Return type

**CreateVariationGroupResponse**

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

# **create_variation_group_generate**
> CreateVariationGroupGenerateResponse create_variation_group_generate(create_variation_group_generate_request)

Turn one listing into a variation group: each new value becomes its own listing (a copy, with its own price, quantity and SKU) and all of them one group.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.variation.create_variation_group_generate_request import CreateVariationGroupGenerateRequest
from crossly.model.variation.create_variation_group_generate_response import CreateVariationGroupGenerateResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    create_variation_group_generate_request = CreateVariationGroupGenerateRequest(
        source_listing_id="source_listing_id_example",
        axis_name="axis_name_example",
        source_value="source_value_example",
        options=[
            CreateVariationGroupGenerateRequestOptions(
                value="value_example",
                price=3.14,
                quantity=3.14,
                sku="sku_example",
            ),
        ],
    ) # CreateVariationGroupGenerateRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Turn one listing into a variation group: each new value becomes its own listing (a copy, with its own price, quantity and SKU) and all of them one group.
        api_response = api_instance.create_variation_group_generate(create_variation_group_generate_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_variation_group_generate: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_variation_group_generate_request** | **CreateVariationGroupGenerateRequest**|  |

### Return type

**CreateVariationGroupGenerateResponse**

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

# **create_variation_group_generate_matrix**
> CreateVariationGroupGenerateMatrixResponse create_variation_group_generate_matrix(create_variation_group_generate_matrix_request)

Turn one listing into a variation group over up to three axes (Size × Color): each other cell is a listing you already have (listingId) or a new copy of this one with its own price, quantity and SKU.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.variation.create_variation_group_generate_matrix_response import CreateVariationGroupGenerateMatrixResponse
from crossly.model.variation.create_variation_group_generate_matrix_request import CreateVariationGroupGenerateMatrixRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    create_variation_group_generate_matrix_request = CreateVariationGroupGenerateMatrixRequest(
        source_listing_id="source_listing_id_example",
        axes=[
            CreateVariationGroupGenerateMatrixRequestAxes(
                name="name_example",
                values=[
                    "values_example",
                ],
            ),
        ],
        source_options={
            "key": None,
        },
        cells=[
            CreateVariationGroupGenerateMatrixRequestCells(
                options={
                    "key": None,
                },
                listing_id="listing_id_example",
                price=3.14,
                quantity=3.14,
                sku="sku_example",
            ),
        ],
    ) # CreateVariationGroupGenerateMatrixRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Turn one listing into a variation group over up to three axes (Size × Color): each other cell is a listing you already have (listingId) or a new copy of this one with its own price, quantity and SKU.
        api_response = api_instance.create_variation_group_generate_matrix(create_variation_group_generate_matrix_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_variation_group_generate_matrix: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_variation_group_generate_matrix_request** | **CreateVariationGroupGenerateMatrixRequest**|  |

### Return type

**CreateVariationGroupGenerateMatrixResponse**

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

# **create_variation_group_publish**
> CreateVariationGroupPublishResponse create_variation_group_publish(id, create_variation_group_publish_request)

Publish a variation group per platform: one listing with a variation picker where the platform supports it (eBay, Shopify, Etsy), one per option elsewhere. Each platform reports its own outcome.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.variation.create_variation_group_publish_response import CreateVariationGroupPublishResponse
from crossly.model.common.error import Error
from crossly.model.variation.create_variation_group_publish_request import CreateVariationGroupPublishRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 
    create_variation_group_publish_request = CreateVariationGroupPublishRequest(
        platforms=[
            "platforms_example",
        ],
        account_slot=3.14,
    ) # CreateVariationGroupPublishRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Publish a variation group per platform: one listing with a variation picker where the platform supports it (eBay, Shopify, Etsy), one per option elsewhere. Each platform reports its own outcome.
        api_response = api_instance.create_variation_group_publish(id, create_variation_group_publish_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_variation_group_publish: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_variation_group_publish_request** | **CreateVariationGroupPublishRequest**|  |

### Return type

**CreateVariationGroupPublishResponse**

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

# **create_video_studio_finalize**
> CreateVideoStudioFinalizeResponse create_video_studio_finalize()

Check an uploaded listing video (exists, MP4, size) and, with listingId, set it as that listing's video.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.video.create_video_studio_finalize_response import CreateVideoStudioFinalizeResponse
from crossly.model.video.create_video_studio_finalize_request import CreateVideoStudioFinalizeRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    create_video_studio_finalize_request = CreateVideoStudioFinalizeRequest(
        object_key="object_key_example",
        listing_id="listing_id_example",
        width=3.14,
        height=3.14,
        job_id="job_id_example",
        credits=3.14,
    ) # CreateVideoStudioFinalizeRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Check an uploaded listing video (exists, MP4, size) and, with listingId, set it as that listing's video.
        api_response = api_instance.create_video_studio_finalize(create_video_studio_finalize_request=create_video_studio_finalize_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_video_studio_finalize: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_video_studio_finalize_request** | **CreateVideoStudioFinalizeRequest**|  | [optional]

### Return type

**CreateVideoStudioFinalizeResponse**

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

# **create_video_studio_upload_url**
> CreateVideoStudioUploadUrlResponse create_video_studio_upload_url()

Presign an R2 PUT (video/mp4, 15 min) for a listing video; finalize it after the upload.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.video.create_video_studio_upload_url_response import CreateVideoStudioUploadUrlResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Presign an R2 PUT (video/mp4, 15 min) for a listing video; finalize it after the upload.
        api_response = api_instance.create_video_studio_upload_url()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_video_studio_upload_url: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**CreateVideoStudioUploadUrlResponse**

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

# **delete_event**
> DeleteEventResponse delete_event(id)

Delete a draft, or cancel a published event (its page then says it was called off).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.event.delete_event_response import DeleteEventResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Delete a draft, or cancel a published event (its page then says it was called off).
        api_response = api_instance.delete_event(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->delete_event: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**DeleteEventResponse**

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

# **delete_listing**
> DeleteListingResponse delete_listing(id)

Delist a listing (optionally narrowed to specific platforms via ?platforms=).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.listing.delete_listing_response import DeleteListingResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 
    platforms = "platforms_example" # str | Comma-separated platform slugs to limit the delist fan-out. (optional)
    platform_listing_ids = "platformListingIds_example" # str | Comma-separated platform listing ids — end only those copies (e.g. one eBay site's copy). (optional)

    # example passing only required values which don't have defaults set
    try:
        # Delist a listing (optionally narrowed to specific platforms via ?platforms=).
        api_response = api_instance.delete_listing(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->delete_listing: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Delist a listing (optionally narrowed to specific platforms via ?platforms=).
        api_response = api_instance.delete_listing(id, platforms=platforms, platform_listing_ids=platform_listing_ids)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->delete_listing: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **platforms** | **str**| Comma-separated platform slugs to limit the delist fan-out. | [optional]
 **platform_listing_ids** | **str**| Comma-separated platform listing ids — end only those copies (e.g. one eBay site&#39;s copy). | [optional]

### Return type

**DeleteListingResponse**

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

# **delete_listing_tag**
> UpdatedResponse delete_listing_tag(tag)

Remove a tag (any case) from every listing.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.common.updated_response import UpdatedResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    tag = "tag_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Remove a tag (any case) from every listing.
        api_response = api_instance.delete_listing_tag(tag)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->delete_listing_tag: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tag** | **str**|  |

### Return type

**UpdatedResponse**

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

# **delete_live_stream_pin_launch**
> OkResponse delete_live_stream_pin_launch(id)

Unpin the launch from your live show. Returns `{ ok }`.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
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
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Unpin the launch from your live show. Returns `{ ok }`.
        api_response = api_instance.delete_live_stream_pin_launch(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->delete_live_stream_pin_launch: %s\n" % e)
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

# **delete_rental_offer**
> UpdateGroupBuyResponse delete_rental_offer(platform_listing_id)

Stop offering a listing for rent (existing bookings stand).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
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
    api_instance = listings_api.ListingsApi(api_client)
    platform_listing_id = "platformListingId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Stop offering a listing for rent (existing bookings stand).
        api_response = api_instance.delete_rental_offer(platform_listing_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->delete_rental_offer: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **platform_listing_id** | **str**|  |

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

# **delete_story**
> DeleteStoryResponse delete_story(id)

Take one story slide down before it expires.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.common.delete_story_response import DeleteStoryResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Take one story slide down before it expires.
        api_response = api_instance.delete_story(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->delete_story: %s\n" % e)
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

# **delete_variation_group**
> UpdateGroupBuyResponse delete_variation_group(id)

Dissolve a group. Its options stay as ordinary listings.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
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
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Dissolve a group. Its options stay as ordinary listings.
        api_response = api_instance.delete_variation_group(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->delete_variation_group: %s\n" % e)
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

# **get_event**
> EventResponse get_event(id)

One of your events.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.common.event_response import EventResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # One of your events.
        api_response = api_instance.get_event(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->get_event: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**EventResponse**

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

# **get_event_analytic**
> GetEventAnalyticResponse get_event_analytic(id)

Views, RSVPs, and what the linked listings sold on Crossly during the event (orders, units, revenue in cents).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.event.get_event_analytic_response import GetEventAnalyticResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Views, RSVPs, and what the linked listings sold on Crossly during the event (orders, units, revenue in cents).
        api_response = api_instance.get_event_analytic(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->get_event_analytic: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetEventAnalyticResponse**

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

# **get_listing**
> GetListingResponse get_listing(id)

Get one listing with its platform rows.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.get_listing_response import GetListingResponse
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
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Get one listing with its platform rows.
        api_response = api_instance.get_listing(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->get_listing: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetListingResponse**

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

# **get_listing_facet**
> GetListingFacetResponse get_listing_facet()

Distinct brands + categories across listings + inventory.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.get_listing_facet_response import GetListingFacetResponse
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
    api_instance = listings_api.ListingsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Distinct brands + categories across listings + inventory.
        api_response = api_instance.get_listing_facet()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->get_listing_facet: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetListingFacetResponse**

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

# **get_listing_readiness**
> GetListingReadinessResponse get_listing_readiness(id)

Check whether a listing has everything each marketplace requires before publishing.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.listing.get_listing_readiness_response import GetListingReadinessResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 
    platforms = "platforms_example" # str | Comma-separated platform ids. (optional)

    # example passing only required values which don't have defaults set
    try:
        # Check whether a listing has everything each marketplace requires before publishing.
        api_response = api_instance.get_listing_readiness(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->get_listing_readiness: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Check whether a listing has everything each marketplace requires before publishing.
        api_response = api_instance.get_listing_readiness(id, platforms=platforms)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->get_listing_readiness: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **platforms** | **str**| Comma-separated platform ids. | [optional]

### Return type

**GetListingReadinessResponse**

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

# **get_listing_sku_exist**
> GetListingSkuExistResponse get_listing_sku_exist(sku)

Check whether a SKU is already used by one of this user's items.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.get_listing_sku_exist_response import GetListingSkuExistResponse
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
    api_instance = listings_api.ListingsApi(api_client)
    sku = "sku_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Check whether a SKU is already used by one of this user's items.
        api_response = api_instance.get_listing_sku_exist(sku)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->get_listing_sku_exist: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **sku** | **str**|  |

### Return type

**GetListingSkuExistResponse**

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

# **get_live_stream_recap**
> GetLiveStreamRecapResponse get_live_stream_recap(id)

The show’s numbers: duration, peak viewers, items sold and gross, tips, chat messages, auctions run, lineup size and the replay URL.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.live.get_live_stream_recap_response import GetLiveStreamRecapResponse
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
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # The show’s numbers: duration, peak viewers, items sold and gross, tips, chat messages, auctions run, lineup size and the replay URL.
        api_response = api_instance.get_live_stream_recap(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->get_live_stream_recap: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetLiveStreamRecapResponse**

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

# **get_passport**
> GetPassportResponse get_passport(id)

One passport: its item and every listing of it, the event history (created, printed, tag bound, transferred, claimed…), scans per day for 30 days, custody, grading.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.passport.get_passport_response import GetPassportResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # One passport: its item and every listing of it, the event history (created, printed, tag bound, transferred, claimed…), scans per day for 30 days, custody, grading.
        api_response = api_instance.get_passport(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->get_passport: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetPassportResponse**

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

# **get_passport_draft**
> PassportDraftResponse get_passport_draft(id)

A passport draft and its passports (photos, serial, tag and label state of each).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.common.passport_draft_response import PassportDraftResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # A passport draft and its passports (photos, serial, tag and label state of each).
        api_response = api_instance.get_passport_draft(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->get_passport_draft: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**PassportDraftResponse**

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

# **get_passport_print**
> GetPassportPrintResponse get_passport_print(job_id)

Where a passport print job sent to your agent is: queued, sent, done, failed, expired or duplicate.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.passport.get_passport_print_response import GetPassportPrintResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    job_id = "jobId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Where a passport print job sent to your agent is: queued, sent, done, failed, expired or duplicate.
        api_response = api_instance.get_passport_print(job_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->get_passport_print: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **job_id** | **str**|  |

### Return type

**GetPassportPrintResponse**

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

# **get_pricing_setting**
> GetPricingSettingResponse get_pricing_setting()

Selling options: own-price match (Crossly sells your items at your own lower price for the same item on another marketplace; dollar-priced copies only) and layaway (buyers may put items on layaway). Both on by default.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.get_pricing_setting_response import GetPricingSettingResponse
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
    api_instance = listings_api.ListingsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Selling options: own-price match (Crossly sells your items at your own lower price for the same item on another marketplace; dollar-priced copies only) and layaway (buyers may put items on layaway). Both on by default.
        api_response = api_instance.get_pricing_setting()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->get_pricing_setting: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetPricingSettingResponse**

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

# **get_pricing_sold_comp**
> GetPricingSoldCompResponse get_pricing_sold_comp()

What one catalog product (market_sku_id, in one condition) actually sold for across Crossly in the last 180 days: median, p25/p75, p10/p90 (null under 10 sales), sale count, last sold, and days from listing to sale (median, p25, p75). Pass marketSkuId (+ optional condition) or one of your listingIds. comps is null until there are 3+ sales from 2+ sellers; holdCode says why there is nothing (no_market_sku, mixed_inventory, below_privacy_floor) — the same reasons a sold_median reprice rule holds.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.common.get_pricing_sold_comp_response import GetPricingSoldCompResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    market_sku_id = "marketSkuId_example" # str |  (optional)
    condition = "condition_example" # str |  (optional)
    listing_id = "listingId_example" # str |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # What one catalog product (market_sku_id, in one condition) actually sold for across Crossly in the last 180 days: median, p25/p75, p10/p90 (null under 10 sales), sale count, last sold, and days from listing to sale (median, p25, p75). Pass marketSkuId (+ optional condition) or one of your listingIds. comps is null until there are 3+ sales from 2+ sellers; holdCode says why there is nothing (no_market_sku, mixed_inventory, below_privacy_floor) — the same reasons a sold_median reprice rule holds.
        api_response = api_instance.get_pricing_sold_comp(market_sku_id=market_sku_id, condition=condition, listing_id=listing_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->get_pricing_sold_comp: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **market_sku_id** | **str**|  | [optional]
 **condition** | **str**|  | [optional]
 **listing_id** | **str**|  | [optional]

### Return type

**GetPricingSoldCompResponse**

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

# **get_rental_policy**
> GetRentalPolicyResponse get_rental_policy()

The return and payment policies a rental inherits from Settings › Policies, resolved for the store (or for one listing with ?listingId): preset ids and names, the level each came from, the return line, protections, arrival photos, the deposit claim window in days, a required deposit in basis points, accepted methods, and editPath.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.rental.get_rental_policy_response import GetRentalPolicyResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    listing_id = "listingId_example" # str |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # The return and payment policies a rental inherits from Settings › Policies, resolved for the store (or for one listing with ?listingId): preset ids and names, the level each came from, the return line, protections, arrival photos, the deposit claim window in days, a required deposit in basis points, accepted methods, and editPath.
        api_response = api_instance.get_rental_policy(listing_id=listing_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->get_rental_policy: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **listing_id** | **str**|  | [optional]

### Return type

**GetRentalPolicyResponse**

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

# **get_rental_setting**
> GetRentalSettingResponse get_rental_setting()

The store’s rental defaults (every item inherits them) and its payout timing.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.rental.get_rental_setting_response import GetRentalSettingResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # The store’s rental defaults (every item inherits them) and its payout timing.
        api_response = api_instance.get_rental_setting()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->get_rental_setting: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetRentalSettingResponse**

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

# **get_shop_limit**
> GetShopLimitResponse get_shop_limit()

Your Crossly Shop selling limit: live listings and listed value, used of limit, per store, and the next step.

Per seller account, shared by all your stores. Counts live + scheduled Crossly Shop listings once each; value is the US-dollar shop price x quantity (an auction at max(start, reserve, buy-now)). Drafts, sold/ended listings and Trade Block posts are not counted, and selling frees space at once. `unlimited` is true for sandbox sellers.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.shop.get_shop_limit_response import GetShopLimitResponse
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
    api_instance = listings_api.ListingsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your Crossly Shop selling limit: live listings and listed value, used of limit, per store, and the next step.
        api_response = api_instance.get_shop_limit()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->get_shop_limit: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetShopLimitResponse**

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

# **get_stockx_catalog**
> GetStockxCatalogResponse get_stockx_catalog(q)

Search the StockX catalog (style code, SKU or words) to pick the product a StockX ask is on.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.stockx.get_stockx_catalog_response import GetStockxCatalogResponse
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
    api_instance = listings_api.ListingsApi(api_client)
    q = "q_example" # str | 
    page = 1 # int |  (optional)
    page_size = 1 # int |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Search the StockX catalog (style code, SKU or words) to pick the product a StockX ask is on.
        api_response = api_instance.get_stockx_catalog(q)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->get_stockx_catalog: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Search the StockX catalog (style code, SKU or words) to pick the product a StockX ask is on.
        api_response = api_instance.get_stockx_catalog(q, page=page, page_size=page_size)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->get_stockx_catalog: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **q** | **str**|  |
 **page** | **int**|  | [optional]
 **page_size** | **int**|  | [optional]

### Return type

**GetStockxCatalogResponse**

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

# **get_stockx_catalog_variant_market_data**
> GetStockxCatalogVariantMarketDataResponse get_stockx_catalog_variant_market_data(product_id, variant_id)

Lowest ask, highest bid and suggested prices for one StockX size.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.stockx.get_stockx_catalog_variant_market_data_response import GetStockxCatalogVariantMarketDataResponse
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
    api_instance = listings_api.ListingsApi(api_client)
    product_id = "productId_example" # str | 
    variant_id = "variantId_example" # str | 
    currency = "AEI" # str |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Lowest ask, highest bid and suggested prices for one StockX size.
        api_response = api_instance.get_stockx_catalog_variant_market_data(product_id, variant_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->get_stockx_catalog_variant_market_data: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Lowest ask, highest bid and suggested prices for one StockX size.
        api_response = api_instance.get_stockx_catalog_variant_market_data(product_id, variant_id, currency=currency)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->get_stockx_catalog_variant_market_data: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **product_id** | **str**|  |
 **variant_id** | **str**|  |
 **currency** | **str**|  | [optional]

### Return type

**GetStockxCatalogVariantMarketDataResponse**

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

# **list_event_attendees**
> ListEventAttendeesResponse list_event_attendees(id)

Who RSVPd: display name, avatar, going or interested, and when. No contact details.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.event.list_event_attendees_response import ListEventAttendeesResponse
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
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Who RSVPd: display name, avatar, going or interested, and when. No contact details.
        api_response = api_instance.list_event_attendees(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->list_event_attendees: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**ListEventAttendeesResponse**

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

# **list_events**
> ListEventsResponse list_events()

Your events (launches, sales, live shows, drops, meetups, pop-ups, workshops, parties): schedule, status, phase, and going/interested counts.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.event.list_events_response import ListEventsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your events (launches, sales, live shows, drops, meetups, pop-ups, workshops, parties): schedule, status, phase, and going/interested counts.
        api_response = api_instance.list_events()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->list_events: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListEventsResponse**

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

# **list_listing_ai_detections**
> ListListingAiDetectionsResponse list_listing_ai_detections(id)

Crossly's AI-image detections for a listing's photos.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.listing.list_listing_ai_detections_response import ListListingAiDetectionsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Crossly's AI-image detections for a listing's photos.
        api_response = api_instance.list_listing_ai_detections(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->list_listing_ai_detections: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**ListListingAiDetectionsResponse**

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

# **list_listing_discrepancies**
> ListListingDiscrepanciesResponse list_listing_discrepancies(id)

List detected marketplace-drift discrepancies for a listing.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.listing.list_listing_discrepancies_response import ListListingDiscrepanciesResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # List detected marketplace-drift discrepancies for a listing.
        api_response = api_instance.list_listing_discrepancies(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->list_listing_discrepancies: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**ListListingDiscrepanciesResponse**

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

# **list_listing_ids**
> ListListingIdsResponse list_listing_ids()

Filter listings → return matching id list (no pagination).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.listing.list_listing_ids_response import ListListingIdsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Filter listings → return matching id list (no pagination).
        api_response = api_instance.list_listing_ids()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->list_listing_ids: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListListingIdsResponse**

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

# **list_listing_tag_suggest**
> ListListingTagSuggestResponse list_listing_tag_suggest(listing_id)

Deterministic tag suggestions for one listing (brand, category, size, condition, colors, style tags, era words in the title); `known` = you already use the tag.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.listing.list_listing_tag_suggest_response import ListListingTagSuggestResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    listing_id = "listingId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Deterministic tag suggestions for one listing (brand, category, size, condition, colors, style tags, era words in the title); `known` = you already use the tag.
        api_response = api_instance.list_listing_tag_suggest(listing_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->list_listing_tag_suggest: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **listing_id** | **str**|  |

### Return type

**ListListingTagSuggestResponse**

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

# **list_listing_tags**
> ListListingTagsResponse list_listing_tags()

Your listing tags with how many listings carry each, most used first (case-insensitive; `q` filters).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.list_listing_tags_response import ListListingTagsResponse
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
    api_instance = listings_api.ListingsApi(api_client)
    q = "q_example" # str |  (optional)
    limit = 1 # int |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Your listing tags with how many listings carry each, most used first (case-insensitive; `q` filters).
        api_response = api_instance.list_listing_tags(q=q, limit=limit)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->list_listing_tags: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **q** | **str**|  | [optional]
 **limit** | **int**|  | [optional]

### Return type

**ListListingTagsResponse**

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

# **list_listings**
> ListListingsResponse list_listings()

List active platform listings.

Each row carries `pricing`: `avgAsking` (average price across its active marketplace rows, per-platform overrides and price rules applied) and `avgSale` (average price per unit sold, refunds netted), each `{ amount, currency, count }` or null. Never averaged across currencies.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.list_listings_response import ListListingsResponse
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
    api_instance = listings_api.ListingsApi(api_client)
    page = 1 # int |  (optional) if omitted the server will use the default value of 1
    limit = 25 # int |  (optional) if omitted the server will use the default value of 25
    platform = "platform_example" # str |  (optional)
    status = "status_example" # str |  (optional)
    sku = "sku_example" # str | Exact SKU match: look up the row a supplier product maps to. (optional)
    updated_since = dateutil_parser('1970-01-01T00:00:00.00Z') # datetime | Only rows created or changed at or after this time (ISO 8601), oldest change first. Poll with the updatedAt of the last row you saw. (optional)
    kind = "physical" # str | Physical goods or Web3 assets (NFT listings). Omit for both. (optional)
    tag = [
        "tag_example",
    ] # [str] | Only listings carrying ANY of these tags (case-insensitive): repeat `tag` or comma-separate. (optional)
    still_live = True # bool | Only listings still active on at least one marketplace. With status=sold: sold items still buyable somewhere (a delist failed, is pending or never ran). (optional)
    assignee = "assignee_example" # str | Work assignment: 'me' (your own seat), 'none' (unassigned), 'any' (assigned to someone) or a team member id. (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # List active platform listings.
        api_response = api_instance.list_listings(page=page, limit=limit, platform=platform, status=status, sku=sku, updated_since=updated_since, kind=kind, tag=tag, still_live=still_live, assignee=assignee)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->list_listings: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **page** | **int**|  | [optional] if omitted the server will use the default value of 1
 **limit** | **int**|  | [optional] if omitted the server will use the default value of 25
 **platform** | **str**|  | [optional]
 **status** | **str**|  | [optional]
 **sku** | **str**| Exact SKU match: look up the row a supplier product maps to. | [optional]
 **updated_since** | **datetime**| Only rows created or changed at or after this time (ISO 8601), oldest change first. Poll with the updatedAt of the last row you saw. | [optional]
 **kind** | **str**| Physical goods or Web3 assets (NFT listings). Omit for both. | [optional]
 **tag** | **[str]**| Only listings carrying ANY of these tags (case-insensitive): repeat &#x60;tag&#x60; or comma-separate. | [optional]
 **still_live** | **bool**| Only listings still active on at least one marketplace. With status&#x3D;sold: sold items still buyable somewhere (a delist failed, is pending or never ran). | [optional]
 **assignee** | **str**| Work assignment: &#39;me&#39; (your own seat), &#39;none&#39; (unassigned), &#39;any&#39; (assigned to someone) or a team member id. | [optional]

### Return type

**ListListingsResponse**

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

# **list_live_streams**
> ListLiveStreamsResponse list_live_streams()

Your live shows, newest scheduled first: status, cover, category, connection method and peak viewers.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.live.list_live_streams_response import ListLiveStreamsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your live shows, newest scheduled first: status, cover, category, connection method and peak viewers.
        api_response = api_instance.list_live_streams()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->list_live_streams: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListLiveStreamsResponse**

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

# **list_passport_events**
> ListPassportEventsResponse list_passport_events(id)

A passport’s event history, newest first (never a buyer or a price).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.passport.list_passport_events_response import ListPassportEventsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # A passport’s event history, newest first (never a buyer or a price).
        api_response = api_instance.list_passport_events(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->list_passport_events: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**ListPassportEventsResponse**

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

# **list_passport_print_targets**
> ListPassportPrintTargetsResponse list_passport_print_targets()

Your printer agents (online, printers, default) and the passport label templates each can print.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.passport.list_passport_print_targets_response import ListPassportPrintTargetsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your printer agents (online, printers, default) and the passport label templates each can print.
        api_response = api_instance.list_passport_print_targets()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->list_passport_print_targets: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListPassportPrintTargetsResponse**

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

# **list_passports**
> ListPassportsResponse list_passports()

Product passports you registered (optionally for one Crossly listing): the code and URL each tag carries.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.passport.list_passports_response import ListPassportsResponse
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
    api_instance = listings_api.ListingsApi(api_client)
    q = "q_example" # str |  (optional)
    status = "active" # str |  (optional)
    custody = "in_vault" # str |  (optional)
    tag = "none" # str |  (optional)
    printed = "no" # str |  (optional)
    item_id = "itemId_example" # str |  (optional)
    platform_listing_id = "platformListingId_example" # str |  (optional)
    cursor = "cursor_example" # str |  (optional)
    limit = 3.14 # float |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Product passports you registered (optionally for one Crossly listing): the code and URL each tag carries.
        api_response = api_instance.list_passports(q=q, status=status, custody=custody, tag=tag, printed=printed, item_id=item_id, platform_listing_id=platform_listing_id, cursor=cursor, limit=limit)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->list_passports: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **q** | **str**|  | [optional]
 **status** | **str**|  | [optional]
 **custody** | **str**|  | [optional]
 **tag** | **str**|  | [optional]
 **printed** | **str**|  | [optional]
 **item_id** | **str**|  | [optional]
 **platform_listing_id** | **str**|  | [optional]
 **cursor** | **str**|  | [optional]
 **limit** | **float**|  | [optional]

### Return type

**ListPassportsResponse**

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

# **list_rental_offers**
> ListRentalOffersResponse list_rental_offers()

What you offer for rent. Each offer carries `policy`: the return and payment policies it inherits from Settings › Policies, resolved (preset ids and names, the level they came from, protections, claim window, deposit, accepted methods, and editPath), with `returnPolicyOverride` when the offer writes its own return text.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.rental.list_rental_offers_response import ListRentalOffersResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # What you offer for rent. Each offer carries `policy`: the return and payment policies it inherits from Settings › Policies, resolved (preset ids and names, the level they came from, protections, claim window, deposit, accepted methods, and editPath), with `returnPolicyOverride` when the offer writes its own return text.
        api_response = api_instance.list_rental_offers()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->list_rental_offers: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListRentalOffersResponse**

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

# **list_stockx_catalog_variants**
> ListStockxCatalogVariantsResponse list_stockx_catalog_variants(product_id)

List the sizes (variants) of a StockX catalog product.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.stockx.list_stockx_catalog_variants_response import ListStockxCatalogVariantsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    product_id = "productId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # List the sizes (variants) of a StockX catalog product.
        api_response = api_instance.list_stockx_catalog_variants(product_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->list_stockx_catalog_variants: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **product_id** | **str**|  |

### Return type

**ListStockxCatalogVariantsResponse**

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

# **list_stories**
> ListStoriesResponse list_stories()

Your active story slides (newest run first, each run in play order), with their overlays: text, listing stickers, @mentions, links, emoji and drawing.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.list_stories_response import ListStoriesResponse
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
    api_instance = listings_api.ListingsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your active story slides (newest run first, each run in play order), with their overlays: text, listing stickers, @mentions, links, emoji and drawing.
        api_response = api_instance.list_stories()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->list_stories: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListStoriesResponse**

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

# **update_event**
> EventResponse update_event(id, update_event_request)

Edit an event. Omitted fields are unchanged; null clears.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.event.update_event_request import UpdateEventRequest
from crossly.model.common.event_response import EventResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 
    update_event_request = UpdateEventRequest(
        kind="sale",
        title="title_example",
        description="description_example",
        cover_image_url="cover_image_url_example",
        starts_at="starts_at_example",
        ends_at="ends_at_example",
        location_type="online",
        location_text="location_text_example",
        location_url="location_url_example",
        rsvp_enabled=True,
        capacity=3.14,
        listing_ids=[
            "listing_ids_example",
        ],
        live_stream_id="live_stream_id_example",
        drop_ref=TypeId2(
            type="brand",
            id="id_example",
        ),
        discount_code_id="discount_code_id_example",
        feature_on_storefront=True,
        notify_followers=True,
        world_config={
            "key": None,
        },
    ) # UpdateEventRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Edit an event. Omitted fields are unchanged; null clears.
        api_response = api_instance.update_event(id, update_event_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->update_event: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_event_request** | **UpdateEventRequest**|  |

### Return type

**EventResponse**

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

# **update_hotspot**
> UpdateHotspotResponse update_hotspot(update_hotspot_request)

Tag your listings at points on a story or lookbook photo (shop the look). Replaces that photo’s tags; at most 12.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.common.update_hotspot_response import UpdateHotspotResponse
from crossly.model.common.update_hotspot_request import UpdateHotspotRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    update_hotspot_request = UpdateHotspotRequest(
        target_type="story",
        target_id="target_id_example",
        spots=[
            UpdateHotspotRequestSpots(
                platform_listing_id="platform_listing_id_example",
                x=3.14,
                y=3.14,
                label="label_example",
            ),
        ],
    ) # UpdateHotspotRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Tag your listings at points on a story or lookbook photo (shop the look). Replaces that photo’s tags; at most 12.
        api_response = api_instance.update_hotspot(update_hotspot_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->update_hotspot: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_hotspot_request** | **UpdateHotspotRequest**|  |

### Return type

**UpdateHotspotResponse**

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

# **update_listing**
> UpdateListingResponse update_listing(id)

Edit a listing and fan out update jobs to existing platform listings.

The fields to change go in `changes` (a sparse object, e.g. `{ \"changes\": { \"price\": 24.99 } }`). `data` is accepted as an alias of `changes` (the name create and bulk create use); sending both is a 400. Omit `platforms` to push the edit everywhere the listing is live.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.update_listing_response import UpdateListingResponse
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
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Edit a listing and fan out update jobs to existing platform listings.
        api_response = api_instance.update_listing(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->update_listing: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**UpdateListingResponse**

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

# **update_listing_assignee**
> UpdateOrderAssigneeResponse update_listing_assignee()

Assign many listings to a teammate, round robin across several, or unassign them (null).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.order.update_order_assignee_response import UpdateOrderAssigneeResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Assign many listings to a teammate, round robin across several, or unassign them (null).
        api_response = api_instance.update_listing_assignee()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->update_listing_assignee: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**UpdateOrderAssigneeResponse**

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

# **update_listing_assignee_by_id**
> UpdateOrderAssigneeByIdResponse update_listing_assignee_by_id(id)

Assign one listing to a teammate, or unassign it (null).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.order.update_order_assignee_by_id_response import UpdateOrderAssigneeByIdResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Assign one listing to a teammate, or unassign it (null).
        api_response = api_instance.update_listing_assignee_by_id(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->update_listing_assignee_by_id: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**UpdateOrderAssigneeByIdResponse**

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

# **update_listing_custom**
> UpdateListingCustomResponse update_listing_custom(id, update_listing_custom_request)

Set a listing’s customs: HS code (6–10 digits), country of origin, and countries this item must not ship to on Crossly. Omitted fields are left alone; null (or [] for restrictedCountries) clears.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.update_listing_custom_response import UpdateListingCustomResponse
from crossly.model.common.error import Error
from crossly.model.listing.update_listing_custom_request import UpdateListingCustomRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 
    update_listing_custom_request = UpdateListingCustomRequest(
        hs_code="hs_code_example",
        country_of_origin="country_of_origin_example",
        restricted_countries=[
            "restricted_countries_example",
        ],
    ) # UpdateListingCustomRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Set a listing’s customs: HS code (6–10 digits), country of origin, and countries this item must not ship to on Crossly. Omitted fields are left alone; null (or [] for restrictedCountries) clears.
        api_response = api_instance.update_listing_custom(id, update_listing_custom_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->update_listing_custom: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_listing_custom_request** | **UpdateListingCustomRequest**|  |

### Return type

**UpdateListingCustomResponse**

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

# **update_listing_platform_listing**
> UpdateListingPlatformListingResponse update_listing_platform_listing(id, pl_id, update_listing_platform_listing_request)

Set one marketplace copy's price (e.g. the ebay.com copy of a listing also live on ebay.co.uk), in that copy's own currency.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.update_listing_platform_listing_response import UpdateListingPlatformListingResponse
from crossly.model.listing.update_listing_platform_listing_request import UpdateListingPlatformListingRequest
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
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 
    pl_id = "plId_example" # str | 
    update_listing_platform_listing_request = UpdateListingPlatformListingRequest(
        price=3.14,
    ) # UpdateListingPlatformListingRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Set one marketplace copy's price (e.g. the ebay.com copy of a listing also live on ebay.co.uk), in that copy's own currency.
        api_response = api_instance.update_listing_platform_listing(id, pl_id, update_listing_platform_listing_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->update_listing_platform_listing: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **pl_id** | **str**|  |
 **update_listing_platform_listing_request** | **UpdateListingPlatformListingRequest**|  |

### Return type

**UpdateListingPlatformListingResponse**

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

# **update_live_stream**
> LiveStreamResponse update_live_stream(id)

Edit a show that has not ended: title, description, cover, category, start time (not once live) or connection method (browser | phone | encoder).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.common.live_stream_response import LiveStreamResponse
from crossly.model.live.update_live_stream_request import UpdateLiveStreamRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 
    update_live_stream_request = UpdateLiveStreamRequest(
        title="title_example",
        description="description_example",
        cover_image_url="cover_image_url_example",
        category="category_example",
        scheduled_at="scheduled_at_example",
        connection_method="phone",
    ) # UpdateLiveStreamRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Edit a show that has not ended: title, description, cover, category, start time (not once live) or connection method (browser | phone | encoder).
        api_response = api_instance.update_live_stream(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->update_live_stream: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Edit a show that has not ended: title, description, cover, category, start time (not once live) or connection method (browser | phone | encoder).
        api_response = api_instance.update_live_stream(id, update_live_stream_request=update_live_stream_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->update_live_stream: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_live_stream_request** | **UpdateLiveStreamRequest**|  | [optional]

### Return type

**LiveStreamResponse**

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

# **update_live_stream_lineup**
> UpdateLiveStreamLineupResponse update_live_stream_lineup(id, update_live_stream_lineup_request)

Set a live show’s lineup: your Crossly listings, in the order you will sell them. Buyers see it before they join; a sale of a lineup item while the show is live is recorded at its replay moment.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.live.update_live_stream_lineup_response import UpdateLiveStreamLineupResponse
from crossly.model.live.update_live_stream_lineup_request import UpdateLiveStreamLineupRequest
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
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 
    update_live_stream_lineup_request = UpdateLiveStreamLineupRequest(
        platform_listing_ids=[
            "platform_listing_ids_example",
        ],
    ) # UpdateLiveStreamLineupRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Set a live show’s lineup: your Crossly listings, in the order you will sell them. Buyers see it before they join; a sale of a lineup item while the show is live is recorded at its replay moment.
        api_response = api_instance.update_live_stream_lineup(id, update_live_stream_lineup_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->update_live_stream_lineup: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_live_stream_lineup_request** | **UpdateLiveStreamLineupRequest**|  |

### Return type

**UpdateLiveStreamLineupResponse**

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

# **update_passport**
> UpdatePassportResponse update_passport(id)

Change what a passport says (title, condition, maker, year, materials, notes) or add photo URLs (photos append: a passport keeps the ones it was registered with).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.passport.update_passport_response import UpdatePassportResponse
from crossly.model.common.error import Error
from crossly.model.passport.update_passport_request import UpdatePassportRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 
    update_passport_request = UpdatePassportRequest(
        details=PassportResponseDataDetails(
            title="title_example",
            serial="serial_example",
            condition="condition_example",
            maker="maker_example",
            year="year_example",
            materials="materials_example",
            notes="notes_example",
        ),
        photos=[
            "photos_example",
        ],
    ) # UpdatePassportRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Change what a passport says (title, condition, maker, year, materials, notes) or add photo URLs (photos append: a passport keeps the ones it was registered with).
        api_response = api_instance.update_passport(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->update_passport: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Change what a passport says (title, condition, maker, year, materials, notes) or add photo URLs (photos append: a passport keeps the ones it was registered with).
        api_response = api_instance.update_passport(id, update_passport_request=update_passport_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->update_passport: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_passport_request** | **UpdatePassportRequest**|  | [optional]

### Return type

**UpdatePassportResponse**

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

# **update_passport_draft**
> PassportDraftResponse update_passport_draft(id)

Move a draft to a step, pick its label template, add items or remove draft passports.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.passport.update_passport_draft_request import UpdatePassportDraftRequest
from crossly.model.common.error import Error
from crossly.model.common.passport_draft_response import PassportDraftResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 
    update_passport_draft_request = UpdatePassportDraftRequest(
        step="items",
        template="template_example",
        add_item_ids=[
            "add_item_ids_example",
        ],
        remove_passport_ids=[
            "remove_passport_ids_example",
        ],
    ) # UpdatePassportDraftRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Move a draft to a step, pick its label template, add items or remove draft passports.
        api_response = api_instance.update_passport_draft(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->update_passport_draft: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Move a draft to a step, pick its label template, add items or remove draft passports.
        api_response = api_instance.update_passport_draft(id, update_passport_draft_request=update_passport_draft_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->update_passport_draft: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_passport_draft_request** | **UpdatePassportDraftRequest**|  | [optional]

### Return type

**PassportDraftResponse**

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

# **update_pricing_setting**
> GetPricingSettingResponse update_pricing_setting(update_pricing_setting_request)

Turn own-price match and/or layaway on or off for every one of your stores. One store: PUT /v1/storefronts/{id}/settings.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.get_pricing_setting_response import GetPricingSettingResponse
from crossly.model.common.error import Error
from crossly.model.common.update_pricing_setting_request import UpdatePricingSettingRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    update_pricing_setting_request = UpdatePricingSettingRequest(
        match_own_prices=True,
        accepts_layaway=True,
    ) # UpdatePricingSettingRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Turn own-price match and/or layaway on or off for every one of your stores. One store: PUT /v1/storefronts/{id}/settings.
        api_response = api_instance.update_pricing_setting(update_pricing_setting_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->update_pricing_setting: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_pricing_setting_request** | **UpdatePricingSettingRequest**|  |

### Return type

**GetPricingSettingResponse**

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

# **update_rental_offer**
> UpdateRentalOfferResponse update_rental_offer(platform_listing_id, update_rental_offer_request)

Offer a Crossly listing for rent: day rate, optional week rate, deposit, min/max days, turnaround buffer, rent-only (off sale while offered), seller approval, unavailable date ranges (blackoutRanges, inclusive YYYY-MM-DD) and a return policy. Keeps the listing’s own rental terms in step. Needs a ship-from address.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.rental.update_rental_offer_response import UpdateRentalOfferResponse
from crossly.model.common.error import Error
from crossly.model.rental.update_rental_offer_request import UpdateRentalOfferRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    platform_listing_id = "platformListingId_example" # str | 
    update_rental_offer_request = UpdateRentalOfferRequest(
        daily_cents=3.14,
        deposit_cents=3.14,
        min_days=3.14,
        max_days=3.14,
        buffer_days=3.14,
        weekly_cents=3.14,
        rent_only=True,
        require_approval=True,
        active=True,
        blackout_ranges=[
            StartEnd(
                start="start_example",
                end="end_example",
            ),
        ],
        return_policy="return_policy_example",
        options={
            "key": None,
        },
        quantity=3.14,
    ) # UpdateRentalOfferRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Offer a Crossly listing for rent: day rate, optional week rate, deposit, min/max days, turnaround buffer, rent-only (off sale while offered), seller approval, unavailable date ranges (blackoutRanges, inclusive YYYY-MM-DD) and a return policy. Keeps the listing’s own rental terms in step. Needs a ship-from address.
        api_response = api_instance.update_rental_offer(platform_listing_id, update_rental_offer_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->update_rental_offer: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **platform_listing_id** | **str**|  |
 **update_rental_offer_request** | **UpdateRentalOfferRequest**|  |

### Return type

**UpdateRentalOfferResponse**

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

# **update_rental_setting**
> GetRentalSettingResponse update_rental_setting()

Set the store’s rental defaults and payout timing (on_start needs 3 rentals that came back).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.rental.update_rental_setting_request import UpdateRentalSettingRequest
from crossly.model.common.error import Error
from crossly.model.rental.get_rental_setting_response import GetRentalSettingResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    update_rental_setting_request = UpdateRentalSettingRequest(
        defaults={
            "key": None,
        },
        payout_timing="on_start",
    ) # UpdateRentalSettingRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Set the store’s rental defaults and payout timing (on_start needs 3 rentals that came back).
        api_response = api_instance.update_rental_setting(update_rental_setting_request=update_rental_setting_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->update_rental_setting: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_rental_setting_request** | **UpdateRentalSettingRequest**|  | [optional]

### Return type

**GetRentalSettingResponse**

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

# **update_variation_group**
> CreateVariationGroupResponse update_variation_group(id)

Retitle a group, rename its axis, or change a group's purchase rule (written into every member's description).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.variation.update_variation_group_request import UpdateVariationGroupRequest
from crossly.model.common.error import Error
from crossly.model.variation.create_variation_group_response import CreateVariationGroupResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 
    update_variation_group_request = UpdateVariationGroupRequest(
        title="title_example",
        axis_name="axis_name_example",
        rule=CreateVariationGroupRequestRule(
            min_qty=3.14,
            min_spend_cents=3.14,
            note="note_example",
            allow_pair_with_any_item=True,
        ),
    ) # UpdateVariationGroupRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Retitle a group, rename its axis, or change a group's purchase rule (written into every member's description).
        api_response = api_instance.update_variation_group(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->update_variation_group: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Retitle a group, rename its axis, or change a group's purchase rule (written into every member's description).
        api_response = api_instance.update_variation_group(id, update_variation_group_request=update_variation_group_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->update_variation_group: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_variation_group_request** | **UpdateVariationGroupRequest**|  | [optional]

### Return type

**CreateVariationGroupResponse**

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

