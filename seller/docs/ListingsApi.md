# crossly.ListingsApi

All URIs are relative to *https://crossly.net/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_ai_detection_dispute**](ListingsApi.md#create_ai_detection_dispute) | **POST** /v1/ai-detections/{id}/dispute | Dispute an AI-image detection on your photo (sends it to Crossly review).
[**create_event**](ListingsApi.md#create_event) | **POST** /v1/events | Create an event. A draft unless publish:true. Linked listings, the live show, the drop and the discount code must all be yours.
[**create_event_publish**](ListingsApi.md#create_event_publish) | **POST** /v1/events/{id}/publish | Publish an event: its page goes live, and with notifyFollowers your followers are told once.
[**create_listing**](ListingsApi.md#create_listing) | **POST** /v1/listings | Create a listing and fan out crosspost jobs across platforms.
[**create_listing_bulk**](ListingsApi.md#create_listing_bulk) | **POST** /v1/listings/bulk | Create up to 50 listings in one call, with a result per item.
[**create_listing_bulk_attach_show**](ListingsApi.md#create_listing_bulk_attach_show) | **POST** /v1/listings/bulk-attach-show | Add listings to a show. source crossly: each listing’s Crossly copy joins the show’s lineup (mode lineup). source whatnot: the listing’s Whatnot tab records the show (mode lineup, reserved_for_live or flash_sale with flash.percent).
[**create_listing_bulk_automation**](ListingsApi.md#create_listing_bulk_automation) | **POST** /v1/listings/bulk-automation | Run a one-click bulk automation (offers, share, relist, price drop) on a selection.
[**create_listing_bulk_automation_preview**](ListingsApi.md#create_listing_bulk_automation_preview) | **POST** /v1/listings/bulk-automation/preview | Preview a one-click bulk automation: which listings are eligible and why the others are skipped.
[**create_listing_bulk_check_status**](ListingsApi.md#create_listing_bulk_check_status) | **POST** /v1/listings/bulk-check-status | Check listing status on platforms
[**create_listing_bulk_crosspost**](ListingsApi.md#create_listing_bulk_crosspost) | **POST** /v1/listings/bulk-crosspost | Bulk crosspost (no delist phase)
[**create_listing_bulk_crosspost_preflight**](ListingsApi.md#create_listing_bulk_crosspost_preflight) | **POST** /v1/listings/bulk-crosspost/preflight | Preflight a bulk crosspost: which marketplaces can take the selection
[**create_listing_bulk_delete**](ListingsApi.md#create_listing_bulk_delete) | **POST** /v1/listings/bulk-delete | Bulk archive + delist
[**create_listing_bulk_delist**](ListingsApi.md#create_listing_bulk_delist) | **POST** /v1/listings/bulk-delist | Bulk delist from platforms
[**create_listing_bulk_delist_preview**](ListingsApi.md#create_listing_bulk_delist_preview) | **POST** /v1/listings/bulk-delist-preview | Preview which marketplaces a delist would touch
[**create_listing_bulk_duplicate**](ListingsApi.md#create_listing_bulk_duplicate) | **POST** /v1/listings/bulk-duplicate | One draft copy of each listing (1-100), titled like the original. A listing that cannot be copied is reported on its row; after a plan-limit refusal the rest are reported refused.
[**create_listing_bulk_hard_delete**](ListingsApi.md#create_listing_bulk_hard_delete) | **POST** /v1/listings/bulk-hard-delete | Permanently delete listings (live ones need allowLive)
[**create_listing_bulk_relist**](ListingsApi.md#create_listing_bulk_relist) | **POST** /v1/listings/bulk-relist | Bulk relist across platforms
[**create_listing_bulk_update**](ListingsApi.md#create_listing_bulk_update) | **POST** /v1/listings/bulk-update | Bulk update listing fields
[**create_listing_bulk_update_preview**](ListingsApi.md#create_listing_bulk_update_preview) | **POST** /v1/listings/bulk-update/preview | Preview a bulk listing field update
[**create_listing_by_id**](ListingsApi.md#create_listing_by_id) | **POST** /v1/listings/by-ids | Fetch hydrated listings by ID
[**create_listing_change_set_revert**](ListingsApi.md#create_listing_change_set_revert) | **POST** /v1/listings/change-sets/{id}/revert | Undo a change set.
[**create_listing_check_duplicate**](ListingsApi.md#create_listing_check_duplicate) | **POST** /v1/listings/check-duplicates | Check whether the seller already owns something matching this title/photo, and what to do about it.
[**create_listing_combine**](ListingsApi.md#create_listing_combine) | **POST** /v1/listings/combine | Combine duplicate listings into one: sums their stock, delists and archives the rest.
[**create_listing_csv_export**](ListingsApi.md#create_listing_csv_export) | **POST** /v1/listings/csv/export | Export listings as CSV: the listings list query as &#x60;filter&#x60;, or &#x60;listingIds&#x60;, with &#x60;columns&#x60; [{ key, header }] (default: every column). Round-trips through csv/import (keep the Id column to update instead of adding).
[**create_listing_csv_import_commit**](ListingsApi.md#create_listing_csv_import_commit) | **POST** /v1/listings/csv/import/commit | Import a listings CSV, all or nothing: rows without an Id become drafts, rows with one update only the cells that changed (blank cells are left alone). Any row problem is a 400 and nothing is written.
[**create_listing_csv_import_validate**](ListingsApi.md#create_listing_csv_import_validate) | **POST** /v1/listings/csv/import/validate | Check a listings CSV (at most 1000 rows) without writing: drafts it adds, listings it changes, row problems.
[**create_listing_delist_outcome_retry**](ListingsApi.md#create_listing_delist_outcome_retry) | **POST** /v1/listings/delist-outcomes/{id}/retry | Retry a sale&#39;s failed delist on one marketplace.
[**create_listing_discrepancy_resolve**](ListingsApi.md#create_listing_discrepancy_resolve) | **POST** /v1/listings/{id}/discrepancies/{discrepancyId}/resolve | Resolve a detected marketplace-drift discrepancy: accept the platform value, push ours back, relist to apply it, or dismiss.
[**create_listing_duplicate**](ListingsApi.md#create_listing_duplicate) | **POST** /v1/listings/{id}/duplicate | Copy a listing into 1-50 new drafts titled like the original (no \&quot;[COPY]\&quot; suffix; &#x60;duplicatedFromId&#x60; links back). Content, photos and overrides are copied; marketplace state, stats and sale state never are. Works on sold and archived listings too (list similar).
[**create_listing_import_by_url**](ListingsApi.md#create_listing_import_by_url) | **POST** /v1/listings/{id}/import-by-url | Attach a real platform listing to this listing by pasting its live URL.
[**create_listing_issue_dismiss**](ListingsApi.md#create_listing_issue_dismiss) | **POST** /v1/listings/issues/{key}/dismiss | Dismiss a listing issue for 7 or 30 days, or for good.
[**create_listing_issue_ebay_variation**](ListingsApi.md#create_listing_issue_ebay_variation) | **POST** /v1/listings/issues/{key}/ebay-variations | Resolve an ebay_multi_variation issue: split into variations, or pick the one variation.
[**create_listing_issue_fix**](ListingsApi.md#create_listing_issue_fix) | **POST** /v1/listings/issues/{key}/fix | Run a listing issue&#39;s one-click fix.
[**create_listing_magic_fill**](ListingsApi.md#create_listing_magic_fill) | **POST** /v1/listings/{id}/magic-fill | Auto-fill empty fields on one platform tab from the master listing + AI/deterministic taxonomy resolution.
[**create_listing_marketplace_fit**](ListingsApi.md#create_listing_marketplace_fit) | **POST** /v1/listings/marketplace-fit | Rank your marketplaces for an item: est. net after fees and price rules, days to sell, sell-through.
[**create_listing_merge**](ListingsApi.md#create_listing_merge) | **POST** /v1/listings/merge | Merge the same item listed on different marketplaces into one listing; all stay live.
[**create_listing_photo_cleanup**](ListingsApi.md#create_listing_photo_cleanup) | **POST** /v1/listings/photos/cleanup | Clean up listing photos in bulk: remove the background, white or colour background, auto-crop, square, shadow. Each edited photo becomes a new photo; the one it replaced is kept and can be put back. Metered against the plan&#39;s monthly photo edits (failed photos are free). Returns a jobId to poll.
[**create_listing_photo_variant_revert**](ListingsApi.md#create_listing_photo_variant_revert) | **POST** /v1/listings/photos/variants/{variantId}/revert | Put back the photo a cleanup replaced (409 when the edited photo is no longer on the listing).
[**create_listing_proposal**](ListingsApi.md#create_listing_proposal) | **POST** /v1/listings/proposals | Propose listing changes for review.
[**create_listing_proposal_apply**](ListingsApi.md#create_listing_proposal_apply) | **POST** /v1/listings/proposals/{id}/apply | Approve proposed changes.
[**create_listing_proposal_regenerate**](ListingsApi.md#create_listing_proposal_regenerate) | **POST** /v1/listings/proposals/{id}/regenerate | Rewrite proposed changes with a new instruction.
[**create_listing_proposal_reject**](ListingsApi.md#create_listing_proposal_reject) | **POST** /v1/listings/proposals/{id}/reject | Reject proposed changes.
[**create_listing_publish_task_discard**](ListingsApi.md#create_listing_publish_task_discard) | **POST** /v1/listings/publish-tasks/{id}/discard | Discard a failed publish task.
[**create_listing_publish_task_retry**](ListingsApi.md#create_listing_publish_task_retry) | **POST** /v1/listings/publish-tasks/retry | Retry failed publish tasks.
[**create_listing_revision_restore**](ListingsApi.md#create_listing_revision_restore) | **POST** /v1/listings/{id}/revisions/{revisionId}/restore | Restore a listing to an earlier version.
[**create_listing_schedule**](ListingsApi.md#create_listing_schedule) | **POST** /v1/listings/schedule | Schedule a publish, delist or relist of listings for a time, or on a drip over days.
[**create_listing_search_parse**](ListingsApi.md#create_listing_search_parse) | **POST** /v1/listings/search/parse | Turn a request in words (\&quot;sold Nike over $50 this month\&quot;) into listings filters, a summary and a suggested saved-view name, on your AI key. Invalid filter keys are dropped and named in &#x60;dropped&#x60;.
[**create_listing_tag_bulk**](ListingsApi.md#create_listing_tag_bulk) | **POST** /v1/listings/tags/bulk | Add and/or remove tags on many listings (yours only; max 30 tags a listing, 40 chars a tag). &#x60;dryRun&#x60; reports what would change.
[**create_listing_tag_rename**](ListingsApi.md#create_listing_tag_rename) | **POST** /v1/listings/tags/rename | Rename a tag on every listing; merges into &#x60;to&#x60; when it already exists.
[**create_listing_unschedule**](ListingsApi.md#create_listing_unschedule) | **POST** /v1/listings/{id}/unschedule | Take a listing off the scheduled queue.
[**create_listing_word_check**](ListingsApi.md#create_listing_word_check) | **POST** /v1/listings/word-check | Check a listing&#39;s words against the store&#39;s word alerts.
[**create_listing_word_rule**](ListingsApi.md#create_listing_word_rule) | **POST** /v1/listing-word-rules | Add a word alert to the store.
[**create_live_destination**](ListingsApi.md#create_live_destination) | **POST** /v1/live/destinations | Add a simulcast destination: platform (youtube | facebook | tiktok | instagram | custom), streamKey, optional label, rtmpUrl (rtmp:// or rtmps://; YouTube, Facebook and Instagram default to their standard server) and enabled (on for new shows, default true). The key is stored encrypted and never returned.
[**create_live_destination_test**](ListingsApi.md#create_live_destination_test) | **POST** /v1/live/destinations/{id}/test | Test a simulcast destination: connects to its server (TLS for rtmps) and saves the result as lastTestOk / lastTestError. Does not send the stream key or any video.
[**create_live_stream**](ListingsApi.md#create_live_stream) | **POST** /v1/live-streams | Schedule a live show: title, start time, optional cover, category and the listings to feature (becomes the lineup, in order); &#x60;fromVault&#x60; names those that ship from your Crossly vault.
[**create_live_stream_clip**](ListingsApi.md#create_live_stream_clip) | **POST** /v1/live-streams/{id}/clips | Cut a shoppable clip from an ended show’s replay: startSec / endSec (at most 180 s apart), optional title and up to 12 of your listing ids it sells. Needs a Cloudflare Stream replay; the clip shows in the store profile’s Clips block.
[**create_live_stream_connection**](ListingsApi.md#create_live_stream_connection) | **POST** /v1/live-streams/{id}/connection | The show’s video connection, minted on first call and identical after: RTMP(S) server + stream key, SRT URL, WHIP URL for browser publishing (null where the ingest has none) and the HLS playback URL. configured&#x3D;false (with a reason) when the deployment has no streaming provider.
[**create_live_stream_connection_rotate**](ListingsApi.md#create_live_stream_connection_rotate) | **POST** /v1/live-streams/{id}/connection/rotate | Replace the show’s stream key (e.g. after it was shown on screen). Refused while the show is live.
[**create_live_stream_end**](ListingsApi.md#create_live_stream_end) | **POST** /v1/live-streams/{id}/end | End the show. Idempotent.
[**create_live_stream_next_lineup**](ListingsApi.md#create_live_stream_next_lineup) | **POST** /v1/live-streams/next/lineup | Put a vaulted unit on the block: its Crossly listing joins the end of your next scheduled show, shipping from the vault when it sells. The unit must be one you sent in, on the shelf, with its item live on Crossly.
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
[**create_story**](ListingsApi.md#create_story) | **POST** /v1/stories | Share a story: 1–10 slides played in order. Each slide is a photo or video plus optional overlays (positions are fractions of the 9:16 frame). Listing stickers must be your own Crossly listings and also tag the slide; @mentions must be real shops. audience: everyone | followers; expiresInHours: 6, 12, 24 or 48; publishAt (ISO, up to 30 days ahead) schedules it: buyers see it from then, and it expires its hours after.
[**create_variation_group**](ListingsApi.md#create_variation_group) | **POST** /v1/variation-groups | Group listings you already have: a variation (one product, an axis such as Size) or a purchase-rule group (\&quot;buy any 3\&quot;).
[**create_variation_group_generate**](ListingsApi.md#create_variation_group_generate) | **POST** /v1/variation-groups/generate | Turn one listing into a variation group: each new value becomes its own listing (a copy, with its own price, quantity and SKU) and all of them one group.
[**create_variation_group_generate_matrix**](ListingsApi.md#create_variation_group_generate_matrix) | **POST** /v1/variation-groups/generate-matrix | Turn one listing into a variation group over up to three axes (Size × Color): each other cell is a listing you already have (listingId) or a new copy of this one with its own price, quantity and SKU.
[**create_variation_group_publish**](ListingsApi.md#create_variation_group_publish) | **POST** /v1/variation-groups/{id}/publish | Publish a variation group per platform: one listing with a variation picker where the platform supports it (eBay, Shopify, Etsy), one per option elsewhere. Each platform reports its own outcome.
[**create_video_studio_finalize**](ListingsApi.md#create_video_studio_finalize) | **POST** /v1/video-studio/finalize | Check an uploaded listing video (exists, MP4, size) and, with listingId, set it as that listing&#39;s video.
[**create_video_studio_upload_url**](ListingsApi.md#create_video_studio_upload_url) | **POST** /v1/video-studio/upload-url | Presign an R2 PUT (video/mp4, 15 min) for a listing video; finalize it after the upload.
[**delete_event**](ListingsApi.md#delete_event) | **DELETE** /v1/events/{id} | Delete a draft, or cancel a published event (its page then says it was called off).
[**delete_listing**](ListingsApi.md#delete_listing) | **DELETE** /v1/listings/{id} | Delist a listing (optionally narrowed to specific platforms via ?platforms&#x3D;).
[**delete_listing_tag**](ListingsApi.md#delete_listing_tag) | **DELETE** /v1/listings/tags/{tag} | Remove a tag (any case) from every listing.
[**delete_listing_word_rule**](ListingsApi.md#delete_listing_word_rule) | **DELETE** /v1/listing-word-rules/{id} | Remove a word alert.
[**delete_live_clip**](ListingsApi.md#delete_live_clip) | **DELETE** /v1/live-clips/{clipId} | Take a clip down.
[**delete_live_destination**](ListingsApi.md#delete_live_destination) | **DELETE** /v1/live/destinations/{id} | Remove a simulcast destination. Refused while a live show is sending to it.
[**delete_live_stream_pin_launch**](ListingsApi.md#delete_live_stream_pin_launch) | **DELETE** /v1/live-streams/{id}/pin-launch | Unpin the launch from your live show. Returns &#x60;{ ok }&#x60;.
[**delete_rental_offer**](ListingsApi.md#delete_rental_offer) | **DELETE** /v1/rentals/offers/{platformListingId} | Stop offering a listing for rent (existing bookings stand).
[**delete_story**](ListingsApi.md#delete_story) | **DELETE** /v1/stories/{id} | Take one story slide down before it expires.
[**delete_variation_group**](ListingsApi.md#delete_variation_group) | **DELETE** /v1/variation-groups/{id} | Dissolve a group. Its options stay as ordinary listings.
[**get_event**](ListingsApi.md#get_event) | **GET** /v1/events/{id} | One of your events.
[**get_event_analytic**](ListingsApi.md#get_event_analytic) | **GET** /v1/events/{id}/analytics | Views, RSVPs, and what the linked listings sold on Crossly during the event (orders, units, revenue in cents).
[**get_listing**](ListingsApi.md#get_listing) | **GET** /v1/listings/{id} | Get one listing with its platform rows.
[**get_listing_change_set**](ListingsApi.md#get_listing_change_set) | **GET** /v1/listings/change-sets/{id} | Get a change set with its revisions.
[**get_listing_csv_column**](ListingsApi.md#get_listing_csv_column) | **GET** /v1/listings/csv/columns | The columns a listings CSV export can carry (master fields + each connected marketplace) and the saved presets.
[**get_listing_default**](ListingsApi.md#get_listing_default) | **GET** /v1/listing-defaults | Get the store&#39;s listing defaults.
[**get_listing_facet**](ListingsApi.md#get_listing_facet) | **GET** /v1/listings/facets | Distinct brands + categories across listings + inventory.
[**get_listing_issue_ebay_variation**](ListingsApi.md#get_listing_issue_ebay_variation) | **GET** /v1/listings/issues/{key}/ebay-variations | An ebay_multi_variation issue&#39;s eBay variations, read live from eBay.
[**get_listing_photo_cleanup**](ListingsApi.md#get_listing_photo_cleanup) | **GET** /v1/listings/photos/cleanup/{jobId} | A photo cleanup&#39;s progress and every photo it replaced (sourceUrl → url, with the variant id to revert).
[**get_listing_proposal**](ListingsApi.md#get_listing_proposal) | **GET** /v1/listings/proposals/{id} | Get a proposal with its items.
[**get_listing_readiness**](ListingsApi.md#get_listing_readiness) | **GET** /v1/listings/{id}/readiness | Check whether a listing has everything each marketplace requires before publishing.
[**get_listing_sku_exist**](ListingsApi.md#get_listing_sku_exist) | **GET** /v1/listings/sku-exists | Check whether a SKU is already used by one of this user&#39;s items.
[**get_listing_word_rule**](ListingsApi.md#get_listing_word_rule) | **GET** /v1/listing-word-rules | List the store&#39;s word alerts.
[**get_live_destination**](ListingsApi.md#get_live_destination) | **GET** /v1/live/destinations | The store&#39;s simulcast destinations: your YouTube, Facebook, TikTok, Instagram or other RTMP channels a live show is re-broadcast to. Each has its server URL, the last four characters of its stream key, whether new shows use it, and its last test. supported&#x3D;false when this deployment&#39;s video provider cannot re-broadcast.
[**get_live_setting**](ListingsApi.md#get_live_setting) | **GET** /v1/live-settings | The store&#39;s live-show defaults: the control room&#39;s preselected auction length (seconds), the blocked chat words every new show starts with, and the giveaway tool&#39;s starting entry rule (follow | comment + keyword | tip) and winner count.
[**get_live_show_upcoming**](ListingsApi.md#get_live_show_upcoming) | **GET** /v1/live/shows/upcoming | Your shows that can still take listings (scheduled or live), soonest first. include&#x3D;whatnot also says whether Whatnot shows can be listed (not yet: Whatnot has no show list wire).
[**get_live_stream_analytic**](ListingsApi.md#get_live_stream_analytic) | **GET** /v1/live-streams/{id}/analytics | A show’s analytics: viewers and sales per minute (points), peak and average viewers, watch minutes, gross and net sales (cents), items sold, tips, new followers, chat messages, giveaway entries, a row per pinned / auctioned / sold item (pinned time, auctions, sold, gross, viewers while shown, conversion 0-1) and a timeline of pins, auctions and sales.
[**get_live_stream_destination**](ListingsApi.md#get_live_stream_destination) | **GET** /v1/live-streams/{id}/destinations | Where the show is re-broadcast: every destination of its store with on (sent there), status (off | pending | live | waiting | error | ended | unsupported) and error, plus the show page URL and the overlay line pointing viewers elsewhere back to Crossly&#39;s chat and checkout.
[**get_live_stream_promote**](ListingsApi.md#get_live_stream_promote) | **GET** /v1/live-streams/{id}/promote | A show’s promo state: its own toggles (overrides), the store defaults, the effective toggles, when the 15-minute reminder is due and what was already sent (stories, pushes, email).
[**get_live_stream_promote_setting**](ListingsApi.md#get_live_stream_promote_setting) | **GET** /v1/live-streams/promote-settings | Your store’s live show promo defaults: story, push, email and shareCard toggles, the lookbook the subscriber email features and its postal footer (emailReady says whether email can send).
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
[**get_story_analytic**](ListingsApi.md#get_story_analytic) | **GET** /v1/stories/{id}/analytics | One story run’s numbers (the run the slide id belongs to, live or expired): views (distinct buyers on the first slide), completionPct (reached the last slide), stickerClicks / stickerClickers, addToCarts, attributedSales (Crossly purchases from you by a sticker tapper within 24 h of the tap: count, grossCents) and per slide viewers, reachedPct and dropOffPct. status: scheduled | live | expired.
[**list_calendar**](ListingsApi.md#list_calendar) | **GET** /v1/calendar | Your store calendar: scheduled listings, drops, live shows, sales, events, rentals, workflow runs, vacation, tax deadlines and goal period ends.
[**list_event_attendees**](ListingsApi.md#list_event_attendees) | **GET** /v1/events/{id}/attendees | Who RSVPd: display name, avatar, going or interested, and when. No contact details.
[**list_events**](ListingsApi.md#list_events) | **GET** /v1/events | Your events (launches, sales, live shows, drops, meetups, pop-ups, workshops, parties): schedule, status, phase, and going/interested counts.
[**list_listing_ai_detections**](ListingsApi.md#list_listing_ai_detections) | **GET** /v1/listings/{id}/ai-detections | Crossly&#39;s AI-image detections for a listing&#39;s photos.
[**list_listing_change_sets**](ListingsApi.md#list_listing_change_sets) | **GET** /v1/listings/change-sets | List change sets (edits that can be undone).
[**list_listing_delist_outcomes**](ListingsApi.md#list_listing_delist_outcomes) | **GET** /v1/listings/delist-outcomes | List delist outcomes: per sale, what happened on every other marketplace.
[**list_listing_discrepancies**](ListingsApi.md#list_listing_discrepancies) | **GET** /v1/listings/{id}/discrepancies | List detected marketplace-drift discrepancies for a listing.
[**list_listing_ids**](ListingsApi.md#list_listing_ids) | **GET** /v1/listings/ids | Filter listings → return matching id list (no pagination).
[**list_listing_issues**](ListingsApi.md#list_listing_issues) | **GET** /v1/listings/issues | List listing issues: what needs attention across the inventory, each with a one-click fix.
[**list_listing_proposals**](ListingsApi.md#list_listing_proposals) | **GET** /v1/listings/proposals | List proposed listing changes.
[**list_listing_publish_tasks**](ListingsApi.md#list_listing_publish_tasks) | **GET** /v1/listings/publish-tasks | List publish tasks (the Publishing queue).
[**list_listing_revisions**](ListingsApi.md#list_listing_revisions) | **GET** /v1/listings/{id}/revisions | List a listing&#39;s revisions.
[**list_listing_scheduled**](ListingsApi.md#list_listing_scheduled) | **GET** /v1/listings/scheduled | List the scheduled queue: every publish, delist and relist booked in a window, soonest first.
[**list_listing_tag_suggest**](ListingsApi.md#list_listing_tag_suggest) | **GET** /v1/listings/tags/suggest | Deterministic tag suggestions for one listing (brand, category, size, condition, colors, style tags, era words in the title); &#x60;known&#x60; &#x3D; you already use the tag.
[**list_listing_tags**](ListingsApi.md#list_listing_tags) | **GET** /v1/listings/tags | Your listing tags with how many listings carry each, most used first (case-insensitive; &#x60;q&#x60; filters).
[**list_listings**](ListingsApi.md#list_listings) | **GET** /v1/listings | List active platform listings.
[**list_live_stream_clips**](ListingsApi.md#list_live_stream_clips) | **GET** /v1/live-streams/{id}/clips | The show’s shoppable clips, newest first: title, playback + thumbnail URLs, the range of the replay it was cut from and the listings it sells.
[**list_live_streams**](ListingsApi.md#list_live_streams) | **GET** /v1/live-streams | Your live shows, newest scheduled first: status, cover, category, connection method and peak viewers.
[**list_passport_events**](ListingsApi.md#list_passport_events) | **GET** /v1/passports/{id}/events | A passport’s event history, newest first (never a buyer or a price).
[**list_passport_print_targets**](ListingsApi.md#list_passport_print_targets) | **GET** /v1/passports/print-targets | Your printer agents (online, printers, default) and the passport label templates each can print.
[**list_passports**](ListingsApi.md#list_passports) | **GET** /v1/passports | Product passports you registered (optionally for one Crossly listing): the code and URL each tag carries.
[**list_rental_offers**](ListingsApi.md#list_rental_offers) | **GET** /v1/rentals/offers | What you offer for rent. Each offer carries &#x60;policy&#x60;: the return and payment policies it inherits from Settings › Policies, resolved (preset ids and names, the level they came from, protections, claim window, deposit, accepted methods, and editPath), with &#x60;returnPolicyOverride&#x60; when the offer writes its own return text.
[**list_stockx_catalog_variants**](ListingsApi.md#list_stockx_catalog_variants) | **GET** /v1/stockx/catalog/{productId}/variants | List the sizes (variants) of a StockX catalog product.
[**list_stories**](ListingsApi.md#list_stories) | **GET** /v1/stories | Your active story slides (newest run first, each run in play order), with their overlays: text, listing stickers, @mentions, links, emoji and drawing.
[**list_story_auto**](ListingsApi.md#list_story_auto) | **GET** /v1/stories/auto | Auto-stories: stories Crossly posts for you (new_listings: the day’s new listings each evening; drop_starting: a drop in its last hour; price_drops: 3+ markdowns in a day; going_live: a live show starting). Each kind with enabled and the workflow behind it.
[**update_event**](ListingsApi.md#update_event) | **PATCH** /v1/events/{id} | Edit an event. Omitted fields are unchanged; null clears.
[**update_hotspot**](ListingsApi.md#update_hotspot) | **PUT** /v1/hotspots | Tag your listings at points on a story or lookbook photo (shop the look). Replaces that photo’s tags; at most 12.
[**update_listing**](ListingsApi.md#update_listing) | **PATCH** /v1/listings/{id} | Edit a listing and fan out update jobs to existing platform listings.
[**update_listing_assignee**](ListingsApi.md#update_listing_assignee) | **PATCH** /v1/listings/assignee | Assign many listings to a teammate, round robin across several, or unassign them (null).
[**update_listing_assignee_by_id**](ListingsApi.md#update_listing_assignee_by_id) | **PATCH** /v1/listings/{id}/assignee | Assign one listing to a teammate, or unassign it (null).
[**update_listing_csv_preset**](ListingsApi.md#update_listing_csv_preset) | **PUT** /v1/listings/csv/presets | Replace the store&#39;s saved listings CSV column presets ({ presets: [{ id?, name, columns: [{ key, header }] }] }).
[**update_listing_custom**](ListingsApi.md#update_listing_custom) | **PUT** /v1/listings/{id}/customs | Set a listing’s customs: HS code (6–10 digits), country of origin, and countries this item must not ship to on Crossly. Omitted fields are left alone; null (or [] for restrictedCountries) clears.
[**update_listing_default**](ListingsApi.md#update_listing_default) | **PUT** /v1/listing-defaults | Update the store&#39;s listing defaults.
[**update_listing_platform_listing**](ListingsApi.md#update_listing_platform_listing) | **PATCH** /v1/listings/{id}/platform-listings/{plId} | Set one marketplace copy&#39;s price (e.g. the ebay.com copy of a listing also live on ebay.co.uk), in that copy&#39;s own currency.
[**update_listing_word_rule**](ListingsApi.md#update_listing_word_rule) | **PATCH** /v1/listing-word-rules/{id} | Change a word alert.
[**update_live_destination**](ListingsApi.md#update_live_destination) | **PATCH** /v1/live/destinations/{id} | Change a simulcast destination: label, rtmpUrl, streamKey (replaces the saved key) or enabled (on for new shows).
[**update_live_setting**](ListingsApi.md#update_live_setting) | **PUT** /v1/live-settings | Change the store’s live-show defaults (any subset): auctionSeconds (15, 30, 60, 120 or 300), chatBannedKeywords (replaces the list; copied onto shows scheduled after this), giveaway { entryMethod, entryKeyword (comment only), winnersCount 1–50 }.
[**update_live_stream**](ListingsApi.md#update_live_stream) | **PATCH** /v1/live-streams/{id} | Edit a show that has not ended: title, description, cover, category, start time (not once live) or connection method (browser | phone | encoder).
[**update_live_stream_destination**](ListingsApi.md#update_live_stream_destination) | **PUT** /v1/live-streams/{id}/destinations | Choose where the show is re-broadcast: destinationIds replaces the set. On a live show a newly chosen destination starts at once and a dropped one stops; refused once the show has ended.
[**update_live_stream_lineup**](ListingsApi.md#update_live_stream_lineup) | **PUT** /v1/live-streams/{id}/lineup | Set a live show’s lineup: your Crossly listings, in the order you will sell them. Buyers see it before they join; a sale of a lineup item while the show is live is recorded at its replay moment. &#x60;fromVault&#x60; names the items that ship from your Crossly vault (each listing’s inventory item needs a unit you sent in; omitted &#x3D; every item keeps its source): when one sells the vault ships it, you never pack it.
[**update_live_stream_promote**](ListingsApi.md#update_live_stream_promote) | **PUT** /v1/live-streams/{id}/promote | Set a show’s own promo toggles (story, push, email, shareCard); null for a key goes back to the store default. Refused once the show has ended.
[**update_live_stream_promote_setting**](ListingsApi.md#update_live_stream_promote_setting) | **PUT** /v1/live-streams/promote-settings | Change your store’s live show promo defaults. Keys left out keep their value; email needs emailLookbookId (one of your lookbooks) and emailFooterAddress.
[**update_passport**](ListingsApi.md#update_passport) | **PATCH** /v1/passports/{id} | Change what a passport says (title, condition, maker, year, materials, notes) or add photo URLs (photos append: a passport keeps the ones it was registered with).
[**update_passport_draft**](ListingsApi.md#update_passport_draft) | **PATCH** /v1/passports/drafts/{id} | Move a draft to a step, pick its label template, add items or remove draft passports.
[**update_pricing_setting**](ListingsApi.md#update_pricing_setting) | **PUT** /v1/pricing/settings | Turn own-price match and/or layaway on or off for every one of your stores. One store: PUT /v1/storefronts/{id}/settings.
[**update_rental_offer**](ListingsApi.md#update_rental_offer) | **PUT** /v1/rentals/offers/{platformListingId} | Offer a Crossly listing for rent: day rate, optional week rate, deposit, min/max days, turnaround buffer, rent-only (off sale while offered), seller approval, unavailable date ranges (blackoutRanges, inclusive YYYY-MM-DD) and a return policy. Keeps the listing’s own rental terms in step. Needs a ship-from address.
[**update_rental_setting**](ListingsApi.md#update_rental_setting) | **PUT** /v1/rentals/settings | Set the store’s rental defaults and payout timing (on_start needs 3 rentals that came back).
[**update_story_auto**](ListingsApi.md#update_story_auto) | **PUT** /v1/stories/auto/{kind} | Turn one auto-story kind on or off: { enabled }. The first switch-on creates its workflow from the template (active); later switches flip it, keeping your edits.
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

Listing fields go in `data`. Channel apps can also send `categoryId` (GET /v1/categories/search), `itemSpecifics` (validated against GET /v1/categories/:id/aspects; `warnings` lists soft problems), `condition`, `brand`, per-marketplace `overrides` and `policies` (preset ids from GET /v1/policies), folded in the way the web form does: an override replaces the master value on that marketplace, anything derived only fills blanks. Omit `platforms` (or send []) to save a draft and dispatch nothing: the only create a `listings:draft` token may make (it also may not schedule or set status active; 403 insufficient_scope otherwise). `clientReferenceId` is your own id for the item: a repeat returns the listing already made, and it comes back on listings, orders, sales and webhooks.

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
        platforms=[
            "platforms_example",
        ],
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

Each item is a POST /v1/listings body plus a required `clientReferenceId` (your id for it). Items run in order and independently: `data[i].status` is `created`, `existing` (that reference was already used — the listing is returned, nothing is created) or `error` with the code the single route would give. `error` means no listing exists for the item. A listing that was saved but could not be sent to a platform (e.g. no weight) is `created`, with that platform in `skipped` (reason, code, details). `meta` counts each. Retrying a batch only creates what is missing. With a `listings:draft` token every item must have no `platforms` (a draft); an item that would publish is that item’s 403 insufficient_scope.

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

# **create_listing_bulk_attach_show**
> CreateListingBulkAttachShowResponse create_listing_bulk_attach_show()

Add listings to a show. source crossly: each listing’s Crossly copy joins the show’s lineup (mode lineup). source whatnot: the listing’s Whatnot tab records the show (mode lineup, reserved_for_live or flash_sale with flash.percent).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.create_listing_bulk_attach_show_response import CreateListingBulkAttachShowResponse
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
        # Add listings to a show. source crossly: each listing’s Crossly copy joins the show’s lineup (mode lineup). source whatnot: the listing’s Whatnot tab records the show (mode lineup, reserved_for_live or flash_sale with flash.percent).
        api_response = api_instance.create_listing_bulk_attach_show()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_bulk_attach_show: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**CreateListingBulkAttachShowResponse**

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

# **create_listing_bulk_automation**
> CreateListingBulkAutomationResponse create_listing_bulk_automation()

Run a one-click bulk automation (offers, share, relist, price drop) on a selection.

Body `{ verb, listingIds, params, filters? }`. `verb`: `offer_likers` (params `{ percent | amountCents, base?: \"current\" | \"original\", shippingDiscount?, message?, platforms? }`: a private offer to likers, and to eBay watchers; each marketplace's minimum discount, cooldown and per-listing count apply, and no offer goes below the seller's offer floor or break-even), `share` (`{ platforms? }`), `relist` (`{ platforms?, minAgeDays? }`) or `price_drop` (`{ percent | amountCents, floorCents?, platforms? }`). Up to 500 listings. Each listing comes back with `eligible`, the `platforms` it runs on and why any copy was `skipped`; `skippedWhy` counts the reasons. Starts one workflow run per kind of step (listed in `runs`, visible in the seller's Automation run history); the automation guardrails and plan limits apply to every step.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_bulk_automation_response import CreateListingBulkAutomationResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
        # Run a one-click bulk automation (offers, share, relist, price drop) on a selection.
        api_response = api_instance.create_listing_bulk_automation()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_bulk_automation: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**CreateListingBulkAutomationResponse**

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

# **create_listing_bulk_automation_preview**
> CreateAiExtractReceiptResponse create_listing_bulk_automation_preview()

Preview a one-click bulk automation: which listings are eligible and why the others are skipped.

Body `{ verb, listingIds, params, filters? }`. `verb`: `offer_likers` (params `{ percent | amountCents, base?: \"current\" | \"original\", shippingDiscount?, message?, platforms? }`: a private offer to likers, and to eBay watchers; each marketplace's minimum discount, cooldown and per-listing count apply, and no offer goes below the seller's offer floor or break-even), `share` (`{ platforms? }`), `relist` (`{ platforms?, minAgeDays? }`) or `price_drop` (`{ percent | amountCents, floorCents?, platforms? }`). Up to 500 listings. Each listing comes back with `eligible`, the `platforms` it runs on and why any copy was `skipped`; `skippedWhy` counts the reasons. Changes nothing.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.ai.create_ai_extract_receipt_response import CreateAiExtractReceiptResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
        # Preview a one-click bulk automation: which listings are eligible and why the others are skipped.
        api_response = api_instance.create_listing_bulk_automation_preview()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_bulk_automation_preview: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**CreateAiExtractReceiptResponse**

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
> CreateListingBulkCrosspostResponse create_listing_bulk_crosspost(create_listing_bulk_crosspost_request)

Bulk crosspost (no delist phase)

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.create_listing_bulk_crosspost_request import CreateListingBulkCrosspostRequest
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_bulk_crosspost_response import CreateListingBulkCrosspostResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
    create_listing_bulk_crosspost_request = CreateListingBulkCrosspostRequest(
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
        text_mode="keep",
        policy_preset_id="policy_preset_id_example",
        drip=CreateListingBulkCrosspostRequestDrip(
            per_day=3.14,
            start_at="start_at_example",
            tz="tz_example",
            times=[
                "times_example",
            ],
        ),
        skip_listed=True,
    ) # CreateListingBulkCrosspostRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Bulk crosspost (no delist phase)
        api_response = api_instance.create_listing_bulk_crosspost(create_listing_bulk_crosspost_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_bulk_crosspost: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_listing_bulk_crosspost_request** | **CreateListingBulkCrosspostRequest**|  |

### Return type

**CreateListingBulkCrosspostResponse**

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

# **create_listing_bulk_crosspost_preflight**
> CreateListingBulkCrosspostPreflightResponse create_listing_bulk_crosspost_preflight(create_listing_bulk_crosspost_preflight_request)

Preflight a bulk crosspost: which marketplaces can take the selection

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.create_listing_bulk_crosspost_preflight_response import CreateListingBulkCrosspostPreflightResponse
from crossly.model.listing.create_listing_bulk_crosspost_preflight_request import CreateListingBulkCrosspostPreflightRequest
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
    create_listing_bulk_crosspost_preflight_request = CreateListingBulkCrosspostPreflightRequest(
        listing_ids=[
            "listing_ids_example",
        ],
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
        platforms=[
            "platforms_example",
        ],
    ) # CreateListingBulkCrosspostPreflightRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Preflight a bulk crosspost: which marketplaces can take the selection
        api_response = api_instance.create_listing_bulk_crosspost_preflight(create_listing_bulk_crosspost_preflight_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_bulk_crosspost_preflight: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_listing_bulk_crosspost_preflight_request** | **CreateListingBulkCrosspostPreflightRequest**|  |

### Return type

**CreateListingBulkCrosspostPreflightResponse**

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

# **create_listing_bulk_duplicate**
> CreateListingBulkDuplicateResponse create_listing_bulk_duplicate(create_listing_bulk_duplicate_request)

One draft copy of each listing (1-100), titled like the original. A listing that cannot be copied is reported on its row; after a plan-limit refusal the rest are reported refused.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.create_listing_bulk_duplicate_response import CreateListingBulkDuplicateResponse
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_bulk_duplicate_request import CreateListingBulkDuplicateRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
    create_listing_bulk_duplicate_request = CreateListingBulkDuplicateRequest(
        ids=[
            "ids_example",
        ],
        keep_photos=True,
        keep_platform_overrides=True,
        reset_sku=True,
        inventory="same",
    ) # CreateListingBulkDuplicateRequest | 

    # example passing only required values which don't have defaults set
    try:
        # One draft copy of each listing (1-100), titled like the original. A listing that cannot be copied is reported on its row; after a plan-limit refusal the rest are reported refused.
        api_response = api_instance.create_listing_bulk_duplicate(create_listing_bulk_duplicate_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_bulk_duplicate: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_listing_bulk_duplicate_request** | **CreateListingBulkDuplicateRequest**|  |

### Return type

**CreateListingBulkDuplicateResponse**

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
        rows=[
            CreateListingBulkUpdateRequestRows(
                id="id_example",
                fields=CreateListingBulkUpdateRequestRowsFields(
                    title={
                        "key": None,
                    },
                    description={
                        "key": None,
                    },
                    price={
                        "key": None,
                    },
                    condition={
                        "key": None,
                    },
                    brand={
                        "key": None,
                    },
                    size={
                        "key": None,
                    },
                    colors={
                        "key": None,
                    },
                    category_id={
                        "key": None,
                    },
                    tags={
                        "key": None,
                    },
                    quantity={
                        "key": None,
                    },
                    cogs={
                        "key": None,
                    },
                    sku={
                        "key": None,
                    },
                    policy_preset_id={
                        "key": None,
                    },
                    package={
                        "key": None,
                    },
                    accept_offers={
                        "key": None,
                    },
                    offer_floor={
                        "key": None,
                    },
                    platform_price={
                        "key": None,
                    },
                    description_footer={
                        "key": None,
                    },
                ),
            ),
        ],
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

# **create_listing_bulk_update_preview**
> CreateListingBulkUpdatePreviewResponse create_listing_bulk_update_preview(create_listing_bulk_update_preview_request)

Preview a bulk listing field update

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.create_listing_bulk_update_preview_response import CreateListingBulkUpdatePreviewResponse
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_bulk_update_preview_request import CreateListingBulkUpdatePreviewRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
    create_listing_bulk_update_preview_request = CreateListingBulkUpdatePreviewRequest(
        listing_ids=[
            "listing_ids_example",
        ],
        updates=CreateListingBulkUpdatePreviewRequestUpdates(
            title=CreateListingBulkUpdatePreviewRequestUpdatesTitle(
                action="remove",
                value="value_example",
                find="find_example",
                replace="replace_example",
            ),
            description=CreateListingBulkUpdatePreviewRequestUpdatesTitle(
                action="remove",
                value="value_example",
                find="find_example",
                replace="replace_example",
            ),
            price=CreateListingBulkUpdatePreviewRequestUpdatesPrice(
                action="set",
                value=3.14,
                rounding="up",
            ),
            condition=CreateListingBulkUpdatePreviewRequestUpdatesCondition(
                set="new",
            ),
            brand=CreateListingBulkUpdatePreviewRequestUpdatesBrand(
                set="set_example",
            ),
            size=CreateListingBulkUpdatePreviewRequestUpdatesBrand(
                set="set_example",
            ),
            colors=CreateListingBulkUpdatePreviewRequestUpdatesColors(
                set=[
                    "set_example",
                ],
            ),
            category_id=CreateListingBulkUpdatePreviewRequestUpdatesCategoryId(
                set=None,
                platform="platform_example",
            ),
            tags=CreateListingBulkUpdatePreviewRequestUpdatesTags(
                add=[
                    "add_example",
                ],
                remove=[
                    "remove_example",
                ],
                set=[
                    "set_example",
                ],
            ),
            quantity=CreateListingBulkUpdatePreviewRequestUpdatesQuantity(
                set=3.14,
                adjust=3.14,
            ),
            cogs=CreateListingBulkUpdatePreviewRequestUpdatesCogs(
                set=3.14,
            ),
            sku=CreateListingBulkUpdatePreviewRequestUpdatesSku(
                set="set_example",
                from_preset="from_preset_example",
            ),
            policy_preset_id=CreateListingBulkUpdatePreviewRequestUpdatesPolicyPresetId(
                set="set_example",
                clear="shipping",
            ),
            package=CreateListingBulkUpdatePreviewRequestUpdatesPackage(
                weight_lb=3.14,
                weight_oz=3.14,
                length_in=3.14,
                width_in=3.14,
                height_in=3.14,
            ),
            accept_offers=CreateListingBulkUpdatePreviewRequestUpdatesAcceptOffers(
                set=True,
            ),
            offer_floor=CreateListingBulkUpdatePreviewRequestUpdatesOfferFloor(
                set=3.14,
                percent_of_price=3.14,
            ),
            platform_price=CreateListingBulkUpdatePreviewRequestUpdatesPlatformPrice(
                platform="platform_example",
                op="set",
                value=3.14,
                rounding="up",
            ),
            description_footer=CreateListingBulkUpdatePreviewRequestUpdatesDescriptionFooter(
                append="append_example",
                remove="remove_example",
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
    ) # CreateListingBulkUpdatePreviewRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Preview a bulk listing field update
        api_response = api_instance.create_listing_bulk_update_preview(create_listing_bulk_update_preview_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_bulk_update_preview: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_listing_bulk_update_preview_request** | **CreateListingBulkUpdatePreviewRequest**|  |

### Return type

**CreateListingBulkUpdatePreviewResponse**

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
            "ffffffff-ffff-ffff-ffff-ffffffffffff",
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

# **create_listing_change_set_revert**
> CreateListingChangeSetRevertResponse create_listing_change_set_revert(id)

Undo a change set.

Puts every listing of the change set back to its old values and pushes them to the marketplaces. Returns `changeSetId` (the undo, itself undoable), `reverted`, `skipped` ([{ listingId, field }]) and `bulkJobId`. 409 `change_set_already_reverted` when it was undone already; 400 `change_set_nothing_to_revert` when every field was edited again since, `change_set_revert_too_large` over 100 listings for fields other than title / description / price.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_change_set_revert_response import CreateListingChangeSetRevertResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
        # Undo a change set.
        api_response = api_instance.create_listing_change_set_revert(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_change_set_revert: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**CreateListingChangeSetRevertResponse**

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

# **create_listing_csv_export**
> str create_listing_csv_export()

Export listings as CSV: the listings list query as `filter`, or `listingIds`, with `columns` [{ key, header }] (default: every column). Round-trips through csv/import (keep the Id column to update instead of adding).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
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
        # Export listings as CSV: the listings list query as `filter`, or `listingIds`, with `columns` [{ key, header }] (default: every column). Round-trips through csv/import (keep the Id column to update instead of adding).
        api_response = api_instance.create_listing_csv_export()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_csv_export: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**str**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: text/csv, application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A CSV file. |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_listing_csv_import_commit**
> CreateListingCsvImportCommitResponse create_listing_csv_import_commit(create_listing_csv_import_commit_request)

Import a listings CSV, all or nothing: rows without an Id become drafts, rows with one update only the cells that changed (blank cells are left alone). Any row problem is a 400 and nothing is written.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_csv_import_commit_request import CreateListingCsvImportCommitRequest
from crossly.model.listing.create_listing_csv_import_commit_response import CreateListingCsvImportCommitResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
    create_listing_csv_import_commit_request = CreateListingCsvImportCommitRequest(
        csv="csv_example",
        mapping={
            "key": "key_example",
        },
    ) # CreateListingCsvImportCommitRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Import a listings CSV, all or nothing: rows without an Id become drafts, rows with one update only the cells that changed (blank cells are left alone). Any row problem is a 400 and nothing is written.
        api_response = api_instance.create_listing_csv_import_commit(create_listing_csv_import_commit_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_csv_import_commit: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_listing_csv_import_commit_request** | **CreateListingCsvImportCommitRequest**|  |

### Return type

**CreateListingCsvImportCommitResponse**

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

# **create_listing_csv_import_validate**
> CreateListingCsvImportValidateResponse create_listing_csv_import_validate(create_listing_csv_import_commit_request)

Check a listings CSV (at most 1000 rows) without writing: drafts it adds, listings it changes, row problems.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.create_listing_csv_import_validate_response import CreateListingCsvImportValidateResponse
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_csv_import_commit_request import CreateListingCsvImportCommitRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
    create_listing_csv_import_commit_request = CreateListingCsvImportCommitRequest(
        csv="csv_example",
        mapping={
            "key": "key_example",
        },
    ) # CreateListingCsvImportCommitRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Check a listings CSV (at most 1000 rows) without writing: drafts it adds, listings it changes, row problems.
        api_response = api_instance.create_listing_csv_import_validate(create_listing_csv_import_commit_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_csv_import_validate: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_listing_csv_import_commit_request** | **CreateListingCsvImportCommitRequest**|  |

### Return type

**CreateListingCsvImportValidateResponse**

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

# **create_listing_delist_outcome_retry**
> CreateListingDelistOutcomeRetryResponse create_listing_delist_outcome_retry(id, create_listing_delist_outcome_retry_request)

Retry a sale's failed delist on one marketplace.

Returns { saleId, platform, code, message }: `pending` when the delist was sent again, `already_delisted` when the listing is no longer live there. 404 `not_found` without that outcome; 409 `conflict` when it did not fail.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.create_listing_delist_outcome_retry_request import CreateListingDelistOutcomeRetryRequest
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_delist_outcome_retry_response import CreateListingDelistOutcomeRetryResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
    create_listing_delist_outcome_retry_request = CreateListingDelistOutcomeRetryRequest(
        platform="platform_example",
        account_slot=1,
    ) # CreateListingDelistOutcomeRetryRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Retry a sale's failed delist on one marketplace.
        api_response = api_instance.create_listing_delist_outcome_retry(id, create_listing_delist_outcome_retry_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_delist_outcome_retry: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_listing_delist_outcome_retry_request** | **CreateListingDelistOutcomeRetryRequest**|  |

### Return type

**CreateListingDelistOutcomeRetryResponse**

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

# **create_listing_duplicate**
> CreateListingDuplicateResponse create_listing_duplicate(id, create_listing_duplicate_request)

Copy a listing into 1-50 new drafts titled like the original (no \"[COPY]\" suffix; `duplicatedFromId` links back). Content, photos and overrides are copied; marketplace state, stats and sale state never are. Works on sold and archived listings too (list similar).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.create_listing_duplicate_response import CreateListingDuplicateResponse
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_duplicate_request import CreateListingDuplicateRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
    create_listing_duplicate_request = CreateListingDuplicateRequest(
        count=1,
        keep_photos=True,
        keep_platform_overrides=True,
        reset_sku=True,
        inventory="same",
    ) # CreateListingDuplicateRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Copy a listing into 1-50 new drafts titled like the original (no \"[COPY]\" suffix; `duplicatedFromId` links back). Content, photos and overrides are copied; marketplace state, stats and sale state never are. Works on sold and archived listings too (list similar).
        api_response = api_instance.create_listing_duplicate(id, create_listing_duplicate_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_duplicate: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_listing_duplicate_request** | **CreateListingDuplicateRequest**|  |

### Return type

**CreateListingDuplicateResponse**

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

# **create_listing_issue_dismiss**
> CreateListingIssueDismissResponse create_listing_issue_dismiss(key, create_listing_issue_dismiss_request)

Dismiss a listing issue for 7 or 30 days, or for good.

Returns { key, until } (until null = for good). The issue leaves the queue while it lasts.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.create_listing_issue_dismiss_response import CreateListingIssueDismissResponse
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_issue_dismiss_request import CreateListingIssueDismissRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
    key = "key_example" # str | The issue key (from GET /api/v1/listings/issues).
    create_listing_issue_dismiss_request = CreateListingIssueDismissRequest(
        days=None,
    ) # CreateListingIssueDismissRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Dismiss a listing issue for 7 or 30 days, or for good.
        api_response = api_instance.create_listing_issue_dismiss(key, create_listing_issue_dismiss_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_issue_dismiss: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **key** | **str**| The issue key (from GET /api/v1/listings/issues). |
 **create_listing_issue_dismiss_request** | **CreateListingIssueDismissRequest**|  |

### Return type

**CreateListingIssueDismissResponse**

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

# **create_listing_issue_ebay_variation**
> CreateListingIssueEbayVariationResponse create_listing_issue_ebay_variation(key, create_listing_issue_ebay_variation_request)

Resolve an ebay_multi_variation issue: split into variations, or pick the one variation.

`split`: the listing becomes a variation group with one option per eBay variation (the listing itself is the first option; prices and available quantities come from eBay), so each variation syncs on its own. `pick` with `sku`: the listing is that one eBay variation; its SKU is sent with every price/stock update. Returns { key, action, message, groupListingId?, sku? }. 409 when the issue has cleared or the listing is already split / picked; 400 when a split is refused (e.g. a variation without a SKU on eBay).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.create_listing_issue_ebay_variation_response import CreateListingIssueEbayVariationResponse
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_issue_ebay_variation_request import CreateListingIssueEbayVariationRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
    key = "key_example" # str | The issue key (from GET /api/v1/listings/issues).
    create_listing_issue_ebay_variation_request = CreateListingIssueEbayVariationRequest(
        action="split",
        sku="sku_example",
    ) # CreateListingIssueEbayVariationRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Resolve an ebay_multi_variation issue: split into variations, or pick the one variation.
        api_response = api_instance.create_listing_issue_ebay_variation(key, create_listing_issue_ebay_variation_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_issue_ebay_variation: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **key** | **str**| The issue key (from GET /api/v1/listings/issues). |
 **create_listing_issue_ebay_variation_request** | **CreateListingIssueEbayVariationRequest**|  |

### Return type

**CreateListingIssueEbayVariationResponse**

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

# **create_listing_issue_fix**
> CreateListingIssueFixResponse create_listing_issue_fix(key)

Run a listing issue's one-click fix.

delist (sold_but_live, partially_delisted), push_quantity, apply_price (the suggested price), retry_publish, check_status or link_inventory. Returns { key, verb, status, message, bulkJobId }: status `queued` (sent to the marketplace), `done` or `cleared` (nothing left to fix). 400 `manual_fix` for add_sku.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_issue_fix_response import CreateListingIssueFixResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
    key = "key_example" # str | The issue key (from GET /api/v1/listings/issues).

    # example passing only required values which don't have defaults set
    try:
        # Run a listing issue's one-click fix.
        api_response = api_instance.create_listing_issue_fix(key)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_issue_fix: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **key** | **str**| The issue key (from GET /api/v1/listings/issues). |

### Return type

**CreateListingIssueFixResponse**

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

# **create_listing_marketplace_fit**
> CreateListingMarketplaceFitResponse create_listing_marketplace_fit(create_listing_marketplace_fit_request)

Rank your marketplaces for an item: est. net after fees and price rules, days to sell, sell-through.

Pass `listingIds` (up to 200), or describe the item with `categoryId` (master category), `brand` and `price` (major units); `platforms` narrows the marketplaces (default: every one you are connected to). Each row: `listPriceCents` (per-platform override, else your price rules), `feeCents` and `feeSource` (schedule | history | flat), `estNetCents`, your `medianDaysToSell` and 30-day `sellThrough` there over the last 365 days for that category/brand, `sampleSize`, `estimated` (the segment had fewer than 5 sales there, so your overall figures were used), `score`, `recommended` (top 3) and a plain-words `reason`. Best first. A listingIds set with none of yours is a 404.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_marketplace_fit_request import CreateListingMarketplaceFitRequest
from crossly.model.listing.create_listing_marketplace_fit_response import CreateListingMarketplaceFitResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
    create_listing_marketplace_fit_request = CreateListingMarketplaceFitRequest(
        listing_ids=[
            "listing_ids_example",
        ],
        category_id="category_id_example",
        brand="brand_example",
        price=3.14,
        platforms=[
            "platforms_example",
        ],
    ) # CreateListingMarketplaceFitRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Rank your marketplaces for an item: est. net after fees and price rules, days to sell, sell-through.
        api_response = api_instance.create_listing_marketplace_fit(create_listing_marketplace_fit_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_marketplace_fit: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_listing_marketplace_fit_request** | **CreateListingMarketplaceFitRequest**|  |

### Return type

**CreateListingMarketplaceFitResponse**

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

# **create_listing_photo_cleanup**
> CreateListingPhotoCleanupResponse create_listing_photo_cleanup(create_listing_photo_cleanup_request)

Clean up listing photos in bulk: remove the background, white or colour background, auto-crop, square, shadow. Each edited photo becomes a new photo; the one it replaced is kept and can be put back. Metered against the plan's monthly photo edits (failed photos are free). Returns a jobId to poll.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_photo_cleanup_request import CreateListingPhotoCleanupRequest
from crossly.model.listing.create_listing_photo_cleanup_response import CreateListingPhotoCleanupResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
    create_listing_photo_cleanup_request = CreateListingPhotoCleanupRequest(
        listing_ids=[
            "listing_ids_example",
        ],
        bulk_batch_id="bulk_batch_id_example",
        batch_item_ids=[
            "batch_item_ids_example",
        ],
        ops=[
            "ops_example",
        ],
        photo_scope="cover",
        push_to_marketplaces=True,
    ) # CreateListingPhotoCleanupRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Clean up listing photos in bulk: remove the background, white or colour background, auto-crop, square, shadow. Each edited photo becomes a new photo; the one it replaced is kept and can be put back. Metered against the plan's monthly photo edits (failed photos are free). Returns a jobId to poll.
        api_response = api_instance.create_listing_photo_cleanup(create_listing_photo_cleanup_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_photo_cleanup: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_listing_photo_cleanup_request** | **CreateListingPhotoCleanupRequest**|  |

### Return type

**CreateListingPhotoCleanupResponse**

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

# **create_listing_photo_variant_revert**
> CreateListingPhotoVariantRevertResponse create_listing_photo_variant_revert(variant_id)

Put back the photo a cleanup replaced (409 when the edited photo is no longer on the listing).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.create_listing_photo_variant_revert_response import CreateListingPhotoVariantRevertResponse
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
    variant_id = "variantId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Put back the photo a cleanup replaced (409 when the edited photo is no longer on the listing).
        api_response = api_instance.create_listing_photo_variant_revert(variant_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_photo_variant_revert: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **variant_id** | **str**|  |

### Return type

**CreateListingPhotoVariantRevertResponse**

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

# **create_listing_proposal**
> ListingProposalResponse create_listing_proposal()

Propose listing changes for review.

Exactly one of: `{ listingIds, generate: { fields: [title, description, specifics, tags], instructions? } }` (the AI writes each listing in the background: 202 with `status: generating`, poll GET /:id), `{ items: [{ listingId, field, after }] }` (fields: title, description, price, condition, brand, size, colors, tags) or `{ rows }` (a bulk-update rows body with \"set\" ops only). Values equal to the listing's are dropped; ones the store's automation guardrails stop are `blocked` with a `reason`. 400 `ai_key_required` without a usable AI key, `proposal_not_stageable` for an op that is not a \"set\".

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.listing_proposal_response import ListingProposalResponse
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_proposal_request import CreateListingProposalRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
    create_listing_proposal_request = CreateListingProposalRequest(
        listing_ids=[
            "listing_ids_example",
        ],
        generate=CreateListingProposalRequestGenerate(
            fields=[
                CreateListingProposalRequestGenerateFieldsItem("tags"),
            ],
            instructions="instructions_example",
        ),
        items=[
            CreateListingProposalRequestItems(
                listing_id="listing_id_example",
                field="condition",
                after=None,
            ),
        ],
        rows=[
            CreateListingProposalRequestRows(
                id="id_example",
                fields={
                    "key": None,
                },
            ),
        ],
        label="label_example",
    ) # CreateListingProposalRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Propose listing changes for review.
        api_response = api_instance.create_listing_proposal(create_listing_proposal_request=create_listing_proposal_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_proposal: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_listing_proposal_request** | **CreateListingProposalRequest**|  | [optional]

### Return type

**ListingProposalResponse**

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

# **create_listing_proposal_apply**
> CreateListingProposalApplyResponse create_listing_proposal_apply(id)

Approve proposed changes.

Writes the chosen pending items (`itemIds`, or `all: true`) to the listings and pushes them to the marketplaces. An item whose listing changed since it was proposed, or that the guardrails stop, is `blocked` instead. Returns `proposal`, `applied`, `blocked`, `failed` and `changeSetId` (undo it with POST /v1/listings/change-sets/:id/revert). 409 `proposal_not_ready` while the AI is still writing it; 400 `proposal_nothing_pending` when none of the items sent is still pending.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.create_listing_proposal_apply_response import CreateListingProposalApplyResponse
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_proposal_apply_request import CreateListingProposalApplyRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
    create_listing_proposal_apply_request = CreateListingProposalApplyRequest(
        item_ids=[
            "item_ids_example",
        ],
        all=True,
    ) # CreateListingProposalApplyRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Approve proposed changes.
        api_response = api_instance.create_listing_proposal_apply(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_proposal_apply: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Approve proposed changes.
        api_response = api_instance.create_listing_proposal_apply(id, create_listing_proposal_apply_request=create_listing_proposal_apply_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_proposal_apply: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_listing_proposal_apply_request** | **CreateListingProposalApplyRequest**|  | [optional]

### Return type

**CreateListingProposalApplyResponse**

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

# **create_listing_proposal_regenerate**
> ListingProposalResponse create_listing_proposal_regenerate(id)

Rewrite proposed changes with a new instruction.

The AI writes the chosen pending items (`itemIds`; none = every pending one, at most 25 listings) again following `instructions`. Each counts as one AI enhancement. 409 `proposal_not_ready` while the AI is still writing it; 400 `proposal_nothing_pending` when none of the items sent is still pending.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.create_listing_proposal_regenerate_request import CreateListingProposalRegenerateRequest
from crossly.model.common.listing_proposal_response import ListingProposalResponse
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
    create_listing_proposal_regenerate_request = CreateListingProposalRegenerateRequest(
        instructions="instructions_example",
        item_ids=[
            "item_ids_example",
        ],
    ) # CreateListingProposalRegenerateRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Rewrite proposed changes with a new instruction.
        api_response = api_instance.create_listing_proposal_regenerate(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_proposal_regenerate: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Rewrite proposed changes with a new instruction.
        api_response = api_instance.create_listing_proposal_regenerate(id, create_listing_proposal_regenerate_request=create_listing_proposal_regenerate_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_proposal_regenerate: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_listing_proposal_regenerate_request** | **CreateListingProposalRegenerateRequest**|  | [optional]

### Return type

**ListingProposalResponse**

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

# **create_listing_proposal_reject**
> ListingProposalResponse create_listing_proposal_reject(id)

Reject proposed changes.

Rejects the chosen pending items (`itemIds`; none = every pending item). Nothing is written. 409 `proposal_not_ready` while the AI is still writing it; 400 `proposal_nothing_pending` when none of the items sent is still pending.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.inventory.create_inventory_csv_export_request import CreateInventoryCsvExportRequest
from crossly.model.common.listing_proposal_response import ListingProposalResponse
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
    create_inventory_csv_export_request = CreateInventoryCsvExportRequest(
        item_ids=[
            "item_ids_example",
        ],
    ) # CreateInventoryCsvExportRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Reject proposed changes.
        api_response = api_instance.create_listing_proposal_reject(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_proposal_reject: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Reject proposed changes.
        api_response = api_instance.create_listing_proposal_reject(id, create_inventory_csv_export_request=create_inventory_csv_export_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_proposal_reject: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_inventory_csv_export_request** | **CreateInventoryCsvExportRequest**|  | [optional]

### Return type

**ListingProposalResponse**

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

# **create_listing_publish_task_discard**
> CreateListingPublishTaskDiscardResponse create_listing_publish_task_discard(id)

Discard a failed publish task.

Moves a failed task to `done` as `discarded`; nothing is sent to the marketplace. 404 for a task that is not yours; 409 for one that is not failed or was already retried or discarded.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.create_listing_publish_task_discard_response import CreateListingPublishTaskDiscardResponse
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
        # Discard a failed publish task.
        api_response = api_instance.create_listing_publish_task_discard(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_publish_task_discard: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**CreateListingPublishTaskDiscardResponse**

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

# **create_listing_publish_task_retry**
> CreateListingPublishTaskRetryResponse create_listing_publish_task_retry(create_listing_publish_task_retry_request)

Retry failed publish tasks.

Body `{ taskIds: uuid[] (1-200), confirmOverFreeQuota? }`. Returns `{ retried: [{ taskId, bulkJobId }], skipped: [{ taskId, reason }] }`: a task that is not failed, already live on the marketplace, or refused by a plan or marketplace limit is skipped with the reason, never an error for the whole call.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_publish_task_retry_request import CreateListingPublishTaskRetryRequest
from crossly.model.listing.create_listing_publish_task_retry_response import CreateListingPublishTaskRetryResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
    create_listing_publish_task_retry_request = CreateListingPublishTaskRetryRequest(
        task_ids=[
            "task_ids_example",
        ],
        confirm_over_free_quota=True,
    ) # CreateListingPublishTaskRetryRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Retry failed publish tasks.
        api_response = api_instance.create_listing_publish_task_retry(create_listing_publish_task_retry_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_publish_task_retry: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_listing_publish_task_retry_request** | **CreateListingPublishTaskRetryRequest**|  |

### Return type

**CreateListingPublishTaskRetryResponse**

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

# **create_listing_revision_restore**
> CreateListingChangeSetRevertResponse create_listing_revision_restore(id, revision_id)

Restore a listing to an earlier version.

Puts the listing back to how it was before that revision: every field it or a later revision changed. 400 `revision_nothing_to_restore` when the listing already matches.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_change_set_revert_response import CreateListingChangeSetRevertResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
    revision_id = "revisionId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Restore a listing to an earlier version.
        api_response = api_instance.create_listing_revision_restore(id, revision_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_revision_restore: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **revision_id** | **str**|  |

### Return type

**CreateListingChangeSetRevertResponse**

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

# **create_listing_schedule**
> CreateListingScheduleResponse create_listing_schedule(create_listing_schedule_request)

Schedule a publish, delist or relist of listings for a time, or on a drip over days.

`verb` publish (default), delist or relist. mode `at`: every listing at `at`. mode `drip`: `perDay` a day from `startAt`, or spread across `times` (\"HH:MM\" in `tz`) each day. publish: `platforms` = where to publish (omitted = keep the ones booked); new marketplaces pass the plan, the monthly crosspost cap and the fee check (`confirmOverFreeQuota`). delist / relist: `platforms` omitted = every marketplace it is live on. Booking a listing again moves it. Returns { verb, scheduled, skipped[], firstAt, lastAt, days, message }.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.create_listing_schedule_request import CreateListingScheduleRequest
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_schedule_response import CreateListingScheduleResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
    create_listing_schedule_request = CreateListingScheduleRequest(
        ids=[
            "ids_example",
        ],
        verb="publish",
        mode="at",
        at=dateutil_parser('1970-01-01T00:00:00.00Z'),
        per_day=1,
        start_at=dateutil_parser('1970-01-01T00:00:00.00Z'),
        times=[
            "times_example",
        ],
        tz="tz_example",
        platforms=[
            "platforms_example",
        ],
        confirm_over_free_quota=True,
    ) # CreateListingScheduleRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Schedule a publish, delist or relist of listings for a time, or on a drip over days.
        api_response = api_instance.create_listing_schedule(create_listing_schedule_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_schedule: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_listing_schedule_request** | **CreateListingScheduleRequest**|  |

### Return type

**CreateListingScheduleResponse**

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

# **create_listing_search_parse**
> CreateListingSearchParseResponse create_listing_search_parse(create_listing_search_parse_request)

Turn a request in words (\"sold Nike over $50 this month\") into listings filters, a summary and a suggested saved-view name, on your AI key. Invalid filter keys are dropped and named in `dropped`.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.create_listing_search_parse_request import CreateListingSearchParseRequest
from crossly.model.listing.create_listing_search_parse_response import CreateListingSearchParseResponse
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
    create_listing_search_parse_request = CreateListingSearchParseRequest(
        q="q_example",
    ) # CreateListingSearchParseRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Turn a request in words (\"sold Nike over $50 this month\") into listings filters, a summary and a suggested saved-view name, on your AI key. Invalid filter keys are dropped and named in `dropped`.
        api_response = api_instance.create_listing_search_parse(create_listing_search_parse_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_search_parse: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_listing_search_parse_request** | **CreateListingSearchParseRequest**|  |

### Return type

**CreateListingSearchParseResponse**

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

# **create_listing_unschedule**
> CreateListingUnscheduleResponse create_listing_unschedule(id, create_listing_unschedule_request)

Take a listing off the scheduled queue.

Clears its scheduled publish (a draft stays a draft) and cancels its pending delist / relist. `verb` or `actionId` clears only that booking. Returns { listingId, cleared, message }.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.create_listing_unschedule_response import CreateListingUnscheduleResponse
from crossly.model.listing.create_listing_unschedule_request import CreateListingUnscheduleRequest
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
    create_listing_unschedule_request = CreateListingUnscheduleRequest(
        verb="publish",
        action_id="action_id_example",
    ) # CreateListingUnscheduleRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Take a listing off the scheduled queue.
        api_response = api_instance.create_listing_unschedule(id, create_listing_unschedule_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_unschedule: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_listing_unschedule_request** | **CreateListingUnscheduleRequest**|  |

### Return type

**CreateListingUnscheduleResponse**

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

# **create_listing_word_check**
> CreateListingWordCheckResponse create_listing_word_check()

Check a listing's words against the store's word alerts.

Body: { title?, description?, tags?, brand?, platforms? (marketplace ids; omitted = only the rules that apply everywhere, reported as \"all\"), overrides? ({ <platform>: { title?, description?, tags?, brand? } }, checked instead for that marketplace) }. Returns `blocked` (marketplaces a block hit stops) and `results` [{ platform, blocked, reason, hits: [{ ruleId, pattern, match, field, tagIndex?, start, end, severity, note }] }]. Nothing is saved.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_word_check_response import CreateListingWordCheckResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
        # Check a listing's words against the store's word alerts.
        api_response = api_instance.create_listing_word_check()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_word_check: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**CreateListingWordCheckResponse**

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

# **create_listing_word_rule**
> CreateListingWordRuleResponse create_listing_word_rule()

Add a word alert to the store.

Body: { platform? (a marketplace id or \"all\", default all), pattern (≤ 200 characters), match? (word: the whole word or phrase, any case | regex: your own pattern, any case), fields? (title, description, tags, brand; [] = all), severity? (warn | block: a block hit stops that marketplace's publish), note?, enabled? }. A regex that matches empty text or nests repeats is a 400. Returns the rule.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.create_listing_word_rule_response import CreateListingWordRuleResponse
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
        # Add a word alert to the store.
        api_response = api_instance.create_listing_word_rule()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_listing_word_rule: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**CreateListingWordRuleResponse**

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

# **create_live_destination**
> LiveDestinationResponse create_live_destination()

Add a simulcast destination: platform (youtube | facebook | tiktok | instagram | custom), streamKey, optional label, rtmpUrl (rtmp:// or rtmps://; YouTube, Facebook and Instagram default to their standard server) and enabled (on for new shows, default true). The key is stored encrypted and never returned.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.live_destination_response import LiveDestinationResponse
from crossly.model.common.error import Error
from crossly.model.live.create_live_destination_request import CreateLiveDestinationRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
    create_live_destination_request = CreateLiveDestinationRequest(
        platform="custom",
        stream_key="stream_key_example",
        label="label_example",
        rtmp_url="rtmp_url_example",
        enabled=True,
    ) # CreateLiveDestinationRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Add a simulcast destination: platform (youtube | facebook | tiktok | instagram | custom), streamKey, optional label, rtmpUrl (rtmp:// or rtmps://; YouTube, Facebook and Instagram default to their standard server) and enabled (on for new shows, default true). The key is stored encrypted and never returned.
        api_response = api_instance.create_live_destination(create_live_destination_request=create_live_destination_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_live_destination: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_live_destination_request** | **CreateLiveDestinationRequest**|  | [optional]

### Return type

**LiveDestinationResponse**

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

# **create_live_destination_test**
> LiveDestinationResponse create_live_destination_test(id)

Test a simulcast destination: connects to its server (TLS for rtmps) and saves the result as lastTestOk / lastTestError. Does not send the stream key or any video.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.live_destination_response import LiveDestinationResponse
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
        # Test a simulcast destination: connects to its server (TLS for rtmps) and saves the result as lastTestOk / lastTestError. Does not send the stream key or any video.
        api_response = api_instance.create_live_destination_test(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_live_destination_test: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**LiveDestinationResponse**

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

# **create_live_stream**
> LiveStreamResponse create_live_stream(create_live_stream_request)

Schedule a live show: title, start time, optional cover, category and the listings to feature (becomes the lineup, in order); `fromVault` names those that ship from your Crossly vault.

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
        from_vault=[
            CreateLiveStreamRequestFromVault(
                platform_listing_id="platform_listing_id_example",
                vault_item_id="vault_item_id_example",
            ),
        ],
        promote=UpdateLiveStreamPromoteRequest(
            story=True,
            push=True,
            email=True,
            share_card=True,
        ),
    ) # CreateLiveStreamRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Schedule a live show: title, start time, optional cover, category and the listings to feature (becomes the lineup, in order); `fromVault` names those that ship from your Crossly vault.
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

# **create_live_stream_clip**
> CreateLiveStreamClipResponse create_live_stream_clip(id)

Cut a shoppable clip from an ended show’s replay: startSec / endSec (at most 180 s apart), optional title and up to 12 of your listing ids it sells. Needs a Cloudflare Stream replay; the clip shows in the store profile’s Clips block.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.live.create_live_stream_clip_response import CreateLiveStreamClipResponse
from crossly.model.common.error import Error
from crossly.model.live.create_live_stream_clip_request import CreateLiveStreamClipRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
    create_live_stream_clip_request = CreateLiveStreamClipRequest(
        start_sec=None,
        end_sec=None,
        title="title_example",
        listing_ids=[
            "listing_ids_example",
        ],
    ) # CreateLiveStreamClipRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Cut a shoppable clip from an ended show’s replay: startSec / endSec (at most 180 s apart), optional title and up to 12 of your listing ids it sells. Needs a Cloudflare Stream replay; the clip shows in the store profile’s Clips block.
        api_response = api_instance.create_live_stream_clip(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_live_stream_clip: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Cut a shoppable clip from an ended show’s replay: startSec / endSec (at most 180 s apart), optional title and up to 12 of your listing ids it sells. Needs a Cloudflare Stream replay; the clip shows in the store profile’s Clips block.
        api_response = api_instance.create_live_stream_clip(id, create_live_stream_clip_request=create_live_stream_clip_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_live_stream_clip: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_live_stream_clip_request** | **CreateLiveStreamClipRequest**|  | [optional]

### Return type

**CreateLiveStreamClipResponse**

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

# **create_live_stream_next_lineup**
> CreateLiveStreamNextLineupResponse create_live_stream_next_lineup(create_live_stream_next_lineup_request)

Put a vaulted unit on the block: its Crossly listing joins the end of your next scheduled show, shipping from the vault when it sells. The unit must be one you sent in, on the shelf, with its item live on Crossly.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.live.create_live_stream_next_lineup_request import CreateLiveStreamNextLineupRequest
from crossly.model.live.create_live_stream_next_lineup_response import CreateLiveStreamNextLineupResponse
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
    create_live_stream_next_lineup_request = CreateLiveStreamNextLineupRequest(
        vault_item_id="vault_item_id_example",
    ) # CreateLiveStreamNextLineupRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Put a vaulted unit on the block: its Crossly listing joins the end of your next scheduled show, shipping from the vault when it sells. The unit must be one you sent in, on the shelf, with its item live on Crossly.
        api_response = api_instance.create_live_stream_next_lineup(create_live_stream_next_lineup_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->create_live_stream_next_lineup: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_live_stream_next_lineup_request** | **CreateLiveStreamNextLineupRequest**|  |

### Return type

**CreateLiveStreamNextLineupResponse**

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

Share a story: 1–10 slides played in order. Each slide is a photo or video plus optional overlays (positions are fractions of the 9:16 frame). Listing stickers must be your own Crossly listings and also tag the slide; @mentions must be real shops. audience: everyone | followers; expiresInHours: 6, 12, 24 or 48; publishAt (ISO, up to 30 days ahead) schedules it: buyers see it from then, and it expires its hours after.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.story.create_story_response import CreateStoryResponse
from crossly.model.story.create_story_request import CreateStoryRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
        publish_at="publish_at_example",
    ) # CreateStoryRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Share a story: 1–10 slides played in order. Each slide is a photo or video plus optional overlays (positions are fractions of the 9:16 frame). Listing stickers must be your own Crossly listings and also tag the slide; @mentions must be real shops. audience: everyone | followers; expiresInHours: 6, 12, 24 or 48; publishAt (ISO, up to 30 days ahead) schedules it: buyers see it from then, and it expires its hours after.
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

# **delete_listing_word_rule**
> DeleteListingWordRuleResponse delete_listing_word_rule(id)

Remove a word alert.

Removes the store's own rule (`deleted: true`). For a built-in it removes the store's changes, so Crossly's version applies again (`deleted: false`, `rule`).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.delete_listing_word_rule_response import DeleteListingWordRuleResponse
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
        # Remove a word alert.
        api_response = api_instance.delete_listing_word_rule(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->delete_listing_word_rule: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**DeleteListingWordRuleResponse**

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

# **delete_live_clip**
> DeleteLiveClipResponse delete_live_clip(clip_id)

Take a clip down.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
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
    api_instance = listings_api.ListingsApi(api_client)
    clip_id = "clipId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Take a clip down.
        api_response = api_instance.delete_live_clip(clip_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->delete_live_clip: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **clip_id** | **str**|  |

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

# **delete_live_destination**
> DeleteStoryResponse delete_live_destination(id)

Remove a simulcast destination. Refused while a live show is sending to it.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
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
    api_instance = listings_api.ListingsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Remove a simulcast destination. Refused while a live show is sending to it.
        api_response = api_instance.delete_live_destination(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->delete_live_destination: %s\n" % e)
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
> DeleteLiveClipResponse delete_rental_offer(platform_listing_id)

Stop offering a listing for rent (existing bookings stand).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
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
> DeleteLiveClipResponse delete_variation_group(id)

Dissolve a group. Its options stay as ordinary listings.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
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

# **get_listing_change_set**
> GetListingChangeSetResponse get_listing_change_set(id)

Get a change set with its revisions.

The change set and up to 200 of its revisions, each with its field `diff` ({ field: { from, to } }).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.listing.get_listing_change_set_response import GetListingChangeSetResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
        # Get a change set with its revisions.
        api_response = api_instance.get_listing_change_set(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->get_listing_change_set: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetListingChangeSetResponse**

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

# **get_listing_csv_column**
> GetListingCsvColumnResponse get_listing_csv_column()

The columns a listings CSV export can carry (master fields + each connected marketplace) and the saved presets.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.listing.get_listing_csv_column_response import GetListingCsvColumnResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
        # The columns a listings CSV export can carry (master fields + each connected marketplace) and the saved presets.
        api_response = api_instance.get_listing_csv_column()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->get_listing_csv_column: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetListingCsvColumnResponse**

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

# **get_listing_default**
> GetListingDefaultResponse get_listing_default()

Get the store's listing defaults.

`ai` ({ tone: neutral | friendly | professional | humorous, length: standard | concise, `fillOptionalFields`, `instructions` { title, description, condition }, `templates` [{ id, name, prompt }] }), `descriptionFooter` (appended to every published description), `marketplaceFooters` (a marketplace's own footer, instead of the store's), `defaultMarketplaces` (where a new listing starts; [] = every listable one), `photoFit` (marketplace id → crop | pad_white | pad_black: how its photos are fitted to its frame on publish; absent = as uploaded), `staleAfterDays`, `requireSku` and `version`.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.get_listing_default_response import GetListingDefaultResponse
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
        # Get the store's listing defaults.
        api_response = api_instance.get_listing_default()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->get_listing_default: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetListingDefaultResponse**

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

# **get_listing_issue_ebay_variation**
> GetListingIssueEbayVariationResponse get_listing_issue_ebay_variation(key)

An ebay_multi_variation issue's eBay variations, read live from eBay.

For an `ebay_multi_variation` issue (an eBay listing with variations that Crossly holds as one listing, so eBay refuses its price and stock updates). Returns { data: { key, itemId, title, url, axes, variations: [{ sku, specifics, label, price, currency, available, pictureUrl }], splitBlockedReason } }. Resolve it with POST /api/v1/listings/issues/:key/ebay-variations.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.get_listing_issue_ebay_variation_response import GetListingIssueEbayVariationResponse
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
    key = "key_example" # str | The issue key (from GET /api/v1/listings/issues).

    # example passing only required values which don't have defaults set
    try:
        # An ebay_multi_variation issue's eBay variations, read live from eBay.
        api_response = api_instance.get_listing_issue_ebay_variation(key)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->get_listing_issue_ebay_variation: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **key** | **str**| The issue key (from GET /api/v1/listings/issues). |

### Return type

**GetListingIssueEbayVariationResponse**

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

# **get_listing_photo_cleanup**
> GetListingPhotoCleanupResponse get_listing_photo_cleanup(job_id)

A photo cleanup's progress and every photo it replaced (sourceUrl → url, with the variant id to revert).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.get_listing_photo_cleanup_response import GetListingPhotoCleanupResponse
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
    job_id = "jobId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # A photo cleanup's progress and every photo it replaced (sourceUrl → url, with the variant id to revert).
        api_response = api_instance.get_listing_photo_cleanup(job_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->get_listing_photo_cleanup: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **job_id** | **str**|  |

### Return type

**GetListingPhotoCleanupResponse**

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

# **get_listing_proposal**
> ListingProposalResponse get_listing_proposal(id)

Get a proposal with its items.

Every item: the listing, the `field`, `before` (its value when proposed) and `after` (the proposed value), `status` and, when blocked or failed, the `reason`. Poll it while `status` is `generating`.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.listing_proposal_response import ListingProposalResponse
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
        # Get a proposal with its items.
        api_response = api_instance.get_listing_proposal(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->get_listing_proposal: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**ListingProposalResponse**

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

# **get_listing_word_rule**
> GetListingWordRuleResponse get_listing_word_rule()

List the store's word alerts.

`rules`: [{ id, platform (a marketplace id or \"all\"), pattern, match (word | regex), fields ([] = title, description, tags and brand), severity (warn | block), note, enabled, builtIn }]. Crossly's built-ins come first with id `default:<key>`; a block-severity hit stops that marketplace's publish.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.get_listing_word_rule_response import GetListingWordRuleResponse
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
        # List the store's word alerts.
        api_response = api_instance.get_listing_word_rule()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->get_listing_word_rule: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetListingWordRuleResponse**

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

# **get_live_destination**
> GetLiveDestinationResponse get_live_destination()

The store's simulcast destinations: your YouTube, Facebook, TikTok, Instagram or other RTMP channels a live show is re-broadcast to. Each has its server URL, the last four characters of its stream key, whether new shows use it, and its last test. supported=false when this deployment's video provider cannot re-broadcast.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.live.get_live_destination_response import GetLiveDestinationResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
        # The store's simulcast destinations: your YouTube, Facebook, TikTok, Instagram or other RTMP channels a live show is re-broadcast to. Each has its server URL, the last four characters of its stream key, whether new shows use it, and its last test. supported=false when this deployment's video provider cannot re-broadcast.
        api_response = api_instance.get_live_destination()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->get_live_destination: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetLiveDestinationResponse**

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

# **get_live_setting**
> GetLiveSettingResponse get_live_setting()

The store's live-show defaults: the control room's preselected auction length (seconds), the blocked chat words every new show starts with, and the giveaway tool's starting entry rule (follow | comment + keyword | tip) and winner count.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.live.get_live_setting_response import GetLiveSettingResponse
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
        # The store's live-show defaults: the control room's preselected auction length (seconds), the blocked chat words every new show starts with, and the giveaway tool's starting entry rule (follow | comment + keyword | tip) and winner count.
        api_response = api_instance.get_live_setting()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->get_live_setting: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetLiveSettingResponse**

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

# **get_live_show_upcoming**
> GetLiveShowUpcomingResponse get_live_show_upcoming()

Your shows that can still take listings (scheduled or live), soonest first. include=whatnot also says whether Whatnot shows can be listed (not yet: Whatnot has no show list wire).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.live.get_live_show_upcoming_response import GetLiveShowUpcomingResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
    include = "include_example" # str |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Your shows that can still take listings (scheduled or live), soonest first. include=whatnot also says whether Whatnot shows can be listed (not yet: Whatnot has no show list wire).
        api_response = api_instance.get_live_show_upcoming(include=include)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->get_live_show_upcoming: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **include** | **str**|  | [optional]

### Return type

**GetLiveShowUpcomingResponse**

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

# **get_live_stream_analytic**
> GetLiveStreamAnalyticResponse get_live_stream_analytic(id)

A show’s analytics: viewers and sales per minute (points), peak and average viewers, watch minutes, gross and net sales (cents), items sold, tips, new followers, chat messages, giveaway entries, a row per pinned / auctioned / sold item (pinned time, auctions, sold, gross, viewers while shown, conversion 0-1) and a timeline of pins, auctions and sales.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.live.get_live_stream_analytic_response import GetLiveStreamAnalyticResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
        # A show’s analytics: viewers and sales per minute (points), peak and average viewers, watch minutes, gross and net sales (cents), items sold, tips, new followers, chat messages, giveaway entries, a row per pinned / auctioned / sold item (pinned time, auctions, sold, gross, viewers while shown, conversion 0-1) and a timeline of pins, auctions and sales.
        api_response = api_instance.get_live_stream_analytic(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->get_live_stream_analytic: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetLiveStreamAnalyticResponse**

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

# **get_live_stream_destination**
> GetLiveStreamDestinationResponse get_live_stream_destination(id)

Where the show is re-broadcast: every destination of its store with on (sent there), status (off | pending | live | waiting | error | ended | unsupported) and error, plus the show page URL and the overlay line pointing viewers elsewhere back to Crossly's chat and checkout.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.live.get_live_stream_destination_response import GetLiveStreamDestinationResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
        # Where the show is re-broadcast: every destination of its store with on (sent there), status (off | pending | live | waiting | error | ended | unsupported) and error, plus the show page URL and the overlay line pointing viewers elsewhere back to Crossly's chat and checkout.
        api_response = api_instance.get_live_stream_destination(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->get_live_stream_destination: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetLiveStreamDestinationResponse**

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

# **get_live_stream_promote**
> GetLiveStreamPromoteResponse get_live_stream_promote(id)

A show’s promo state: its own toggles (overrides), the store defaults, the effective toggles, when the 15-minute reminder is due and what was already sent (stories, pushes, email).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.live.get_live_stream_promote_response import GetLiveStreamPromoteResponse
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
        # A show’s promo state: its own toggles (overrides), the store defaults, the effective toggles, when the 15-minute reminder is due and what was already sent (stories, pushes, email).
        api_response = api_instance.get_live_stream_promote(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->get_live_stream_promote: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetLiveStreamPromoteResponse**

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

# **get_live_stream_promote_setting**
> GetLiveStreamPromoteSettingResponse get_live_stream_promote_setting()

Your store’s live show promo defaults: story, push, email and shareCard toggles, the lookbook the subscriber email features and its postal footer (emailReady says whether email can send).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.live.get_live_stream_promote_setting_response import GetLiveStreamPromoteSettingResponse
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
        # Your store’s live show promo defaults: story, push, email and shareCard toggles, the lookbook the subscriber email features and its postal footer (emailReady says whether email can send).
        api_response = api_instance.get_live_stream_promote_setting()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->get_live_stream_promote_setting: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetLiveStreamPromoteSettingResponse**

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

# **get_story_analytic**
> GetStoryAnalyticResponse get_story_analytic(id)

One story run’s numbers (the run the slide id belongs to, live or expired): views (distinct buyers on the first slide), completionPct (reached the last slide), stickerClicks / stickerClickers, addToCarts, attributedSales (Crossly purchases from you by a sticker tapper within 24 h of the tap: count, grossCents) and per slide viewers, reachedPct and dropOffPct. status: scheduled | live | expired.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.story.get_story_analytic_response import GetStoryAnalyticResponse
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
        # One story run’s numbers (the run the slide id belongs to, live or expired): views (distinct buyers on the first slide), completionPct (reached the last slide), stickerClicks / stickerClickers, addToCarts, attributedSales (Crossly purchases from you by a sticker tapper within 24 h of the tap: count, grossCents) and per slide viewers, reachedPct and dropOffPct. status: scheduled | live | expired.
        api_response = api_instance.get_story_analytic(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->get_story_analytic: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetStoryAnalyticResponse**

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

# **list_calendar**
> ListCalendarResponse list_calendar()

Your store calendar: scheduled listings, drops, live shows, sales, events, rentals, workflow runs, vacation, tax deadlines and goal period ends.

Soonest first. Each entry: `kind`, `source` (the exact feature, e.g. brand_drop or auction), `title`, `startsAt` / `endsAt` (ISO 8601; an all-day entry runs 00:00Z to 00:00Z the day after its last), `href` (the dashboard page that manages it) and `conflict` with `conflicts[]` ({ id, reason }) when it clashes with another entry: a drop during a live show, a timed sale while you are on vacation. Default window: a week back to 60 days ahead; at most 186 days. `meta.partial` is true when a source could not be read.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.common.list_calendar_response import ListCalendarResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
    _from = "from_example" # str | Start: YYYY-MM-DD or an ISO 8601 date-time. (optional)
    to = "to_example" # str | End: YYYY-MM-DD (that whole day) or an ISO 8601 date-time. (optional)
    kinds = "kinds_example" # str | Comma list of kinds: scheduled_publish, drop, live_show, sale, event, rental, workflow_run, vacation, tax_deadline, goal_period_end, appointment. Default: every kind. (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Your store calendar: scheduled listings, drops, live shows, sales, events, rentals, workflow runs, vacation, tax deadlines and goal period ends.
        api_response = api_instance.list_calendar(_from=_from, to=to, kinds=kinds)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->list_calendar: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **_from** | **str**| Start: YYYY-MM-DD or an ISO 8601 date-time. | [optional]
 **to** | **str**| End: YYYY-MM-DD (that whole day) or an ISO 8601 date-time. | [optional]
 **kinds** | **str**| Comma list of kinds: scheduled_publish, drop, live_show, sale, event, rental, workflow_run, vacation, tax_deadline, goal_period_end, appointment. Default: every kind. | [optional]

### Return type

**ListCalendarResponse**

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

# **list_listing_change_sets**
> ListListingChangeSetsResponse list_listing_change_sets()

List change sets (edits that can be undone).

Every action that changed listings: `source` (editor, bulk_edit, grid, ai_improve, repricer, workflow, api, mcp, restore, revert), `rowCount` listings, the `fields` it touched, who made it (`actor.kind`: user, member, workflow, ai, api, mcp, system), `revertedAt` once undone and a `sample` of its listings. Filter with `source`. Kept 90 days. Newest first, keyset-paged: pass `meta.nextBefore` as `before` for the next page; absent on the last page.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.listing.list_listing_change_sets_response import ListListingChangeSetsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
    limit = 3.14 # float |  (optional)
    before = "before_example" # str |  (optional)
    source = "api" # str |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # List change sets (edits that can be undone).
        api_response = api_instance.list_listing_change_sets(limit=limit, before=before, source=source)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->list_listing_change_sets: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **limit** | **float**|  | [optional]
 **before** | **str**|  | [optional]
 **source** | **str**|  | [optional]

### Return type

**ListListingChangeSetsResponse**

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

# **list_listing_delist_outcomes**
> ListListingDelistOutcomesResponse list_listing_delist_outcomes()

List delist outcomes: per sale, what happened on every other marketplace.

Sales newest first, the last 60 days by default (`from` reaches further, up to 90). Each row: `saleId`, `listingId`, `listingTitle`, `soldOn`, `detectedAt`, `qtySold`, `qtyRemaining` and `outcomes[]` ({ platform, accountSlot, code, at, error, attempt }), code one of delisted, delisted_after_offer_cancel, qty_decremented, not_listed, already_delisted, disabled_by_policy, failed_connection, failed_unexpected, pending. `status` narrows to sales with a failed outcome, one still pending, or all settled (done). Retry a failed one with POST /api/v1/listings/delist-outcomes/:saleId/retry.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.listing.list_listing_delist_outcomes_response import ListListingDelistOutcomesResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
    _from = "from_example" # str | Only sales from this time on (ISO date or date-time). (optional)
    status = "all" # str |  (optional)
    listing_id = "listingId_example" # str | Only this listing's sales. (optional)
    page = 1 # int |  (optional)
    limit = 1 # int |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # List delist outcomes: per sale, what happened on every other marketplace.
        api_response = api_instance.list_listing_delist_outcomes(_from=_from, status=status, listing_id=listing_id, page=page, limit=limit)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->list_listing_delist_outcomes: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **_from** | **str**| Only sales from this time on (ISO date or date-time). | [optional]
 **status** | **str**|  | [optional]
 **listing_id** | **str**| Only this listing&#39;s sales. | [optional]
 **page** | **int**|  | [optional]
 **limit** | **int**|  | [optional]

### Return type

**ListListingDelistOutcomesResponse**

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

# **list_listing_issues**
> ListListingIssuesResponse list_listing_issues()

List listing issues: what needs attention across the inventory, each with a one-click fix.

Open (not dismissed) issues, most severe first. Each: `key`, `type` (one of sold_but_live, partially_delisted, qty_mismatch, price_drift, missing_sku, publish_failed, stale_sync, unlinked_live, platform_hidden, ebay_multi_variation), `severity`, `listingId`, `listingTitle`, `platform`, `accountSlot`, `reason`, `fix` ({ verb, label }), and for qty_mismatch `listedQuantity` / `expectedQuantity`, for price_drift `listedPrice` / `suggestedPrice` / `currency`. `meta.counts` holds the open issues per type whatever `type` filter is on. Fix one with POST /api/v1/listings/issues/:key/fix, set one aside with POST /api/v1/listings/issues/:key/dismiss.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.list_listing_issues_response import ListListingIssuesResponse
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
    type = "all" # str |  (optional)
    listing_id = "listingId_example" # str | Only this listing's issues. (optional)
    page = 1 # int |  (optional)
    limit = 1 # int |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # List listing issues: what needs attention across the inventory, each with a one-click fix.
        api_response = api_instance.list_listing_issues(type=type, listing_id=listing_id, page=page, limit=limit)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->list_listing_issues: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **type** | **str**|  | [optional]
 **listing_id** | **str**| Only this listing&#39;s issues. | [optional]
 **page** | **int**|  | [optional]
 **limit** | **int**|  | [optional]

### Return type

**ListListingIssuesResponse**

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

# **list_listing_proposals**
> ListListingProposalsResponse list_listing_proposals()

List proposed listing changes.

Proposals waiting for review or already reviewed: `source` (ai_bulk, mcp, workflow, manual, api), `status` (generating, open, closed, failed), item `counts` by status (pending, applied, rejected, blocked, failed) and `listingCount`. Filter with `status` (open, closed, all) and `source`. Newest first, keyset-paged: pass `meta.nextBefore` as `before` for the next page.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.list_listing_proposals_response import ListListingProposalsResponse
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
    status = "all" # str |  (optional)
    source = "api" # str |  (optional)
    limit = 3.14 # float |  (optional)
    before = "before_example" # str |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # List proposed listing changes.
        api_response = api_instance.list_listing_proposals(status=status, source=source, limit=limit, before=before)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->list_listing_proposals: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **status** | **str**|  | [optional]
 **source** | **str**|  | [optional]
 **limit** | **float**|  | [optional]
 **before** | **str**|  | [optional]

### Return type

**ListListingProposalsResponse**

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

# **list_listing_publish_tasks**
> ListListingPublishTasksResponse list_listing_publish_tasks()

List publish tasks (the Publishing queue).

One row per listing × marketplace of a crosspost, update, delist or relist job in the last 30 days, newest first. `state`: `active` (default), `failed` or `done`. Optional `platform`, `listingId`. Keyset paging: pass `meta.nextCursor` back as `cursor`. `meta.counts` holds the total per state. Retry failed tasks with POST /v1/listings/publish-tasks/retry.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.list_listing_publish_tasks_response import ListListingPublishTasksResponse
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
    state = "active" # str |  (optional)
    limit = 3.14 # float |  (optional)
    cursor = "cursor_example" # str |  (optional)
    platform = "platform_example" # str |  (optional)
    listing_id = "listingId_example" # str |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # List publish tasks (the Publishing queue).
        api_response = api_instance.list_listing_publish_tasks(state=state, limit=limit, cursor=cursor, platform=platform, listing_id=listing_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->list_listing_publish_tasks: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **state** | **str**|  | [optional]
 **limit** | **float**|  | [optional]
 **cursor** | **str**|  | [optional]
 **platform** | **str**|  | [optional]
 **listing_id** | **str**|  | [optional]

### Return type

**ListListingPublishTasksResponse**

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

# **list_listing_revisions**
> ListListingRevisionsResponse list_listing_revisions(id)

List a listing's revisions.

Each revision: `diff` ({ field: { from, to } } over title, description, price, quantity, condition, brand, size, color, tags, sku, images, category), the change set it belongs to (`changeSetId`, `source`, `label`), who made it (`actor`) and `revertedAt` when that change set was undone. Newest first, keyset-paged: pass `meta.nextBefore` as `before` for the next page; absent on the last page.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.listing.list_listing_revisions_response import ListListingRevisionsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
    limit = 3.14 # float |  (optional)
    before = "before_example" # str |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # List a listing's revisions.
        api_response = api_instance.list_listing_revisions(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->list_listing_revisions: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # List a listing's revisions.
        api_response = api_instance.list_listing_revisions(id, limit=limit, before=before)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->list_listing_revisions: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **limit** | **float**|  | [optional]
 **before** | **str**|  | [optional]

### Return type

**ListListingRevisionsResponse**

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

# **list_listing_scheduled**
> ListListingScheduledResponse list_listing_scheduled()

List the scheduled queue: every publish, delist and relist booked in a window, soonest first.

Each entry: `key`, `listingId`, `title`, `imageUrl`, `listingStatus`, `verb` (publish, delist or relist), `platforms` (null = every marketplace the listing is live on when it fires), `runAt` and `actionId` (the delist / relist booking; null for a publish). Default window: now to 31 days on, at most 62 days. `meta` holds the window. Book or move with POST /api/v1/listings/schedule, clear with POST /api/v1/listings/:id/unschedule.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.list_listing_scheduled_response import ListListingScheduledResponse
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
    _from = dateutil_parser('1970-01-01T00:00:00.00Z') # datetime |  (optional)
    to = dateutil_parser('1970-01-01T00:00:00.00Z') # datetime |  (optional)
    verb = "publish" # str |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # List the scheduled queue: every publish, delist and relist booked in a window, soonest first.
        api_response = api_instance.list_listing_scheduled(_from=_from, to=to, verb=verb)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->list_listing_scheduled: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **_from** | **datetime**|  | [optional]
 **to** | **datetime**|  | [optional]
 **verb** | **str**|  | [optional]

### Return type

**ListListingScheduledResponse**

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

Each row carries `pricing`: `avgAsking` (average price across its active marketplace rows, per-platform overrides and price rules applied) and `avgSale` (average price per unit sold, refunds netted), each `{ amount, currency, count }` or null. Never averaged across currencies. `clientReferenceId` is your own id for the listing (set on create or PATCH), null when you gave none; another app’s reference is never shown. `dashboardUrl` is the listing’s page in the seller dashboard (https://crossly.net/listings/<id>/edit): link a seller there.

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
    client_reference_id = "clientReferenceId_example" # str | Only the listing carrying this clientReferenceId of yours (exact match; reaches chain children). (optional)
    sku = "sku_example" # str | Exact SKU match: look up the row a supplier product maps to. (optional)
    updated_since = dateutil_parser('1970-01-01T00:00:00.00Z') # datetime | Only rows created or changed at or after this time (ISO 8601), oldest change first. Poll with the updatedAt of the last row you saw. (optional)
    kind = "physical" # str | Physical goods or Web3 assets (NFT listings). Omit for both. (optional)
    tag = [
        "tag_example",
    ] # [str] | Only listings carrying ANY of these tags (case-insensitive): repeat `tag` or comma-separate. (optional)
    still_live = True # bool | Only listings still active on at least one marketplace. With status=sold: sold items still buyable somewhere (a delist failed, is pending or never ran). (optional)
    assignee = "assignee_example" # str | Work assignment: 'me' (your own seat), 'none' (unassigned), 'any' (assigned to someone) or a team member id. (optional)
    sort_by = "created_at" # str | Order (default created_at). health = quality score (asc = worst first); days_listed = days since first listed (desc = stalest first); last_price_change = when the price last changed (asc = longest unchanged); likes / watchers / views = current marketplace engagement summed across channels. Ignored with updatedSince (a cursor walks oldest change first). (optional)
    sort_order = "asc" # str | Default desc. (optional)
    listed_days_min = 0 # int | Listed at least this many days. (optional)
    listed_days_max = 0 # int | Listed at most this many days. (optional)
    no_price_change_days = 1 # int | The price has not changed for at least this many days. (optional)
    engagement_min = 1 # int | At least this many likes + watchers across the listing's marketplaces. (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # List active platform listings.
        api_response = api_instance.list_listings(page=page, limit=limit, platform=platform, status=status, client_reference_id=client_reference_id, sku=sku, updated_since=updated_since, kind=kind, tag=tag, still_live=still_live, assignee=assignee, sort_by=sort_by, sort_order=sort_order, listed_days_min=listed_days_min, listed_days_max=listed_days_max, no_price_change_days=no_price_change_days, engagement_min=engagement_min)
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
 **client_reference_id** | **str**| Only the listing carrying this clientReferenceId of yours (exact match; reaches chain children). | [optional]
 **sku** | **str**| Exact SKU match: look up the row a supplier product maps to. | [optional]
 **updated_since** | **datetime**| Only rows created or changed at or after this time (ISO 8601), oldest change first. Poll with the updatedAt of the last row you saw. | [optional]
 **kind** | **str**| Physical goods or Web3 assets (NFT listings). Omit for both. | [optional]
 **tag** | **[str]**| Only listings carrying ANY of these tags (case-insensitive): repeat &#x60;tag&#x60; or comma-separate. | [optional]
 **still_live** | **bool**| Only listings still active on at least one marketplace. With status&#x3D;sold: sold items still buyable somewhere (a delist failed, is pending or never ran). | [optional]
 **assignee** | **str**| Work assignment: &#39;me&#39; (your own seat), &#39;none&#39; (unassigned), &#39;any&#39; (assigned to someone) or a team member id. | [optional]
 **sort_by** | **str**| Order (default created_at). health &#x3D; quality score (asc &#x3D; worst first); days_listed &#x3D; days since first listed (desc &#x3D; stalest first); last_price_change &#x3D; when the price last changed (asc &#x3D; longest unchanged); likes / watchers / views &#x3D; current marketplace engagement summed across channels. Ignored with updatedSince (a cursor walks oldest change first). | [optional]
 **sort_order** | **str**| Default desc. | [optional]
 **listed_days_min** | **int**| Listed at least this many days. | [optional]
 **listed_days_max** | **int**| Listed at most this many days. | [optional]
 **no_price_change_days** | **int**| The price has not changed for at least this many days. | [optional]
 **engagement_min** | **int**| At least this many likes + watchers across the listing&#39;s marketplaces. | [optional]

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

# **list_live_stream_clips**
> ListLiveStreamClipsResponse list_live_stream_clips(id)

The show’s shoppable clips, newest first: title, playback + thumbnail URLs, the range of the replay it was cut from and the listings it sells.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.live.list_live_stream_clips_response import ListLiveStreamClipsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
        # The show’s shoppable clips, newest first: title, playback + thumbnail URLs, the range of the replay it was cut from and the listings it sells.
        api_response = api_instance.list_live_stream_clips(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->list_live_stream_clips: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**ListLiveStreamClipsResponse**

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

# **list_story_auto**
> ListStoryAutoResponse list_story_auto()

Auto-stories: stories Crossly posts for you (new_listings: the day’s new listings each evening; drop_starting: a drop in its last hour; price_drops: 3+ markdowns in a day; going_live: a live show starting). Each kind with enabled and the workflow behind it.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.story.list_story_auto_response import ListStoryAutoResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
        # Auto-stories: stories Crossly posts for you (new_listings: the day’s new listings each evening; drop_starting: a drop in its last hour; price_drops: 3+ markdowns in a day; going_live: a live show starting). Each kind with enabled and the workflow behind it.
        api_response = api_instance.list_story_auto()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->list_story_auto: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListStoryAutoResponse**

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
> UpdateListingResponse update_listing(id, update_listing_request)

Edit a listing and fan out update jobs to existing platform listings.

The fields to change go in `changes` (a sparse object, e.g. `{ \"changes\": { \"price\": 24.99 } }`). `data` is accepted as an alias of `changes` (the name create and bulk create use); sending both is a 400. Omit `platforms` to push the edit everywhere the listing is live. `clientReferenceId` sets (null clears) your own id for the listing; a body with only it needs no `changes`. A `listings:draft` token may edit draft listings only (403 insufficient_scope otherwise), except a clientReferenceId-only body.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.update_listing_response import UpdateListingResponse
from crossly.model.common.error import Error
from crossly.model.listing.update_listing_request import UpdateListingRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
    update_listing_request = UpdateListingRequest(
        changes={
            "key": None,
        },
        ai_media_urls=[
            "ai_media_urls_example",
        ],
        ai_media_declared=True,
        platforms=[
            "platforms_example",
        ],
        storefront_id="ffffffff-ffff-ffff-ffff-ffffffffffff",
        automation_assigned_rule_ids=[
            "ffffffff-ffff-ffff-ffff-ffffffffffff",
        ],
        automation_blocked_rule_ids=[
            "ffffffff-ffff-ffff-ffff-ffffffffffff",
        ],
        automation_assigned_chain_ids=[
            "ffffffff-ffff-ffff-ffff-ffffffffffff",
        ],
        automation_blocked_chain_ids=[
            "ffffffff-ffff-ffff-ffff-ffffffffffff",
        ],
        workflow_assigned_ids=[
            "ffffffff-ffff-ffff-ffff-ffffffffffff",
        ],
        workflow_blocked_ids=[
            "ffffffff-ffff-ffff-ffff-ffffffffffff",
        ],
        category_id="category_id_example",
        item_specifics={
            "key": None,
        },
        strict_item_specifics=True,
        condition="new",
        brand="brand_example",
        overrides={
            "key": {
                "key": UpdateListingRequestOverridesValueValue(None),
            },
        },
        policies=UpdateListingRequestPolicies(
            return_preset_id="ffffffff-ffff-ffff-ffff-ffffffffffff",
            shipping_preset_id="ffffffff-ffff-ffff-ffff-ffffffffffff",
            payment_preset_id="ffffffff-ffff-ffff-ffff-ffffffffffff",
        ),
        package_weight_and_size=None,
        listing_policies=None,
        shipping_details=None,
        dispatch_time_max=None,
        shipping_package_details=None,
        client_reference_id="client_reference_id_example",
        data={
            "key": None,
        },
    ) # UpdateListingRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Edit a listing and fan out update jobs to existing platform listings.
        api_response = api_instance.update_listing(id, update_listing_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->update_listing: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_listing_request** | **UpdateListingRequest**|  |

### Return type

**UpdateListingResponse**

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

# **update_listing_csv_preset**
> UpdateListingCsvPresetResponse update_listing_csv_preset()

Replace the store's saved listings CSV column presets ({ presets: [{ id?, name, columns: [{ key, header }] }] }).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.listing.update_listing_csv_preset_response import UpdateListingCsvPresetResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
        # Replace the store's saved listings CSV column presets ({ presets: [{ id?, name, columns: [{ key, header }] }] }).
        api_response = api_instance.update_listing_csv_preset()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->update_listing_csv_preset: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**UpdateListingCsvPresetResponse**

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

# **update_listing_default**
> UpdateListingDefaultResponse update_listing_default()

Update the store's listing defaults.

Only the fields sent change. `ai` merges one level deep (`{ ai: { tone: \"friendly\" } }` keeps the rest); `ai.templates` (at most 10, each { id?, name, prompt }; a template without an id gets one), `marketplaceFooters`, `defaultMarketplaces` and `photoFit` (marketplace id → none | crop | pad_white | pad_black) replace the whole list or map. Unknown keys are a 400. Send `expectedVersion` to refuse a save over a newer one (409). Returns the listing defaults.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.listing.update_listing_default_response import UpdateListingDefaultResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
        # Update the store's listing defaults.
        api_response = api_instance.update_listing_default()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->update_listing_default: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**UpdateListingDefaultResponse**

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

# **update_listing_word_rule**
> CreateListingWordRuleResponse update_listing_word_rule(id)

Change a word alert.

Only the fields sent change ({ platform? (a marketplace id or \"all\", default all), pattern (≤ 200 characters), match? (word: the whole word or phrase, any case | regex: your own pattern, any case), fields? (title, description, tags, brand; [] = all), severity? (warn | block: a block hit stops that marketplace's publish), note?, enabled? }). A built-in (`default:<key>`) takes only `enabled` and `severity`. Returns the rule.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.listing.create_listing_word_rule_response import CreateListingWordRuleResponse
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
        # Change a word alert.
        api_response = api_instance.update_listing_word_rule(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->update_listing_word_rule: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**CreateListingWordRuleResponse**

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

# **update_live_destination**
> LiveDestinationResponse update_live_destination(id)

Change a simulcast destination: label, rtmpUrl, streamKey (replaces the saved key) or enabled (on for new shows).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.live_destination_response import LiveDestinationResponse
from crossly.model.common.error import Error
from crossly.model.live.update_live_destination_request import UpdateLiveDestinationRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
    update_live_destination_request = UpdateLiveDestinationRequest(
        label="label_example",
        rtmp_url="rtmp_url_example",
        stream_key="stream_key_example",
        enabled=True,
    ) # UpdateLiveDestinationRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Change a simulcast destination: label, rtmpUrl, streamKey (replaces the saved key) or enabled (on for new shows).
        api_response = api_instance.update_live_destination(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->update_live_destination: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Change a simulcast destination: label, rtmpUrl, streamKey (replaces the saved key) or enabled (on for new shows).
        api_response = api_instance.update_live_destination(id, update_live_destination_request=update_live_destination_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->update_live_destination: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_live_destination_request** | **UpdateLiveDestinationRequest**|  | [optional]

### Return type

**LiveDestinationResponse**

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

# **update_live_setting**
> GetLiveSettingResponse update_live_setting()

Change the store’s live-show defaults (any subset): auctionSeconds (15, 30, 60, 120 or 300), chatBannedKeywords (replaces the list; copied onto shows scheduled after this), giveaway { entryMethod, entryKeyword (comment only), winnersCount 1–50 }.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.live.get_live_setting_response import GetLiveSettingResponse
from crossly.model.live.update_live_setting_request import UpdateLiveSettingRequest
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
    update_live_setting_request = UpdateLiveSettingRequest(
        auction_seconds=3.14,
        chat_banned_keywords=[
            "chat_banned_keywords_example",
        ],
        giveaway=UpdateLiveSettingRequestGiveaway(
            entry_method="follow",
            entry_keyword="entry_keyword_example",
            winners_count=3.14,
        ),
    ) # UpdateLiveSettingRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Change the store’s live-show defaults (any subset): auctionSeconds (15, 30, 60, 120 or 300), chatBannedKeywords (replaces the list; copied onto shows scheduled after this), giveaway { entryMethod, entryKeyword (comment only), winnersCount 1–50 }.
        api_response = api_instance.update_live_setting(update_live_setting_request=update_live_setting_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->update_live_setting: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_live_setting_request** | **UpdateLiveSettingRequest**|  | [optional]

### Return type

**GetLiveSettingResponse**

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

# **update_live_stream_destination**
> GetLiveStreamDestinationResponse update_live_stream_destination(id)

Choose where the show is re-broadcast: destinationIds replaces the set. On a live show a newly chosen destination starts at once and a dropped one stops; refused once the show has ended.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.live.update_live_stream_destination_request import UpdateLiveStreamDestinationRequest
from crossly.model.live.get_live_stream_destination_response import GetLiveStreamDestinationResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
    update_live_stream_destination_request = UpdateLiveStreamDestinationRequest(
        destination_ids=[
            "destination_ids_example",
        ],
    ) # UpdateLiveStreamDestinationRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Choose where the show is re-broadcast: destinationIds replaces the set. On a live show a newly chosen destination starts at once and a dropped one stops; refused once the show has ended.
        api_response = api_instance.update_live_stream_destination(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->update_live_stream_destination: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Choose where the show is re-broadcast: destinationIds replaces the set. On a live show a newly chosen destination starts at once and a dropped one stops; refused once the show has ended.
        api_response = api_instance.update_live_stream_destination(id, update_live_stream_destination_request=update_live_stream_destination_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->update_live_stream_destination: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_live_stream_destination_request** | **UpdateLiveStreamDestinationRequest**|  | [optional]

### Return type

**GetLiveStreamDestinationResponse**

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

Set a live show’s lineup: your Crossly listings, in the order you will sell them. Buyers see it before they join; a sale of a lineup item while the show is live is recorded at its replay moment. `fromVault` names the items that ship from your Crossly vault (each listing’s inventory item needs a unit you sent in; omitted = every item keeps its source): when one sells the vault ships it, you never pack it.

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
        from_vault=[
            CreateLiveStreamRequestFromVault(
                platform_listing_id="platform_listing_id_example",
                vault_item_id="vault_item_id_example",
            ),
        ],
    ) # UpdateLiveStreamLineupRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Set a live show’s lineup: your Crossly listings, in the order you will sell them. Buyers see it before they join; a sale of a lineup item while the show is live is recorded at its replay moment. `fromVault` names the items that ship from your Crossly vault (each listing’s inventory item needs a unit you sent in; omitted = every item keeps its source): when one sells the vault ships it, you never pack it.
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

# **update_live_stream_promote**
> GetLiveStreamPromoteResponse update_live_stream_promote(id)

Set a show’s own promo toggles (story, push, email, shareCard); null for a key goes back to the store default. Refused once the show has ended.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.live.get_live_stream_promote_response import GetLiveStreamPromoteResponse
from crossly.model.common.error import Error
from crossly.model.live.update_live_stream_promote_request import UpdateLiveStreamPromoteRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
    update_live_stream_promote_request = UpdateLiveStreamPromoteRequest(
        story=True,
        push=True,
        email=True,
        share_card=True,
    ) # UpdateLiveStreamPromoteRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Set a show’s own promo toggles (story, push, email, shareCard); null for a key goes back to the store default. Refused once the show has ended.
        api_response = api_instance.update_live_stream_promote(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->update_live_stream_promote: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Set a show’s own promo toggles (story, push, email, shareCard); null for a key goes back to the store default. Refused once the show has ended.
        api_response = api_instance.update_live_stream_promote(id, update_live_stream_promote_request=update_live_stream_promote_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->update_live_stream_promote: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_live_stream_promote_request** | **UpdateLiveStreamPromoteRequest**|  | [optional]

### Return type

**GetLiveStreamPromoteResponse**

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

# **update_live_stream_promote_setting**
> GetLiveStreamPromoteSettingResponse update_live_stream_promote_setting()

Change your store’s live show promo defaults. Keys left out keep their value; email needs emailLookbookId (one of your lookbooks) and emailFooterAddress.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.live.update_live_stream_promote_setting_request import UpdateLiveStreamPromoteSettingRequest
from crossly.model.live.get_live_stream_promote_setting_response import GetLiveStreamPromoteSettingResponse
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
    update_live_stream_promote_setting_request = UpdateLiveStreamPromoteSettingRequest(
        story=True,
        push=True,
        email=True,
        share_card=True,
        email_lookbook_id="email_lookbook_id_example",
        email_footer_address="email_footer_address_example",
    ) # UpdateLiveStreamPromoteSettingRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Change your store’s live show promo defaults. Keys left out keep their value; email needs emailLookbookId (one of your lookbooks) and emailFooterAddress.
        api_response = api_instance.update_live_stream_promote_setting(update_live_stream_promote_setting_request=update_live_stream_promote_setting_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->update_live_stream_promote_setting: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_live_stream_promote_setting_request** | **UpdateLiveStreamPromoteSettingRequest**|  | [optional]

### Return type

**GetLiveStreamPromoteSettingResponse**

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

# **update_story_auto**
> UpdateStoryAutoResponse update_story_auto(kind, enabled_request)

Turn one auto-story kind on or off: { enabled }. The first switch-on creates its workflow from the template (active); later switches flip it, keeping your edits.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import listings_api
from crossly.model.common.error import Error
from crossly.model.common.enabled_request import EnabledRequest
from crossly.model.story.update_story_auto_response import UpdateStoryAutoResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
    kind = "kind_example" # str | 
    enabled_request = EnabledRequest(
        enabled=True,
    ) # EnabledRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Turn one auto-story kind on or off: { enabled }. The first switch-on creates its workflow from the template (active); later switches flip it, keeping your edits.
        api_response = api_instance.update_story_auto(kind, enabled_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling ListingsApi->update_story_auto: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **kind** | **str**|  |
 **enabled_request** | **EnabledRequest**|  |

### Return type

**UpdateStoryAutoResponse**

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

