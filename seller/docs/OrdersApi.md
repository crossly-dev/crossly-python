# crossly.OrdersApi

All URIs are relative to *https://crossly.net/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_appointment_booking**](OrdersApi.md#create_appointment_booking) | **POST** /v1/appointments/bookings | Book an open time for someone: typeId, startAt (one of the slots), timeZone, name, email, note. 409 when the time was taken.
[**create_appointment_booking_cancel**](OrdersApi.md#create_appointment_booking_cancel) | **POST** /v1/appointments/bookings/{id}/cancel | Cancel a booked appointment (&#x60;reason&#x60; is sent to the buyer).
[**create_appointment_booking_no_show**](OrdersApi.md#create_appointment_booking_no_show) | **POST** /v1/appointments/bookings/{id}/no-show | Mark that the buyer did not come to a booked appointment.
[**create_appointment_booking_reschedule**](OrdersApi.md#create_appointment_booking_reschedule) | **POST** /v1/appointments/bookings/{id}/reschedule | Move a booked appointment to another open time (&#x60;startAt&#x60;).
[**create_appointment_type**](OrdersApi.md#create_appointment_type) | **POST** /v1/appointments/types | Create an appointment type buyers can book on your store page: title, purpose, durationMinutes, location and limits.
[**create_live_shipment_label**](OrdersApi.md#create_live_shipment_label) | **POST** /v1/live-shipments/{id}/label | Buy ONE label for a show box, rated for all its orders packed together; every order takes its tracking and the buyer’s extra postage is refunded.
[**create_live_shipment_ship**](OrdersApi.md#create_live_shipment_ship) | **POST** /v1/live-shipments/{id}/ship | Ship a show box with your own label: every order is marked shipped with this tracking and the buyer’s extra postage is refunded.
[**create_order_bulk_cancel**](OrdersApi.md#create_order_bulk_cancel) | **POST** /v1/orders/bulk-cancel | Check (confirm false, the default) or cancel (confirm true) up to 100 orders. Answers eligible and ineligible orders with the reason; on confirm only the eligible ones are cancelled. Crossly-marketplace orders refund the buyer and also need orders:refund.
[**create_order_bulk_delete**](OrdersApi.md#create_order_bulk_delete) | **POST** /v1/orders/bulk-delete | Bulk soft- or hard-delete orders by id.
[**create_order_bulk_export**](OrdersApi.md#create_order_bulk_export) | **POST** /v1/orders/bulk-export | Bulk export selected orders as CSV.
[**create_order_bulk_mark_completed**](OrdersApi.md#create_order_bulk_mark_completed) | **POST** /v1/orders/bulk-mark-completed | Mark orders completed. Per-order results; closed or unshipped orders (other than local pickup) are skipped with the reason.
[**create_order_bulk_mark_delivered**](OrdersApi.md#create_order_bulk_mark_delivered) | **POST** /v1/orders/bulk-mark-delivered | Mark shipped orders delivered (fires order.delivered once each). Per-order results; closed or unshipped orders are skipped with the reason.
[**create_order_bulk_mark_disputed**](OrdersApi.md#create_order_bulk_mark_disputed) | **POST** /v1/orders/bulk-mark-disputed | Bulk mark orders as disputed with a shared reason.
[**create_order_bulk_mark_shipped**](OrdersApi.md#create_order_bulk_mark_shipped) | **POST** /v1/orders/bulk-mark-shipped | Bulk flip status&#x3D;shipped, clear the reserved-stock marker, and notify each platform.
[**create_order_bulk_message**](OrdersApi.md#create_order_bulk_message) | **POST** /v1/orders/bulk-message | Message the buyers of up to 100 orders: one body or saved reply (templateId), {buyer} {item} {price} {tracking} filled per order, sent on each order&#39;s channel or its existing conversation. Per-order results.
[**create_order_bulk_packing_slip**](OrdersApi.md#create_order_bulk_packing_slip) | **POST** /v1/orders/bulk-packing-slips | Bulk packing slips PDF.
[**create_order_bulk_reprint_label**](OrdersApi.md#create_order_bulk_reprint_label) | **POST** /v1/orders/bulk-reprint-labels | One PDF of the selected orders&#39; existing shipping labels in one paper size (4x6, letter, a4, native). Buys nothing.
[**create_order_cancel**](OrdersApi.md#create_order_cancel) | **POST** /v1/orders/{id}/cancel | Cancel an order before it ships. Crossly-marketplace orders refund the buyer (also needs orders:refund) and restock; crossposted orders go to the marketplace, or fail not_supported_on_platform (recordOnly: true records a cancel made on the marketplace). Fires order.cancelled.
[**create_order_cancel_request_respond**](OrdersApi.md#create_order_cancel_request_respond) | **POST** /v1/orders/{id}/cancel-request/respond | Approve or decline the buyer&#39;s cancel request. Approve cancels the order on the marketplace (Crossly-marketplace orders refund the buyer: also needs orders:refund) and restocks; decline is recorded and nextStep says to decline it on the marketplace, which Crossly cannot do there yet.
[**create_order_correct_tracking**](OrdersApi.md#create_order_correct_tracking) | **POST** /v1/orders/{id}/correct-tracking | Correct a wrong tracking number the marketplace already holds.
[**create_order_dispute**](OrdersApi.md#create_order_dispute) | **POST** /v1/orders/{id}/dispute | Flag an order as disputed.
[**create_order_import**](OrdersApi.md#create_order_import) | **POST** /v1/orders/import | Manually (re-)pull one or more connected platforms&#39; order history for a day-window.
[**create_order_label**](OrdersApi.md#create_order_label) | **POST** /v1/orders/{id}/label | Purchase a Crossly Shipping label. An order that already has a label answers 409 label_exists unless allowSecondLabel is true.
[**create_order_label_print**](OrdersApi.md#create_order_label_print) | **POST** /v1/orders/{id}/label/print | Send the label to your print agent: mode agent (jobId), pdf (url, reason no_agent | offline | not_capable) or skipped (already_printed; pass reprint true to print again).
[**create_order_label_void**](OrdersApi.md#create_order_label_void) | **POST** /v1/orders/{id}/label/void | Void a Crossly Shipping label and refund it to the shipping wallet.
[**create_order_link_listing**](OrdersApi.md#create_order_link_listing) | **POST** /v1/orders/{id}/link-listing | Link an unmatched sale to one of your listings (marks it sold, delists it elsewhere).
[**create_order_message**](OrdersApi.md#create_order_message) | **POST** /v1/orders/{id}/message | Message the order&#39;s buyer on the marketplace.
[**create_order_order_chat**](OrdersApi.md#create_order_order_chat) | **POST** /v1/orders/{id}/order-chat | Send a message to the order&#39;s buyer chat on the marketplace. Mirrored into the Crossly inbox.
[**create_order_pack_scan**](OrdersApi.md#create_order_pack_scan) | **POST** /v1/orders/{id}/pack-scan | Check a scanned item against the order being packed (a SKU, custom label, item id, unit serial or passport code; a matching unit is attached to the order): ok true with matchedBy (sku | custom_label | item_id | serial | passport), expectedQuantity and, for a unit, unit { unitId, serial, passportCode, unitsPacked }; or ok false, a blocking refusal, with reason (wrong_item | no_item | unit_unavailable | order_complete) and the expected item.
[**create_order_pickup**](OrdersApi.md#create_order_pickup) | **POST** /v1/orders/pickups | Book a carrier pickup for labelled orders (one carrier per pickup; window at least an hour, up to 14 days ahead).
[**create_order_pickup_label**](OrdersApi.md#create_order_pickup_label) | **POST** /v1/orders/{id}/pickup-label | Buy the carrier label for a Crossly order the buyer collects from a pickup point (debits your shipping wallet). 402 when the wallet is short. An order that already has a label answers 409 label_exists unless allowSecondLabel is true.
[**create_order_platform_label_package**](OrdersApi.md#create_order_platform_label_package) | **POST** /v1/orders/{id}/platform-label/package | Save the package (weight oz, box inches) the marketplace prices the label from.
[**create_order_platform_label_package_quote**](OrdersApi.md#create_order_platform_label_package_quote) | **POST** /v1/orders/{id}/platform-label/package/quote | Quote what a change to the marketplace shipment&#39;s package costs (cents).
[**create_order_platform_label_pull**](OrdersApi.md#create_order_platform_label_pull) | **POST** /v1/orders/{id}/platform-label/pull | Pull the marketplace&#39;s prepaid label into Crossly (every platform with a label descriptor).
[**create_order_platform_label_purchase**](OrdersApi.md#create_order_platform_label_purchase) | **POST** /v1/orders/{id}/platform-label/purchase | Buy a replacement / extra marketplace label, or have the marketplace generate it, and record it.
[**create_order_platform_label_quote**](OrdersApi.md#create_order_platform_label_quote) | **POST** /v1/orders/{id}/platform-label/quote | Quote what buying a marketplace label costs, before you are charged.
[**create_order_print_queue_print**](OrdersApi.md#create_order_print_queue_print) | **POST** /v1/orders/print-queue/print | Print the queue on your print agent: results per order (printed | already_printed | no_label | pull_failed | no_agent | failed, reason). Each parcel prints once; with no agent online it stops and queues nothing.
[**create_order_pull_platform_label**](OrdersApi.md#create_order_pull_platform_label) | **POST** /v1/orders/{id}/pull-platform-label | Pull a pre-paid label from cookie platforms (Poshmark/Mercari).
[**create_order_rate**](OrdersApi.md#create_order_rate) | **POST** /v1/orders/{id}/rates | Crossly Shipping rate quote for an order.
[**create_order_refund**](OrdersApi.md#create_order_refund) | **POST** /v1/orders/{id}/refund | DEPRECATED: use POST /v1/orders/{id}/refunds. Full or partial refund (amount in dollars). Same idempotency and cap as /refunds: the same request twice refunds once (Idempotency-Key, else the body), never past what the buyer paid.
[**create_order_refund_by_id**](OrdersApi.md#create_order_refund_by_id) | **POST** /v1/orders/{id}/refunds | Refund an order, in full or in part. &#x60;amount&#x60; is dollars; omit it for everything left (or the line items&#39; value). Crossly-marketplace orders refund the buyer&#39;s card; crossposted orders refund through the marketplace, or fail not_supported_on_platform. Never refunds past the order (refund_exceeds_remaining). The same request twice refunds once: send an Idempotency-Key (without one, the body is the key). A partial refund keeps the order&#39;s status. What the platform takes (full/partial, its own reason keys, a comment) is GET /v1/orders/{id}/refund-options; a request outside it fails partial_refund_unsupported, invalid_refund_reason or refund_exceeds_item_amount. Fires order.refunded.
[**create_order_refund_resolve**](OrdersApi.md#create_order_refund_resolve) | **POST** /v1/orders/{id}/refunds/{refundId}/resolve | Settle an &#x60;unverified&#x60; refund (one Crossly could not confirm with the marketplace after its request was interrupted) once you have checked the marketplace: succeeded (with the amount actually refunded, dollars) or failed (nothing moved; the same Idempotency-Key can then try again). Crossly-marketplace refunds are confirmed by support instead.
[**create_order_scan_form**](OrdersApi.md#create_order_scan_form) | **POST** /v1/orders/scan-forms | Create SCAN forms (one per carrier account and ship-from address) for labels the carrier has not scanned yet.
[**create_order_ship_group_label**](OrdersApi.md#create_order_ship_group_label) | **POST** /v1/orders/ship-groups/{key}/label | Buy ONE label for a ship-together group (rateId from POST /v1/orders/{leadOrderId}/rates) and put its tracking on every member, telling each member&#39;s marketplace. refundShipping refunds Crossly buyers the shipping the combined label did not use (needs orders:refund).
[**create_order_tracking**](OrdersApi.md#create_order_tracking) | **POST** /v1/orders/{id}/tracking | Submit tracking number + carrier and notify the platform.
[**create_order_whatnot_label**](OrdersApi.md#create_order_whatnot_label) | **POST** /v1/orders/{id}/whatnot/label | Generate the Whatnot shipping label and record it on the order.
[**create_order_whatnot_package**](OrdersApi.md#create_order_whatnot_package) | **POST** /v1/orders/{id}/whatnot/package | Save a Whatnot shipment package (weight oz, box inches).
[**create_order_whatnot_package_quote**](OrdersApi.md#create_order_whatnot_package_quote) | **POST** /v1/orders/{id}/whatnot/package/quote | Quote what a Whatnot package change costs (cents).
[**create_rental_approve**](OrdersApi.md#create_rental_approve) | **POST** /v1/rentals/{id}/approve | Approve a requested rental (offers with requireApproval): the renter’s held card is charged.
[**create_rental_cancel**](OrdersApi.md#create_rental_cancel) | **POST** /v1/rentals/{id}/cancel | Cancel a booked rental that has not shipped: the renter is refunded in full.
[**create_rental_claim**](OrdersApi.md#create_rental_claim) | **POST** /v1/rentals/{id}/claim | Claim part or all of the deposit (cents, a note, photo URLs): within 3 days of the return, or 14 days after the end if it never came back.
[**create_rental_decline**](OrdersApi.md#create_rental_decline) | **POST** /v1/rentals/{id}/decline | Decline a requested rental: the hold on the renter’s card is released.
[**create_rental_delivered**](OrdersApi.md#create_rental_delivered) | **POST** /v1/rentals/{id}/delivered | Mark a rental delivered to the renter.
[**create_rental_extension_decide**](OrdersApi.md#create_rental_extension_decide) | **POST** /v1/rentals/{id}/extensions/{extensionId}/decide | Approve or decline a renter’s request for more days.
[**create_rental_inspect**](OrdersApi.md#create_rental_inspect) | **POST** /v1/rentals/{id}/inspect | Record the return inspection: the checklist, photos, and optionally release the deposit.
[**create_rental_label**](OrdersApi.md#create_rental_label) | **POST** /v1/rentals/{id}/labels | Buy both labels for a booked rental: outbound to the renter, and the return label they use.
[**create_rental_not_returned**](OrdersApi.md#create_rental_not_returned) | **POST** /v1/rentals/{id}/not-returned | Report a rental not returned (14 days past due): the deposit goes to you.
[**create_rental_release_deposit**](OrdersApi.md#create_rental_release_deposit) | **POST** /v1/rentals/{id}/release-deposit | Release the deposit now, without a claim.
[**create_rental_returned**](OrdersApi.md#create_rental_returned) | **POST** /v1/rentals/{id}/returned | Mark a rental back with you. You then have 3 days to claim damage before the deposit goes back.
[**create_rental_shipped**](OrdersApi.md#create_rental_shipped) | **POST** /v1/rentals/{id}/shipped | Mark a booked rental shipped, with at least 2 photos of its condition as it leaves (URLs you uploaded) — the evidence any later claim is judged against.
[**get_appointment_availability**](OrdersApi.md#get_appointment_availability) | **GET** /v1/appointments/availability | Your weekly appointment hours: timeZone, weekly ranges per ISO weekday (1 &#x3D; Monday) and date overrides.
[**get_appointment_type_slot**](OrdersApi.md#get_appointment_type_slot) | **GET** /v1/appointments/types/{id}/slots | Open times of an appointment type between two dates (&#x60;start&#x60;, &#x60;end&#x60;: YYYY-MM-DD; &#x60;timeZone&#x60;: IANA).
[**get_device_scale**](OrdersApi.md#get_device_scale) | **GET** /v1/devices/scale | Read your USB postal scale: ok true with weightOz and stable, or ok false with reason (no_agent | not_capable | offline | failed | timeout).
[**get_order**](OrdersApi.md#get_order) | **GET** /v1/orders/{id} | Get one order, with its sale price, fees, SKU and line items.
[**get_order_cancel_eligibility**](OrdersApi.md#get_order_cancel_eligibility) | **GET** /v1/orders/{id}/cancel-eligibility | Whether this order can be cancelled, and which reason codes the marketplace accepts.
[**get_order_cancel_request**](OrdersApi.md#get_order_cancel_request) | **GET** /v1/orders/{id}/cancel-request | The buyer&#39;s cancel request on this order (state, deadline to answer, what the buyer gets back), or null.
[**get_order_count**](OrdersApi.md#get_order_count) | **GET** /v1/orders/counts | Tab badge counts by status.
[**get_order_delivery_photo**](OrdersApi.md#get_order_delivery_photo) | **GET** /v1/orders/{id}/delivery-photo | The courier&#39;s delivery photo for this order, pulled automatically, with where it came from.
[**get_order_evidence**](OrdersApi.md#get_order_evidence) | **GET** /v1/orders/{id}/evidence | Everything recorded about how this order was packed and how it arrived.
[**get_order_label_print**](OrdersApi.md#get_order_label_print) | **GET** /v1/orders/{id}/label/print | The order&#39;s shipping label as a PDF sized for printing (cropped, upright, fitted).
[**get_order_order_chat**](OrdersApi.md#get_order_order_chat) | **GET** /v1/orders/{id}/order-chat | The order&#39;s buyer chat thread on the marketplace (separate from listing comments): { orderId, platform, messages: [{ id, sender (buyer|seller|platform), body, sentAt, attachments? }], canSend }, oldest message first.
[**get_order_packing_slip**](OrdersApi.md#get_order_packing_slip) | **GET** /v1/orders/{id}/packing-slip | Single-order packing slip PDF.
[**get_order_pick_list**](OrdersApi.md#get_order_pick_list) | **GET** /v1/orders/pick-list | The items to pull for a batch of orders, grouped by storage bin: groups[{bin, lines[{orderId, orderNumber, platform, title, sku, quantity, buyer}]}], orderCount, itemCount. orderIds (comma list, at most 500) or every order still to ship; storefrontId for one store; format&#x3D;pdf for the printable list.
[**get_order_platform_label_option**](OrdersApi.md#get_order_platform_label_option) | **GET** /v1/orders/{id}/platform-label/options | What buying a marketplace label offers for this order (weight tiers, mailbox state).
[**get_order_platform_label_packing_slip**](OrdersApi.md#get_order_platform_label_packing_slip) | **GET** /v1/orders/{id}/platform-label/packing-slip | A fresh link to the marketplace&#39;s own packing slip PDF.
[**get_order_platform_label_state**](OrdersApi.md#get_order_platform_label_state) | **GET** /v1/orders/{id}/platform-label/state | The marketplace&#39;s shipment for an order (package, label, tracking). Records a label found on it.
[**get_order_platform_label_url**](OrdersApi.md#get_order_platform_label_url) | **GET** /v1/orders/{id}/platform-label/url | A fresh, short-lived link to the marketplace&#39;s label sheet. Never stored.
[**get_order_print_queue**](OrdersApi.md#get_order_print_queue) | **GET** /v1/orders/print-queue | The labels waiting to print: items (orderId, parcelId, platform, buyerName, itemTitle, labelReady, canPull, weightOz, ageMinutes) and agent (online, agentId, printerName, media; null when none is paired).
[**get_order_proof_of_delivery**](OrdersApi.md#get_order_proof_of_delivery) | **GET** /v1/orders/{id}/proof-of-delivery | Proof-of-delivery evidence from the carrier&#39;s scan record (PDF, or JSON).
[**get_order_refund_option**](OrdersApi.md#get_order_refund_option) | **GET** /v1/orders/{id}/refund-options | What a refund on this order may be, from the platform&#39;s declared capability: whether Crossly can refund it at all, full and/or partial, what a partial is measured against (total &#x3D; what the buyer paid, item &#x3D; the item price only), whether it may precede shipment, the platform&#39;s own reason keys (when listed, a refund&#39;s reason must be one of them), whether a comment is sent, whether the refund IS cancelling the sale (cancelsSale: Mercari, full only), whether the window closes when the order completes (untilCompleted; windowClosed &#x3D; it has) and a one-line note on what the platform does not allow.
[**get_order_sales_tax**](OrdersApi.md#get_order_sales_tax) | **GET** /v1/orders/{id}/sales-tax | Who collected sales tax on one Crossly marketplace order, where, and the seller notice.
[**get_order_scan_form**](OrdersApi.md#get_order_scan_form) | **GET** /v1/orders/scan-forms/{id} | One SCAN form; a queued form is re-read from the carrier and its PDF appears once built.
[**get_order_ship_group**](OrdersApi.md#get_order_ship_group) | **GET** /v1/orders/ship-groups/{key} | One ship-together group. 404 once a member shipped or was cancelled.
[**get_order_shipment**](OrdersApi.md#get_order_shipment) | **GET** /v1/orders/{id}/shipments | List the parcels an order shipped in.
[**get_order_shipping_protection**](OrdersApi.md#get_order_shipping_protection) | **GET** /v1/orders/{id}/shipping-protection | Insurance, signature and customs starting values for a Crossly Shipping label.
[**get_order_suggested_parcel**](OrdersApi.md#get_order_suggested_parcel) | **GET** /v1/orders/{id}/suggested-parcel | The suggested parcel for this order: source (learned | box | item | none), presetId, presetName, lengthIn, widthIn, heightIn, weightOz, sampleSize.
[**get_order_whatnot_packing_slip**](OrdersApi.md#get_order_whatnot_packing_slip) | **GET** /v1/orders/{id}/whatnot/packing-slip | A fresh link to Whatnot&#39;s packing slip PDF.
[**get_order_whatnot_shipment**](OrdersApi.md#get_order_whatnot_shipment) | **GET** /v1/orders/{id}/whatnot/shipment | Whatnot shipment for an order (package, label, tracking). Records a label found on it.
[**get_rental**](OrdersApi.md#get_rental) | **GET** /v1/rentals/{id} | One rental: its timeline, both sides’ condition photos, payments, extensions and what can be done next.
[**get_rental_calendar**](OrdersApi.md#get_rental_calendar) | **GET** /v1/rentals/calendar | Every rentable item’s bookings (per unit), turnaround buffers and blackouts between two dates (≤ 93 days).
[**get_rental_inventory**](OrdersApi.md#get_rental_inventory) | **GET** /v1/rentals/inventory/{inventoryItemId} | An inventory item’s rentals: units out with a renter now (reserved on the item), upcoming bookings and returns waiting for inspection.
[**list_appointment_bookings**](OrdersApi.md#list_appointment_bookings) | **GET** /v1/appointments/bookings | Booked appointments: &#x60;when&#x3D;upcoming&#x60; (default, soonest first) or &#x60;past&#x60; (latest first); page with &#x60;cursor&#x60;.
[**list_appointment_types**](OrdersApi.md#list_appointment_types) | **GET** /v1/appointments/types | Your appointment types (viewings, consignment intake, authentication checks, calls), disabled ones too.
[**list_layaways**](OrdersApi.md#list_layaways) | **GET** /v1/layaways | Your items on layaway (active and paid off). Do not ship an active one: its order moves to needs_fulfillment when paid in full.
[**list_live_shipments**](OrdersApi.md#list_live_shipments) | **GET** /v1/live-shipments | Your show boxes: every buyer’s orders from one live show, to ship together.
[**list_live_stream_vault_fulfilment**](OrdersApi.md#list_live_stream_vault_fulfilment) | **GET** /v1/live-streams/{id}/vault-fulfilment | A show’s sales the Crossly vault ships, oldest first: each order, whether the vault is shipping it, waits for its ship fee or shipped it, and the tracking.
[**list_order_cancel_requests**](OrdersApi.md#list_order_cancel_requests) | **GET** /v1/orders/cancel-requests | Buyer cancel requests still waiting on you, newest first.
[**list_order_pickup_ready**](OrdersApi.md#list_order_pickup_ready) | **GET** /v1/orders/pickup-ready | Orders with a purchased Crossly Shipping label a courier can collect or a SCAN form can cover, grouped by carrier.
[**list_order_pickups**](OrdersApi.md#list_order_pickups) | **GET** /v1/orders/pickups | Booked carrier pickups, newest first.
[**list_order_refunds**](OrdersApi.md#list_order_refunds) | **GET** /v1/orders/{id}/refunds | Every refund requested on this order through the API or a cancel, newest first (amounts in dollars).
[**list_order_scan_forms**](OrdersApi.md#list_order_scan_forms) | **GET** /v1/orders/scan-forms | SCAN forms, newest first.
[**list_order_ship_groups**](OrdersApi.md#list_order_ship_groups) | **GET** /v1/orders/ship-groups | Unshipped orders that go to the same buyer at the same address (any marketplace), grouped so they can ship as one parcel with one label. Biggest group first.
[**list_order_units**](OrdersApi.md#list_order_units) | **GET** /v1/orders/{id}/units | List the identified units that shipped on an order.
[**list_orders**](OrdersApi.md#list_orders) | **GET** /v1/orders | List orders, each with its sale price, fees, SKU and line items.
[**list_rental_history**](OrdersApi.md#list_rental_history) | **GET** /v1/rentals/history | Active rentals and history, filtered by view, status, dates, item or a search.
[**list_rentals**](OrdersApi.md#list_rentals) | **GET** /v1/rentals | Rentals of your items, with the ship-to and the outbound label.
[**update_appointment_availability**](OrdersApi.md#update_appointment_availability) | **PUT** /v1/appointments/availability | Replace your weekly appointment hours (a missing or empty day is closed).
[**update_appointment_type**](OrdersApi.md#update_appointment_type) | **PATCH** /v1/appointments/types/{id} | Change an appointment type; &#x60;active: false&#x60; disables it (booked appointments stand).
[**update_order**](OrdersApi.md#update_order) | **PATCH** /v1/orders/{id} | Update order (status, notes, tracking).
[**update_order_assignee**](OrdersApi.md#update_order_assignee) | **PATCH** /v1/orders/assignee | Assign many orders to a teammate, round robin across several, or unassign them (null).
[**update_order_assignee_by_id**](OrdersApi.md#update_order_assignee_by_id) | **PATCH** /v1/orders/{id}/assignee | Assign one order to a teammate, or unassign it (null).


# **create_appointment_booking**
> AppointmentBookingResponse create_appointment_booking()

Book an open time for someone: typeId, startAt (one of the slots), timeZone, name, email, note. 409 when the time was taken.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.appointment.create_appointment_booking_request import CreateAppointmentBookingRequest
from crossly.model.common.appointment_booking_response import AppointmentBookingResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    create_appointment_booking_request = CreateAppointmentBookingRequest(
        start_at="start_at_example",
        time_zone="time_zone_example",
        type_id="type_id_example",
        name="name_example",
        email="email_example",
        note="note_example",
    ) # CreateAppointmentBookingRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Book an open time for someone: typeId, startAt (one of the slots), timeZone, name, email, note. 409 when the time was taken.
        api_response = api_instance.create_appointment_booking(create_appointment_booking_request=create_appointment_booking_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_appointment_booking: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_appointment_booking_request** | **CreateAppointmentBookingRequest**|  | [optional]

### Return type

**AppointmentBookingResponse**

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

# **create_appointment_booking_cancel**
> AppointmentBookingResponse create_appointment_booking_cancel(id)

Cancel a booked appointment (`reason` is sent to the buyer).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.reason_request import ReasonRequest
from crossly.model.common.error import Error
from crossly.model.common.appointment_booking_response import AppointmentBookingResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 
    reason_request = ReasonRequest(
        reason="reason_example",
    ) # ReasonRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Cancel a booked appointment (`reason` is sent to the buyer).
        api_response = api_instance.create_appointment_booking_cancel(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_appointment_booking_cancel: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Cancel a booked appointment (`reason` is sent to the buyer).
        api_response = api_instance.create_appointment_booking_cancel(id, reason_request=reason_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_appointment_booking_cancel: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **reason_request** | **ReasonRequest**|  | [optional]

### Return type

**AppointmentBookingResponse**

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

# **create_appointment_booking_no_show**
> AppointmentBookingResponse create_appointment_booking_no_show(id)

Mark that the buyer did not come to a booked appointment.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.common.appointment_booking_response import AppointmentBookingResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Mark that the buyer did not come to a booked appointment.
        api_response = api_instance.create_appointment_booking_no_show(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_appointment_booking_no_show: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**AppointmentBookingResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_appointment_booking_reschedule**
> AppointmentBookingResponse create_appointment_booking_reschedule(id)

Move a booked appointment to another open time (`startAt`).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.appointment.create_appointment_booking_reschedule_request import CreateAppointmentBookingRescheduleRequest
from crossly.model.common.appointment_booking_response import AppointmentBookingResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 
    create_appointment_booking_reschedule_request = CreateAppointmentBookingRescheduleRequest(
        start_at="start_at_example",
        reason="reason_example",
    ) # CreateAppointmentBookingRescheduleRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Move a booked appointment to another open time (`startAt`).
        api_response = api_instance.create_appointment_booking_reschedule(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_appointment_booking_reschedule: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Move a booked appointment to another open time (`startAt`).
        api_response = api_instance.create_appointment_booking_reschedule(id, create_appointment_booking_reschedule_request=create_appointment_booking_reschedule_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_appointment_booking_reschedule: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_appointment_booking_reschedule_request** | **CreateAppointmentBookingRescheduleRequest**|  | [optional]

### Return type

**AppointmentBookingResponse**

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

# **create_appointment_type**
> CreateAppointmentTypeResponse create_appointment_type()

Create an appointment type buyers can book on your store page: title, purpose, durationMinutes, location and limits.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.appointment.create_appointment_type_request import CreateAppointmentTypeRequest
from crossly.model.appointment.create_appointment_type_response import CreateAppointmentTypeResponse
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
    api_instance = orders_api.OrdersApi(api_client)
    create_appointment_type_request = CreateAppointmentTypeRequest(
        title="title_example",
        duration_minutes=3.14,
        location=CreateAppointmentTypeRequestLocation(
            kind="phone",
            value="value_example",
        ),
        description="description_example",
        purpose="other",
        buffer_before_minutes=3.14,
        buffer_after_minutes=3.14,
        minimum_notice_minutes=3.14,
        max_horizon_days=3.14,
        active=True,
    ) # CreateAppointmentTypeRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Create an appointment type buyers can book on your store page: title, purpose, durationMinutes, location and limits.
        api_response = api_instance.create_appointment_type(create_appointment_type_request=create_appointment_type_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_appointment_type: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_appointment_type_request** | **CreateAppointmentTypeRequest**|  | [optional]

### Return type

**CreateAppointmentTypeResponse**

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

# **create_live_shipment_label**
> CreateLiveShipmentShipResponse create_live_shipment_label(id)

Buy ONE label for a show box, rated for all its orders packed together; every order takes its tracking and the buyer’s extra postage is refunded.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.live.create_live_shipment_ship_response import CreateLiveShipmentShipResponse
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
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Buy ONE label for a show box, rated for all its orders packed together; every order takes its tracking and the buyer’s extra postage is refunded.
        api_response = api_instance.create_live_shipment_label(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_live_shipment_label: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**CreateLiveShipmentShipResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_live_shipment_ship**
> CreateLiveShipmentShipResponse create_live_shipment_ship(id, create_live_shipment_ship_request)

Ship a show box with your own label: every order is marked shipped with this tracking and the buyer’s extra postage is refunded.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.live.create_live_shipment_ship_response import CreateLiveShipmentShipResponse
from crossly.model.common.error import Error
from crossly.model.live.create_live_shipment_ship_request import CreateLiveShipmentShipRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 
    create_live_shipment_ship_request = CreateLiveShipmentShipRequest(
        tracking_number="tracking_number_example",
        carrier="carrier_example",
    ) # CreateLiveShipmentShipRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Ship a show box with your own label: every order is marked shipped with this tracking and the buyer’s extra postage is refunded.
        api_response = api_instance.create_live_shipment_ship(id, create_live_shipment_ship_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_live_shipment_ship: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_live_shipment_ship_request** | **CreateLiveShipmentShipRequest**|  |

### Return type

**CreateLiveShipmentShipResponse**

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

# **create_order_bulk_cancel**
> CreateOrderBulkCancelResponse create_order_bulk_cancel(create_order_bulk_cancel_request)

Check (confirm false, the default) or cancel (confirm true) up to 100 orders. Answers eligible and ineligible orders with the reason; on confirm only the eligible ones are cancelled. Crossly-marketplace orders refund the buyer and also need orders:refund.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.create_order_bulk_cancel_response import CreateOrderBulkCancelResponse
from crossly.model.order.create_order_bulk_cancel_request import CreateOrderBulkCancelRequest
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
    api_instance = orders_api.OrdersApi(api_client)
    create_order_bulk_cancel_request = CreateOrderBulkCancelRequest(
        order_ids=[
            "order_ids_example",
        ],
        reason="reason_example",
        refund=True,
        confirm=True,
    ) # CreateOrderBulkCancelRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Check (confirm false, the default) or cancel (confirm true) up to 100 orders. Answers eligible and ineligible orders with the reason; on confirm only the eligible ones are cancelled. Crossly-marketplace orders refund the buyer and also need orders:refund.
        api_response = api_instance.create_order_bulk_cancel(create_order_bulk_cancel_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_bulk_cancel: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_order_bulk_cancel_request** | **CreateOrderBulkCancelRequest**|  |

### Return type

**CreateOrderBulkCancelResponse**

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

# **create_order_bulk_delete**
> CreateOrderBulkDeleteResponse create_order_bulk_delete(create_order_bulk_delete_request)

Bulk soft- or hard-delete orders by id.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.order.create_order_bulk_delete_request import CreateOrderBulkDeleteRequest
from crossly.model.order.create_order_bulk_delete_response import CreateOrderBulkDeleteResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    create_order_bulk_delete_request = CreateOrderBulkDeleteRequest(
        order_ids=[
            "order_ids_example",
        ],
        hard_delete=True,
    ) # CreateOrderBulkDeleteRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Bulk soft- or hard-delete orders by id.
        api_response = api_instance.create_order_bulk_delete(create_order_bulk_delete_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_bulk_delete: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_order_bulk_delete_request** | **CreateOrderBulkDeleteRequest**|  |

### Return type

**CreateOrderBulkDeleteResponse**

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

# **create_order_bulk_export**
> str create_order_bulk_export(create_order_bulk_export_request)

Bulk export selected orders as CSV.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.create_order_bulk_export_request import CreateOrderBulkExportRequest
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
    api_instance = orders_api.OrdersApi(api_client)
    create_order_bulk_export_request = CreateOrderBulkExportRequest(
        order_ids=[
            "order_ids_example",
        ],
    ) # CreateOrderBulkExportRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Bulk export selected orders as CSV.
        api_response = api_instance.create_order_bulk_export(create_order_bulk_export_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_bulk_export: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_order_bulk_export_request** | **CreateOrderBulkExportRequest**|  |

### Return type

**str**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: application/json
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

# **create_order_bulk_mark_completed**
> CreateOrderBulkMarkCompletedResponse create_order_bulk_mark_completed(create_order_bulk_export_request)

Mark orders completed. Per-order results; closed or unshipped orders (other than local pickup) are skipped with the reason.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.create_order_bulk_mark_completed_response import CreateOrderBulkMarkCompletedResponse
from crossly.model.order.create_order_bulk_export_request import CreateOrderBulkExportRequest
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
    api_instance = orders_api.OrdersApi(api_client)
    create_order_bulk_export_request = CreateOrderBulkExportRequest(
        order_ids=[
            "order_ids_example",
        ],
    ) # CreateOrderBulkExportRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Mark orders completed. Per-order results; closed or unshipped orders (other than local pickup) are skipped with the reason.
        api_response = api_instance.create_order_bulk_mark_completed(create_order_bulk_export_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_bulk_mark_completed: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_order_bulk_export_request** | **CreateOrderBulkExportRequest**|  |

### Return type

**CreateOrderBulkMarkCompletedResponse**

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

# **create_order_bulk_mark_delivered**
> CreateOrderBulkMarkCompletedResponse create_order_bulk_mark_delivered(create_order_bulk_export_request)

Mark shipped orders delivered (fires order.delivered once each). Per-order results; closed or unshipped orders are skipped with the reason.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.create_order_bulk_mark_completed_response import CreateOrderBulkMarkCompletedResponse
from crossly.model.order.create_order_bulk_export_request import CreateOrderBulkExportRequest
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
    api_instance = orders_api.OrdersApi(api_client)
    create_order_bulk_export_request = CreateOrderBulkExportRequest(
        order_ids=[
            "order_ids_example",
        ],
    ) # CreateOrderBulkExportRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Mark shipped orders delivered (fires order.delivered once each). Per-order results; closed or unshipped orders are skipped with the reason.
        api_response = api_instance.create_order_bulk_mark_delivered(create_order_bulk_export_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_bulk_mark_delivered: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_order_bulk_export_request** | **CreateOrderBulkExportRequest**|  |

### Return type

**CreateOrderBulkMarkCompletedResponse**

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

# **create_order_bulk_mark_disputed**
> UpdatedResponse create_order_bulk_mark_disputed(create_order_bulk_mark_disputed_request)

Bulk mark orders as disputed with a shared reason.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.create_order_bulk_mark_disputed_request import CreateOrderBulkMarkDisputedRequest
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
    api_instance = orders_api.OrdersApi(api_client)
    create_order_bulk_mark_disputed_request = CreateOrderBulkMarkDisputedRequest(
        order_ids=[
            "order_ids_example",
        ],
        reason="reason_example",
    ) # CreateOrderBulkMarkDisputedRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Bulk mark orders as disputed with a shared reason.
        api_response = api_instance.create_order_bulk_mark_disputed(create_order_bulk_mark_disputed_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_bulk_mark_disputed: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_order_bulk_mark_disputed_request** | **CreateOrderBulkMarkDisputedRequest**|  |

### Return type

**UpdatedResponse**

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

# **create_order_bulk_mark_shipped**
> CreateOrderBulkMarkShippedResponse create_order_bulk_mark_shipped(create_order_bulk_mark_shipped_request)

Bulk flip status=shipped, clear the reserved-stock marker, and notify each platform.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.create_order_bulk_mark_shipped_request import CreateOrderBulkMarkShippedRequest
from crossly.model.common.error import Error
from crossly.model.order.create_order_bulk_mark_shipped_response import CreateOrderBulkMarkShippedResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    create_order_bulk_mark_shipped_request = CreateOrderBulkMarkShippedRequest(
        order_ids=[
            "order_ids_example",
        ],
        tracking_number="tracking_number_example",
        carrier="carrier_example",
    ) # CreateOrderBulkMarkShippedRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Bulk flip status=shipped, clear the reserved-stock marker, and notify each platform.
        api_response = api_instance.create_order_bulk_mark_shipped(create_order_bulk_mark_shipped_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_bulk_mark_shipped: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_order_bulk_mark_shipped_request** | **CreateOrderBulkMarkShippedRequest**|  |

### Return type

**CreateOrderBulkMarkShippedResponse**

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

# **create_order_bulk_message**
> CreateOrderBulkMessageResponse create_order_bulk_message(create_order_bulk_message_request)

Message the buyers of up to 100 orders: one body or saved reply (templateId), {buyer} {item} {price} {tracking} filled per order, sent on each order's channel or its existing conversation. Per-order results.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.order.create_order_bulk_message_request import CreateOrderBulkMessageRequest
from crossly.model.order.create_order_bulk_message_response import CreateOrderBulkMessageResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    create_order_bulk_message_request = CreateOrderBulkMessageRequest(
        order_ids=[
            "order_ids_example",
        ],
        body="body_example",
        template_id="template_id_example",
        subject="subject_example",
    ) # CreateOrderBulkMessageRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Message the buyers of up to 100 orders: one body or saved reply (templateId), {buyer} {item} {price} {tracking} filled per order, sent on each order's channel or its existing conversation. Per-order results.
        api_response = api_instance.create_order_bulk_message(create_order_bulk_message_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_bulk_message: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_order_bulk_message_request** | **CreateOrderBulkMessageRequest**|  |

### Return type

**CreateOrderBulkMessageResponse**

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

# **create_order_bulk_packing_slip**
> file_type create_order_bulk_packing_slip(create_order_bulk_export_request)

Bulk packing slips PDF.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.create_order_bulk_export_request import CreateOrderBulkExportRequest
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
    api_instance = orders_api.OrdersApi(api_client)
    create_order_bulk_export_request = CreateOrderBulkExportRequest(
        order_ids=[
            "order_ids_example",
        ],
    ) # CreateOrderBulkExportRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Bulk packing slips PDF.
        api_response = api_instance.create_order_bulk_packing_slip(create_order_bulk_export_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_bulk_packing_slip: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_order_bulk_export_request** | **CreateOrderBulkExportRequest**|  |

### Return type

**file_type**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: application/json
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

# **create_order_bulk_reprint_label**
> file_type create_order_bulk_reprint_label(create_order_bulk_reprint_label_request)

One PDF of the selected orders' existing shipping labels in one paper size (4x6, letter, a4, native). Buys nothing.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.create_order_bulk_reprint_label_request import CreateOrderBulkReprintLabelRequest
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
    api_instance = orders_api.OrdersApi(api_client)
    create_order_bulk_reprint_label_request = CreateOrderBulkReprintLabelRequest(
        order_ids=[
            "order_ids_example",
        ],
        size="4x6",
        flip=True,
    ) # CreateOrderBulkReprintLabelRequest | 

    # example passing only required values which don't have defaults set
    try:
        # One PDF of the selected orders' existing shipping labels in one paper size (4x6, letter, a4, native). Buys nothing.
        api_response = api_instance.create_order_bulk_reprint_label(create_order_bulk_reprint_label_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_bulk_reprint_label: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_order_bulk_reprint_label_request** | **CreateOrderBulkReprintLabelRequest**|  |

### Return type

**file_type**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: application/json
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

# **create_order_cancel**
> CreateOrderCancelResponse create_order_cancel(id)

Cancel an order before it ships. Crossly-marketplace orders refund the buyer (also needs orders:refund) and restock; crossposted orders go to the marketplace, or fail not_supported_on_platform (recordOnly: true records a cancel made on the marketplace). Fires order.cancelled.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.create_order_cancel_response import CreateOrderCancelResponse
from crossly.model.common.error import Error
from crossly.model.order.create_order_cancel_request import CreateOrderCancelRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 
    create_order_cancel_request = CreateOrderCancelRequest(
        reason="reason_example",
        record_only=True,
    ) # CreateOrderCancelRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Cancel an order before it ships. Crossly-marketplace orders refund the buyer (also needs orders:refund) and restock; crossposted orders go to the marketplace, or fail not_supported_on_platform (recordOnly: true records a cancel made on the marketplace). Fires order.cancelled.
        api_response = api_instance.create_order_cancel(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_cancel: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Cancel an order before it ships. Crossly-marketplace orders refund the buyer (also needs orders:refund) and restock; crossposted orders go to the marketplace, or fail not_supported_on_platform (recordOnly: true records a cancel made on the marketplace). Fires order.cancelled.
        api_response = api_instance.create_order_cancel(id, create_order_cancel_request=create_order_cancel_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_cancel: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_order_cancel_request** | **CreateOrderCancelRequest**|  | [optional]

### Return type

**CreateOrderCancelResponse**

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

# **create_order_cancel_request_respond**
> CreateOrderCancelRequestRespondResponse create_order_cancel_request_respond(id)

Approve or decline the buyer's cancel request. Approve cancels the order on the marketplace (Crossly-marketplace orders refund the buyer: also needs orders:refund) and restocks; decline is recorded and nextStep says to decline it on the marketplace, which Crossly cannot do there yet.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.create_order_cancel_request_respond_response import CreateOrderCancelRequestRespondResponse
from crossly.model.common.error import Error
from crossly.model.order.create_order_cancel_request_respond_request import CreateOrderCancelRequestRespondRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 
    create_order_cancel_request_respond_request = CreateOrderCancelRequestRespondRequest(
        decision="decline",
        reason="reason_example",
        record_only=True,
    ) # CreateOrderCancelRequestRespondRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Approve or decline the buyer's cancel request. Approve cancels the order on the marketplace (Crossly-marketplace orders refund the buyer: also needs orders:refund) and restocks; decline is recorded and nextStep says to decline it on the marketplace, which Crossly cannot do there yet.
        api_response = api_instance.create_order_cancel_request_respond(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_cancel_request_respond: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Approve or decline the buyer's cancel request. Approve cancels the order on the marketplace (Crossly-marketplace orders refund the buyer: also needs orders:refund) and restocks; decline is recorded and nextStep says to decline it on the marketplace, which Crossly cannot do there yet.
        api_response = api_instance.create_order_cancel_request_respond(id, create_order_cancel_request_respond_request=create_order_cancel_request_respond_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_cancel_request_respond: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_order_cancel_request_respond_request** | **CreateOrderCancelRequestRespondRequest**|  | [optional]

### Return type

**CreateOrderCancelRequestRespondResponse**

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

# **create_order_correct_tracking**
> CreateOrderCorrectTrackingResponse create_order_correct_tracking(id)

Correct a wrong tracking number the marketplace already holds.

Replaces the order's tracking number with `trackingNumber`, on Crossly and on the marketplace, where the platform can change tracking it already has (its trackingCorrection capability): `correction` is replace (overwritten), remove_then_submit (the old number removed, then the new one sent) or submit (the platform held none). Refused with validation_error where the platform cannot change it (update it there), when the order has no tracking, its tracking came with a label (void the label instead), or it is closed or delivered; conflict while the previous tracking update is still in flight.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.create_order_correct_tracking_request import CreateOrderCorrectTrackingRequest
from crossly.model.order.create_order_correct_tracking_response import CreateOrderCorrectTrackingResponse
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
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 
    create_order_correct_tracking_request = CreateOrderCorrectTrackingRequest(
        tracking_number="tracking_number_example",
        carrier="carrier_example",
        confirm=True,
    ) # CreateOrderCorrectTrackingRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Correct a wrong tracking number the marketplace already holds.
        api_response = api_instance.create_order_correct_tracking(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_correct_tracking: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Correct a wrong tracking number the marketplace already holds.
        api_response = api_instance.create_order_correct_tracking(id, create_order_correct_tracking_request=create_order_correct_tracking_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_correct_tracking: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_order_correct_tracking_request** | **CreateOrderCorrectTrackingRequest**|  | [optional]

### Return type

**CreateOrderCorrectTrackingResponse**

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

# **create_order_dispute**
> CreateOrderDisputeResponse create_order_dispute(id, create_order_dispute_request)

Flag an order as disputed.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.create_order_dispute_response import CreateOrderDisputeResponse
from crossly.model.common.error import Error
from crossly.model.order.create_order_dispute_request import CreateOrderDisputeRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 
    create_order_dispute_request = CreateOrderDisputeRequest(
        reason="reason_example",
        platform_case_id="platform_case_id_example",
    ) # CreateOrderDisputeRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Flag an order as disputed.
        api_response = api_instance.create_order_dispute(id, create_order_dispute_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_dispute: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_order_dispute_request** | **CreateOrderDisputeRequest**|  |

### Return type

**CreateOrderDisputeResponse**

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

# **create_order_import**
> CreateOrderImportResponse create_order_import(create_order_import_request)

Manually (re-)pull one or more connected platforms' order history for a day-window.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.order.create_order_import_request import CreateOrderImportRequest
from crossly.model.order.create_order_import_response import CreateOrderImportResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    create_order_import_request = CreateOrderImportRequest(
        days=3.14,
        platform="platform_example",
        platforms=[
            "platforms_example",
        ],
    ) # CreateOrderImportRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Manually (re-)pull one or more connected platforms' order history for a day-window.
        api_response = api_instance.create_order_import(create_order_import_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_import: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_order_import_request** | **CreateOrderImportRequest**|  |

### Return type

**CreateOrderImportResponse**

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

# **create_order_label**
> CreateOrderLabelResponse create_order_label(id, create_order_label_request)

Purchase a Crossly Shipping label. An order that already has a label answers 409 label_exists unless allowSecondLabel is true.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.create_order_label_request import CreateOrderLabelRequest
from crossly.model.common.error import Error
from crossly.model.order.create_order_label_response import CreateOrderLabelResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 
    create_order_label_request = CreateOrderLabelRequest(
        rate_id="rate_id_example",
        weight_oz=3.14,
        label_size="4x6",
        accept_drift=True,
        allow_second_label=True,
    ) # CreateOrderLabelRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Purchase a Crossly Shipping label. An order that already has a label answers 409 label_exists unless allowSecondLabel is true.
        api_response = api_instance.create_order_label(id, create_order_label_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_label: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_order_label_request** | **CreateOrderLabelRequest**|  |

### Return type

**CreateOrderLabelResponse**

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

# **create_order_label_print**
> CreateOrderLabelPrintResponse create_order_label_print(id)

Send the label to your print agent: mode agent (jobId), pdf (url, reason no_agent | offline | not_capable) or skipped (already_printed; pass reprint true to print again).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.create_order_label_print_response import CreateOrderLabelPrintResponse
from crossly.model.common.error import Error
from crossly.model.order.create_order_label_print_request import CreateOrderLabelPrintRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 
    create_order_label_print_request = CreateOrderLabelPrintRequest(
        parcel_id="parcel_id_example",
        size="4x6",
        agent_id="agent_id_example",
        printer_name="printer_name_example",
        copies=3.14,
        reprint=True,
    ) # CreateOrderLabelPrintRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Send the label to your print agent: mode agent (jobId), pdf (url, reason no_agent | offline | not_capable) or skipped (already_printed; pass reprint true to print again).
        api_response = api_instance.create_order_label_print(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_label_print: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Send the label to your print agent: mode agent (jobId), pdf (url, reason no_agent | offline | not_capable) or skipped (already_printed; pass reprint true to print again).
        api_response = api_instance.create_order_label_print(id, create_order_label_print_request=create_order_label_print_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_label_print: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_order_label_print_request** | **CreateOrderLabelPrintRequest**|  | [optional]

### Return type

**CreateOrderLabelPrintResponse**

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

# **create_order_label_void**
> CreateOrderLabelVoidResponse create_order_label_void(id)

Void a Crossly Shipping label and refund it to the shipping wallet.

Voids the order's unused label, owes the wallet charge back in full (markup included) and sets the order back to needs_fulfillment. The refund is held as pending (`refundPendingCents`; `refundedCents` stays 0) and is credited to the shipping wallet when Crossly releases held credits. Only while the carrier has not scanned the parcel and within 30 days of purchase. `tracking.outcome` says what happens to tracking already sent to the marketplace: not_submitted, removal_queued, replace_on_next_label, or update_manually (with `platformOrderUrl`). Repeating the call returns the same result with `alreadyVoided: true` and refunds nothing again.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.order.create_order_label_void_response import CreateOrderLabelVoidResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Void a Crossly Shipping label and refund it to the shipping wallet.
        api_response = api_instance.create_order_label_void(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_label_void: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**CreateOrderLabelVoidResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_order_link_listing**
> CreateOrderLinkListingResponse create_order_link_listing(id, create_order_link_listing_request)

Link an unmatched sale to one of your listings (marks it sold, delists it elsewhere).

For an order whose listing is an auto-created external-sale stub. Body: { listingId, platformListingId? }. Moves the sale onto the listing's row on the order's platform (or moves the stub's row under the listing when it has none), decrements its stock like a detected sale, archives the stub, and delists the item from every other marketplace once no unit is left. 409 when the order is already linked.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.create_order_link_listing_request import CreateOrderLinkListingRequest
from crossly.model.order.create_order_link_listing_response import CreateOrderLinkListingResponse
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
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 
    create_order_link_listing_request = CreateOrderLinkListingRequest(
        listing_id="listing_id_example",
        platform_listing_id="platform_listing_id_example",
    ) # CreateOrderLinkListingRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Link an unmatched sale to one of your listings (marks it sold, delists it elsewhere).
        api_response = api_instance.create_order_link_listing(id, create_order_link_listing_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_link_listing: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_order_link_listing_request** | **CreateOrderLinkListingRequest**|  |

### Return type

**CreateOrderLinkListingResponse**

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

# **create_order_message**
> CreateOrderMessageResponse create_order_message(id, create_order_message_request)

Message the order's buyer on the marketplace.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.order.create_order_message_response import CreateOrderMessageResponse
from crossly.model.order.create_order_message_request import CreateOrderMessageRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 
    create_order_message_request = CreateOrderMessageRequest(
        body="body_example",
        subject="subject_example",
    ) # CreateOrderMessageRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Message the order's buyer on the marketplace.
        api_response = api_instance.create_order_message(id, create_order_message_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_message: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_order_message_request** | **CreateOrderMessageRequest**|  |

### Return type

**CreateOrderMessageResponse**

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

# **create_order_order_chat**
> OkResponse create_order_order_chat(id, create_order_order_chat_request)

Send a message to the order's buyer chat on the marketplace. Mirrored into the Crossly inbox.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.create_order_order_chat_request import CreateOrderOrderChatRequest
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
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 
    create_order_order_chat_request = CreateOrderOrderChatRequest(
        body="body_example",
    ) # CreateOrderOrderChatRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Send a message to the order's buyer chat on the marketplace. Mirrored into the Crossly inbox.
        api_response = api_instance.create_order_order_chat(id, create_order_order_chat_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_order_chat: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_order_order_chat_request** | **CreateOrderOrderChatRequest**|  |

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

# **create_order_pack_scan**
> CreateOrderPackScanResponse create_order_pack_scan(id)

Check a scanned item against the order being packed (a SKU, custom label, item id, unit serial or passport code; a matching unit is attached to the order): ok true with matchedBy (sku | custom_label | item_id | serial | passport), expectedQuantity and, for a unit, unit { unitId, serial, passportCode, unitsPacked }; or ok false, a blocking refusal, with reason (wrong_item | no_item | unit_unavailable | order_complete) and the expected item.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.create_order_pack_scan_response import CreateOrderPackScanResponse
from crossly.model.common.error import Error
from crossly.model.order.create_order_pack_scan_request import CreateOrderPackScanRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 
    create_order_pack_scan_request = CreateOrderPackScanRequest(
        code="code_example",
    ) # CreateOrderPackScanRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Check a scanned item against the order being packed (a SKU, custom label, item id, unit serial or passport code; a matching unit is attached to the order): ok true with matchedBy (sku | custom_label | item_id | serial | passport), expectedQuantity and, for a unit, unit { unitId, serial, passportCode, unitsPacked }; or ok false, a blocking refusal, with reason (wrong_item | no_item | unit_unavailable | order_complete) and the expected item.
        api_response = api_instance.create_order_pack_scan(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_pack_scan: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Check a scanned item against the order being packed (a SKU, custom label, item id, unit serial or passport code; a matching unit is attached to the order): ok true with matchedBy (sku | custom_label | item_id | serial | passport), expectedQuantity and, for a unit, unit { unitId, serial, passportCode, unitsPacked }; or ok false, a blocking refusal, with reason (wrong_item | no_item | unit_unavailable | order_complete) and the expected item.
        api_response = api_instance.create_order_pack_scan(id, create_order_pack_scan_request=create_order_pack_scan_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_pack_scan: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_order_pack_scan_request** | **CreateOrderPackScanRequest**|  | [optional]

### Return type

**CreateOrderPackScanResponse**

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

# **create_order_pickup**
> CreateOrderPickupResponse create_order_pickup(create_order_pickup_request)

Book a carrier pickup for labelled orders (one carrier per pickup; window at least an hour, up to 14 days ahead).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.create_order_pickup_request import CreateOrderPickupRequest
from crossly.model.common.error import Error
from crossly.model.order.create_order_pickup_response import CreateOrderPickupResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    create_order_pickup_request = CreateOrderPickupRequest(
        order_ids=[
            "order_ids_example",
        ],
        date="date_example",
        min_time="min_time_example",
        max_time="max_time_example",
        address=CreateOrderPickupRequestAddress(
            street1="street1_example",
            city="city_example",
            state="state_example",
            zip="zip_example",
            country="country_example",
        ),
        instructions="instructions_example",
    ) # CreateOrderPickupRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Book a carrier pickup for labelled orders (one carrier per pickup; window at least an hour, up to 14 days ahead).
        api_response = api_instance.create_order_pickup(create_order_pickup_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_pickup: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_order_pickup_request** | **CreateOrderPickupRequest**|  |

### Return type

**CreateOrderPickupResponse**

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

# **create_order_pickup_label**
> CreateOrderPickupLabelResponse create_order_pickup_label(id)

Buy the carrier label for a Crossly order the buyer collects from a pickup point (debits your shipping wallet). 402 when the wallet is short. An order that already has a label answers 409 label_exists unless allowSecondLabel is true.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.create_order_pickup_label_response import CreateOrderPickupLabelResponse
from crossly.model.common.error import Error
from crossly.model.order.create_order_pickup_label_request import CreateOrderPickupLabelRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 
    create_order_pickup_label_request = CreateOrderPickupLabelRequest(
        allow_second_label=True,
    ) # CreateOrderPickupLabelRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Buy the carrier label for a Crossly order the buyer collects from a pickup point (debits your shipping wallet). 402 when the wallet is short. An order that already has a label answers 409 label_exists unless allowSecondLabel is true.
        api_response = api_instance.create_order_pickup_label(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_pickup_label: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Buy the carrier label for a Crossly order the buyer collects from a pickup point (debits your shipping wallet). 402 when the wallet is short. An order that already has a label answers 409 label_exists unless allowSecondLabel is true.
        api_response = api_instance.create_order_pickup_label(id, create_order_pickup_label_request=create_order_pickup_label_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_pickup_label: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_order_pickup_label_request** | **CreateOrderPickupLabelRequest**|  | [optional]

### Return type

**CreateOrderPickupLabelResponse**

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

# **create_order_platform_label_package**
> GetOrderWhatnotShipmentResponse create_order_platform_label_package(id)

Save the package (weight oz, box inches) the marketplace prices the label from.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.order.get_order_whatnot_shipment_response import GetOrderWhatnotShipmentResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Save the package (weight oz, box inches) the marketplace prices the label from.
        api_response = api_instance.create_order_platform_label_package(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_platform_label_package: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetOrderWhatnotShipmentResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_order_platform_label_package_quote**
> CreateOrderWhatnotPackageQuoteResponse create_order_platform_label_package_quote(id)

Quote what a change to the marketplace shipment's package costs (cents).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.order.create_order_whatnot_package_quote_response import CreateOrderWhatnotPackageQuoteResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Quote what a change to the marketplace shipment's package costs (cents).
        api_response = api_instance.create_order_platform_label_package_quote(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_platform_label_package_quote: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**CreateOrderWhatnotPackageQuoteResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_order_platform_label_pull**
> CreateOrderPlatformLabelPullResponse create_order_platform_label_pull(id)

Pull the marketplace's prepaid label into Crossly (every platform with a label descriptor).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.order.create_order_platform_label_pull_response import CreateOrderPlatformLabelPullResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Pull the marketplace's prepaid label into Crossly (every platform with a label descriptor).
        api_response = api_instance.create_order_platform_label_pull(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_platform_label_pull: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**CreateOrderPlatformLabelPullResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_order_platform_label_purchase**
> CreateOrderPlatformLabelPurchaseResponse create_order_platform_label_purchase(id)

Buy a replacement / extra marketplace label, or have the marketplace generate it, and record it.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.create_order_platform_label_purchase_response import CreateOrderPlatformLabelPurchaseResponse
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
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Buy a replacement / extra marketplace label, or have the marketplace generate it, and record it.
        api_response = api_instance.create_order_platform_label_purchase(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_platform_label_purchase: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**CreateOrderPlatformLabelPurchaseResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_order_platform_label_quote**
> CreateOrderPlatformLabelQuoteResponse create_order_platform_label_quote(id)

Quote what buying a marketplace label costs, before you are charged.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.create_order_platform_label_quote_response import CreateOrderPlatformLabelQuoteResponse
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
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Quote what buying a marketplace label costs, before you are charged.
        api_response = api_instance.create_order_platform_label_quote(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_platform_label_quote: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**CreateOrderPlatformLabelQuoteResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_order_print_queue_print**
> CreateOrderPrintQueuePrintResponse create_order_print_queue_print()

Print the queue on your print agent: results per order (printed | already_printed | no_label | pull_failed | no_agent | failed, reason). Each parcel prints once; with no agent online it stops and queues nothing.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.order.create_order_print_queue_print_request import CreateOrderPrintQueuePrintRequest
from crossly.model.order.create_order_print_queue_print_response import CreateOrderPrintQueuePrintResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    create_order_print_queue_print_request = CreateOrderPrintQueuePrintRequest(
        order_ids=[
            "order_ids_example",
        ],
        reprint=True,
    ) # CreateOrderPrintQueuePrintRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Print the queue on your print agent: results per order (printed | already_printed | no_label | pull_failed | no_agent | failed, reason). Each parcel prints once; with no agent online it stops and queues nothing.
        api_response = api_instance.create_order_print_queue_print(create_order_print_queue_print_request=create_order_print_queue_print_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_print_queue_print: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_order_print_queue_print_request** | **CreateOrderPrintQueuePrintRequest**|  | [optional]

### Return type

**CreateOrderPrintQueuePrintResponse**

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

# **create_order_pull_platform_label**
> CreateOrderPullPlatformLabelResponse create_order_pull_platform_label(id)

Pull a pre-paid label from cookie platforms (Poshmark/Mercari).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.create_order_pull_platform_label_response import CreateOrderPullPlatformLabelResponse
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
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Pull a pre-paid label from cookie platforms (Poshmark/Mercari).
        api_response = api_instance.create_order_pull_platform_label(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_pull_platform_label: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**CreateOrderPullPlatformLabelResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_order_rate**
> CreateOrderRateResponse create_order_rate(id, create_order_rate_request)

Crossly Shipping rate quote for an order.

Optional add-ons, priced into every quoted rate and carried by the label bought from one: `insurance` ({ amountCents }, null = none), `signature` (none | standard | adult) and, for a label that crosses a border, `customs` ({ contentsType, items[{ description, quantity, valueCents, hsCode?, originCountry, weightOz? }], eelPfc? }). Omitted fields follow the store’s rules; GET /v1/orders/{id}/shipping-protection returns the starting values.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.create_order_rate_request import CreateOrderRateRequest
from crossly.model.common.error import Error
from crossly.model.order.create_order_rate_response import CreateOrderRateResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 
    create_order_rate_request = CreateOrderRateRequest(
        weight_oz=3.14,
        insurance=CreateOrderRateRequestInsurance(
            amount_cents=3.14,
        ),
        signature="none",
        customs=CreateOrderRateRequestCustoms(
            items=[
                CreateOrderRateRequestCustomsItems(
                    description="description_example",
                    quantity=3.14,
                    value_cents=3.14,
                    origin_country="origin_country_example",
                    weight_oz=3.14,
                    hs_code="hs_code_example",
                ),
            ],
            contents_type="MERCHANDISE",
            contents_explanation="contents_explanation_example",
            eel_pfc="NOEEI_30_37_a",
        ),
        preset_id="preset_id_example",
        length_in=3.14,
        width_in=3.14,
        height_in=3.14,
    ) # CreateOrderRateRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Crossly Shipping rate quote for an order.
        api_response = api_instance.create_order_rate(id, create_order_rate_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_rate: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_order_rate_request** | **CreateOrderRateRequest**|  |

### Return type

**CreateOrderRateResponse**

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

# **create_order_refund**
> CreateOrderRefundResponse create_order_refund(id)

DEPRECATED: use POST /v1/orders/{id}/refunds. Full or partial refund (amount in dollars). Same idempotency and cap as /refunds: the same request twice refunds once (Idempotency-Key, else the body), never past what the buyer paid.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.create_order_refund_response import CreateOrderRefundResponse
from crossly.model.common.error import Error
from crossly.model.order.create_order_refund_request import CreateOrderRefundRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 
    create_order_refund_request = CreateOrderRefundRequest(
        amount=3.14,
        reason="reason_example",
    ) # CreateOrderRefundRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # DEPRECATED: use POST /v1/orders/{id}/refunds. Full or partial refund (amount in dollars). Same idempotency and cap as /refunds: the same request twice refunds once (Idempotency-Key, else the body), never past what the buyer paid.
        api_response = api_instance.create_order_refund(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_refund: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # DEPRECATED: use POST /v1/orders/{id}/refunds. Full or partial refund (amount in dollars). Same idempotency and cap as /refunds: the same request twice refunds once (Idempotency-Key, else the body), never past what the buyer paid.
        api_response = api_instance.create_order_refund(id, create_order_refund_request=create_order_refund_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_refund: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_order_refund_request** | **CreateOrderRefundRequest**|  | [optional]

### Return type

**CreateOrderRefundResponse**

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

# **create_order_refund_by_id**
> CreateOrderRefundByIdResponse create_order_refund_by_id(id)

Refund an order, in full or in part. `amount` is dollars; omit it for everything left (or the line items' value). Crossly-marketplace orders refund the buyer's card; crossposted orders refund through the marketplace, or fail not_supported_on_platform. Never refunds past the order (refund_exceeds_remaining). The same request twice refunds once: send an Idempotency-Key (without one, the body is the key). A partial refund keeps the order's status. What the platform takes (full/partial, its own reason keys, a comment) is GET /v1/orders/{id}/refund-options; a request outside it fails partial_refund_unsupported, invalid_refund_reason or refund_exceeds_item_amount. Fires order.refunded.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.create_order_refund_by_id_request import CreateOrderRefundByIdRequest
from crossly.model.order.create_order_refund_by_id_response import CreateOrderRefundByIdResponse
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
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 
    create_order_refund_by_id_request = CreateOrderRefundByIdRequest(
        reason="reason_example",
        amount=3.14,
        comment="comment_example",
        line_items=[
            CreateOrderRefundByIdRequestLineItems(
                quantity=3.14,
                order_id="order_id_example",
                amount=3.14,
            ),
        ],
    ) # CreateOrderRefundByIdRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Refund an order, in full or in part. `amount` is dollars; omit it for everything left (or the line items' value). Crossly-marketplace orders refund the buyer's card; crossposted orders refund through the marketplace, or fail not_supported_on_platform. Never refunds past the order (refund_exceeds_remaining). The same request twice refunds once: send an Idempotency-Key (without one, the body is the key). A partial refund keeps the order's status. What the platform takes (full/partial, its own reason keys, a comment) is GET /v1/orders/{id}/refund-options; a request outside it fails partial_refund_unsupported, invalid_refund_reason or refund_exceeds_item_amount. Fires order.refunded.
        api_response = api_instance.create_order_refund_by_id(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_refund_by_id: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Refund an order, in full or in part. `amount` is dollars; omit it for everything left (or the line items' value). Crossly-marketplace orders refund the buyer's card; crossposted orders refund through the marketplace, or fail not_supported_on_platform. Never refunds past the order (refund_exceeds_remaining). The same request twice refunds once: send an Idempotency-Key (without one, the body is the key). A partial refund keeps the order's status. What the platform takes (full/partial, its own reason keys, a comment) is GET /v1/orders/{id}/refund-options; a request outside it fails partial_refund_unsupported, invalid_refund_reason or refund_exceeds_item_amount. Fires order.refunded.
        api_response = api_instance.create_order_refund_by_id(id, create_order_refund_by_id_request=create_order_refund_by_id_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_refund_by_id: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_order_refund_by_id_request** | **CreateOrderRefundByIdRequest**|  | [optional]

### Return type

**CreateOrderRefundByIdResponse**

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

# **create_order_refund_resolve**
> ListOrderRefundsItem create_order_refund_resolve(id, refund_id)

Settle an `unverified` refund (one Crossly could not confirm with the marketplace after its request was interrupted) once you have checked the marketplace: succeeded (with the amount actually refunded, dollars) or failed (nothing moved; the same Idempotency-Key can then try again). Crossly-marketplace refunds are confirmed by support instead.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.list_order_refunds_item import ListOrderRefundsItem
from crossly.model.order.create_order_refund_resolve_request import CreateOrderRefundResolveRequest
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
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 
    refund_id = "refundId_example" # str | 
    create_order_refund_resolve_request = CreateOrderRefundResolveRequest(
        outcome="failed",
        amount=3.14,
        platform_refund_id="platform_refund_id_example",
    ) # CreateOrderRefundResolveRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Settle an `unverified` refund (one Crossly could not confirm with the marketplace after its request was interrupted) once you have checked the marketplace: succeeded (with the amount actually refunded, dollars) or failed (nothing moved; the same Idempotency-Key can then try again). Crossly-marketplace refunds are confirmed by support instead.
        api_response = api_instance.create_order_refund_resolve(id, refund_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_refund_resolve: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Settle an `unverified` refund (one Crossly could not confirm with the marketplace after its request was interrupted) once you have checked the marketplace: succeeded (with the amount actually refunded, dollars) or failed (nothing moved; the same Idempotency-Key can then try again). Crossly-marketplace refunds are confirmed by support instead.
        api_response = api_instance.create_order_refund_resolve(id, refund_id, create_order_refund_resolve_request=create_order_refund_resolve_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_refund_resolve: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **refund_id** | **str**|  |
 **create_order_refund_resolve_request** | **CreateOrderRefundResolveRequest**|  | [optional]

### Return type

**ListOrderRefundsItem**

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

# **create_order_scan_form**
> CreateOrderScanFormResponse create_order_scan_form()

Create SCAN forms (one per carrier account and ship-from address) for labels the carrier has not scanned yet.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.create_order_scan_form_request import CreateOrderScanFormRequest
from crossly.model.common.error import Error
from crossly.model.order.create_order_scan_form_response import CreateOrderScanFormResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    create_order_scan_form_request = CreateOrderScanFormRequest(
        order_ids=[
            "order_ids_example",
        ],
        ship_date="ship_date_example",
    ) # CreateOrderScanFormRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Create SCAN forms (one per carrier account and ship-from address) for labels the carrier has not scanned yet.
        api_response = api_instance.create_order_scan_form(create_order_scan_form_request=create_order_scan_form_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_scan_form: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_order_scan_form_request** | **CreateOrderScanFormRequest**|  | [optional]

### Return type

**CreateOrderScanFormResponse**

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

# **create_order_ship_group_label**
> CreateOrderShipGroupLabelResponse create_order_ship_group_label(key)

Buy ONE label for a ship-together group (rateId from POST /v1/orders/{leadOrderId}/rates) and put its tracking on every member, telling each member's marketplace. refundShipping refunds Crossly buyers the shipping the combined label did not use (needs orders:refund).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.create_order_ship_group_label_response import CreateOrderShipGroupLabelResponse
from crossly.model.order.create_order_ship_group_label_request import CreateOrderShipGroupLabelRequest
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
    api_instance = orders_api.OrdersApi(api_client)
    key = "key_example" # str | The group key from GET /v1/orders/ship-groups (a-… or b-…).
    create_order_ship_group_label_request = CreateOrderShipGroupLabelRequest(
        rate_id="rate_id_example",
        label_size="4x6",
        lead_order_id="lead_order_id_example",
        refund_shipping=True,
    ) # CreateOrderShipGroupLabelRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Buy ONE label for a ship-together group (rateId from POST /v1/orders/{leadOrderId}/rates) and put its tracking on every member, telling each member's marketplace. refundShipping refunds Crossly buyers the shipping the combined label did not use (needs orders:refund).
        api_response = api_instance.create_order_ship_group_label(key)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_ship_group_label: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Buy ONE label for a ship-together group (rateId from POST /v1/orders/{leadOrderId}/rates) and put its tracking on every member, telling each member's marketplace. refundShipping refunds Crossly buyers the shipping the combined label did not use (needs orders:refund).
        api_response = api_instance.create_order_ship_group_label(key, create_order_ship_group_label_request=create_order_ship_group_label_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_ship_group_label: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **key** | **str**| The group key from GET /v1/orders/ship-groups (a-… or b-…). |
 **create_order_ship_group_label_request** | **CreateOrderShipGroupLabelRequest**|  | [optional]

### Return type

**CreateOrderShipGroupLabelResponse**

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

# **create_order_tracking**
> CreateOrderTrackingResponse create_order_tracking(id, create_order_tracking_request)

Submit tracking number + carrier and notify the platform.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.create_order_tracking_request import CreateOrderTrackingRequest
from crossly.model.common.error import Error
from crossly.model.order.create_order_tracking_response import CreateOrderTrackingResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 
    create_order_tracking_request = CreateOrderTrackingRequest(
        tracking_number="tracking_number_example",
        carrier="carrier_example",
        label_cost=3.14,
    ) # CreateOrderTrackingRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Submit tracking number + carrier and notify the platform.
        api_response = api_instance.create_order_tracking(id, create_order_tracking_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_tracking: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_order_tracking_request** | **CreateOrderTrackingRequest**|  |

### Return type

**CreateOrderTrackingResponse**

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

# **create_order_whatnot_label**
> CreateOrderWhatnotLabelResponse create_order_whatnot_label(id)

Generate the Whatnot shipping label and record it on the order.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.create_order_whatnot_label_response import CreateOrderWhatnotLabelResponse
from crossly.model.order.create_order_whatnot_label_request import CreateOrderWhatnotLabelRequest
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
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 
    create_order_whatnot_label_request = CreateOrderWhatnotLabelRequest(
        accept_surcharge_cents=3.14,
    ) # CreateOrderWhatnotLabelRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Generate the Whatnot shipping label and record it on the order.
        api_response = api_instance.create_order_whatnot_label(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_whatnot_label: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Generate the Whatnot shipping label and record it on the order.
        api_response = api_instance.create_order_whatnot_label(id, create_order_whatnot_label_request=create_order_whatnot_label_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_whatnot_label: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_order_whatnot_label_request** | **CreateOrderWhatnotLabelRequest**|  | [optional]

### Return type

**CreateOrderWhatnotLabelResponse**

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

# **create_order_whatnot_package**
> GetOrderWhatnotShipmentResponse create_order_whatnot_package(id, create_order_whatnot_package_request)

Save a Whatnot shipment package (weight oz, box inches).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.order.create_order_whatnot_package_request import CreateOrderWhatnotPackageRequest
from crossly.model.order.get_order_whatnot_shipment_response import GetOrderWhatnotShipmentResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 
    create_order_whatnot_package_request = CreateOrderWhatnotPackageRequest(
        weight_oz=3.14,
        length_in=3.14,
        width_in=3.14,
        height_in=3.14,
        accept_cost_cents=3.14,
    ) # CreateOrderWhatnotPackageRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Save a Whatnot shipment package (weight oz, box inches).
        api_response = api_instance.create_order_whatnot_package(id, create_order_whatnot_package_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_whatnot_package: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_order_whatnot_package_request** | **CreateOrderWhatnotPackageRequest**|  |

### Return type

**GetOrderWhatnotShipmentResponse**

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

# **create_order_whatnot_package_quote**
> CreateOrderWhatnotPackageQuoteResponse create_order_whatnot_package_quote(id, create_order_whatnot_package_request)

Quote what a Whatnot package change costs (cents).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.order.create_order_whatnot_package_quote_response import CreateOrderWhatnotPackageQuoteResponse
from crossly.model.order.create_order_whatnot_package_request import CreateOrderWhatnotPackageRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 
    create_order_whatnot_package_request = CreateOrderWhatnotPackageRequest(
        weight_oz=3.14,
        length_in=3.14,
        width_in=3.14,
        height_in=3.14,
        accept_cost_cents=3.14,
    ) # CreateOrderWhatnotPackageRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Quote what a Whatnot package change costs (cents).
        api_response = api_instance.create_order_whatnot_package_quote(id, create_order_whatnot_package_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_order_whatnot_package_quote: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_order_whatnot_package_request** | **CreateOrderWhatnotPackageRequest**|  |

### Return type

**CreateOrderWhatnotPackageQuoteResponse**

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

# **create_rental_approve**
> RentalResponse create_rental_approve(id)

Approve a requested rental (offers with requireApproval): the renter’s held card is charged.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.common.rental_response import RentalResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Approve a requested rental (offers with requireApproval): the renter’s held card is charged.
        api_response = api_instance.create_rental_approve(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_rental_approve: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**RentalResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_rental_cancel**
> RentalResponse create_rental_cancel(id)

Cancel a booked rental that has not shipped: the renter is refunded in full.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.common.rental_response import RentalResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Cancel a booked rental that has not shipped: the renter is refunded in full.
        api_response = api_instance.create_rental_cancel(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_rental_cancel: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**RentalResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_rental_claim**
> RentalResponse create_rental_claim(id, create_rental_claim_request)

Claim part or all of the deposit (cents, a note, photo URLs): within 3 days of the return, or 14 days after the end if it never came back.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.rental.create_rental_claim_request import CreateRentalClaimRequest
from crossly.model.common.rental_response import RentalResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 
    create_rental_claim_request = CreateRentalClaimRequest(
        cents=3.14,
        note="note_example",
        photos=[
            "photos_example",
        ],
    ) # CreateRentalClaimRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Claim part or all of the deposit (cents, a note, photo URLs): within 3 days of the return, or 14 days after the end if it never came back.
        api_response = api_instance.create_rental_claim(id, create_rental_claim_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_rental_claim: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_rental_claim_request** | **CreateRentalClaimRequest**|  |

### Return type

**RentalResponse**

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

# **create_rental_decline**
> RentalResponse create_rental_decline(id)

Decline a requested rental: the hold on the renter’s card is released.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.common.rental_response import RentalResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Decline a requested rental: the hold on the renter’s card is released.
        api_response = api_instance.create_rental_decline(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_rental_decline: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**RentalResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_rental_delivered**
> RentalResponse create_rental_delivered(id)

Mark a rental delivered to the renter.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.common.rental_response import RentalResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Mark a rental delivered to the renter.
        api_response = api_instance.create_rental_delivered(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_rental_delivered: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**RentalResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_rental_extension_decide**
> CreateRentalExtensionDecideResponse create_rental_extension_decide(id, extension_id, create_rental_extension_decide_request)

Approve or decline a renter’s request for more days.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.rental.create_rental_extension_decide_request import CreateRentalExtensionDecideRequest
from crossly.model.common.error import Error
from crossly.model.rental.create_rental_extension_decide_response import CreateRentalExtensionDecideResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 
    extension_id = "extensionId_example" # str | 
    create_rental_extension_decide_request = CreateRentalExtensionDecideRequest(
        approve=True,
    ) # CreateRentalExtensionDecideRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Approve or decline a renter’s request for more days.
        api_response = api_instance.create_rental_extension_decide(id, extension_id, create_rental_extension_decide_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_rental_extension_decide: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **extension_id** | **str**|  |
 **create_rental_extension_decide_request** | **CreateRentalExtensionDecideRequest**|  |

### Return type

**CreateRentalExtensionDecideResponse**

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

# **create_rental_inspect**
> RentalResponse create_rental_inspect(id)

Record the return inspection: the checklist, photos, and optionally release the deposit.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.rental.create_rental_inspect_request import CreateRentalInspectRequest
from crossly.model.common.rental_response import RentalResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 
    create_rental_inspect_request = CreateRentalInspectRequest(
        checklist=[
            ItemOk(
                item="item_example",
                ok=True,
            ),
        ],
        photos=[
            "photos_example",
        ],
        release=True,
    ) # CreateRentalInspectRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Record the return inspection: the checklist, photos, and optionally release the deposit.
        api_response = api_instance.create_rental_inspect(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_rental_inspect: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Record the return inspection: the checklist, photos, and optionally release the deposit.
        api_response = api_instance.create_rental_inspect(id, create_rental_inspect_request=create_rental_inspect_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_rental_inspect: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_rental_inspect_request** | **CreateRentalInspectRequest**|  | [optional]

### Return type

**RentalResponse**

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

# **create_rental_label**
> RentalResponse create_rental_label(id)

Buy both labels for a booked rental: outbound to the renter, and the return label they use.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.common.rental_response import RentalResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Buy both labels for a booked rental: outbound to the renter, and the return label they use.
        api_response = api_instance.create_rental_label(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_rental_label: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**RentalResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_rental_not_returned**
> RentalResponse create_rental_not_returned(id)

Report a rental not returned (14 days past due): the deposit goes to you.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.common.rental_response import RentalResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Report a rental not returned (14 days past due): the deposit goes to you.
        api_response = api_instance.create_rental_not_returned(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_rental_not_returned: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**RentalResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_rental_release_deposit**
> RentalResponse create_rental_release_deposit(id)

Release the deposit now, without a claim.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.common.rental_response import RentalResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Release the deposit now, without a claim.
        api_response = api_instance.create_rental_release_deposit(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_rental_release_deposit: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**RentalResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_rental_returned**
> RentalResponse create_rental_returned(id)

Mark a rental back with you. You then have 3 days to claim damage before the deposit goes back.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.common.rental_response import RentalResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Mark a rental back with you. You then have 3 days to claim damage before the deposit goes back.
        api_response = api_instance.create_rental_returned(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_rental_returned: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**RentalResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_rental_shipped**
> RentalResponse create_rental_shipped(id)

Mark a booked rental shipped, with at least 2 photos of its condition as it leaves (URLs you uploaded) — the evidence any later claim is judged against.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.common.rental_response import RentalResponse
from crossly.model.rental.create_rental_shipped_request import CreateRentalShippedRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 
    create_rental_shipped_request = CreateRentalShippedRequest(
        photos=[
            "photos_example",
        ],
    ) # CreateRentalShippedRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Mark a booked rental shipped, with at least 2 photos of its condition as it leaves (URLs you uploaded) — the evidence any later claim is judged against.
        api_response = api_instance.create_rental_shipped(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_rental_shipped: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Mark a booked rental shipped, with at least 2 photos of its condition as it leaves (URLs you uploaded) — the evidence any later claim is judged against.
        api_response = api_instance.create_rental_shipped(id, create_rental_shipped_request=create_rental_shipped_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->create_rental_shipped: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_rental_shipped_request** | **CreateRentalShippedRequest**|  | [optional]

### Return type

**RentalResponse**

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

# **get_appointment_availability**
> GetAppointmentAvailabilityResponse get_appointment_availability()

Your weekly appointment hours: timeZone, weekly ranges per ISO weekday (1 = Monday) and date overrides.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.appointment.get_appointment_availability_response import GetAppointmentAvailabilityResponse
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
    api_instance = orders_api.OrdersApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your weekly appointment hours: timeZone, weekly ranges per ISO weekday (1 = Monday) and date overrides.
        api_response = api_instance.get_appointment_availability()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->get_appointment_availability: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetAppointmentAvailabilityResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_appointment_type_slot**
> GetAppointmentTypeSlotResponse get_appointment_type_slot(id, start, end, time_zone)

Open times of an appointment type between two dates (`start`, `end`: YYYY-MM-DD; `timeZone`: IANA).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.appointment.get_appointment_type_slot_response import GetAppointmentTypeSlotResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 
    start = "start_example" # str | 
    end = "end_example" # str | 
    time_zone = "timeZone_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Open times of an appointment type between two dates (`start`, `end`: YYYY-MM-DD; `timeZone`: IANA).
        api_response = api_instance.get_appointment_type_slot(id, start, end, time_zone)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->get_appointment_type_slot: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **start** | **str**|  |
 **end** | **str**|  |
 **time_zone** | **str**|  |

### Return type

**GetAppointmentTypeSlotResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_device_scale**
> GetDeviceScaleResponse get_device_scale()

Read your USB postal scale: ok true with weightOz and stable, or ok false with reason (no_agent | not_capable | offline | failed | timeout).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.device.get_device_scale_response import GetDeviceScaleResponse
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
    api_instance = orders_api.OrdersApi(api_client)
    agent_id = "agentId_example" # str |  (optional)
    timeout_ms = 1 # int |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Read your USB postal scale: ok true with weightOz and stable, or ok false with reason (no_agent | not_capable | offline | failed | timeout).
        api_response = api_instance.get_device_scale(agent_id=agent_id, timeout_ms=timeout_ms)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->get_device_scale: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **agent_id** | **str**|  | [optional]
 **timeout_ms** | **int**|  | [optional]

### Return type

**GetDeviceScaleResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_order**
> GetOrderResponse get_order(id)

Get one order, with its sale price, fees, SKU and line items.

Each order carries its sale exactly as the order.created webhook sent it: salePrice, platformFee, taxCollected and shippingCharged in DOLLARS as JSON numbers (not decimal strings), feeSource (\"exact\" = the fee the marketplace charged, \"estimated\"), sku (the SKU of the listing), quantity (units), and lineItems: one entry per order row {lineKey, listingId, inventoryItemId, platformListingId (the MARKETPLACE listing id), sku (variant SKU, else the listing SKU), variantId, quantity, unitPrice (dollars per unit, rounded to the cent), total (dollars)}. A multi-item marketplace order is one order row per line sharing platformOrderId, each with its own lineKey. detailsPending: true (the sale was recorded before its price and buyer loaded), an order with no sale, or a sale with no listing behind it has null money and lineItems [] (sku and quantity are still given when known). channel is the business channel that sold it (retail, wholesale, auction, live, world, pos), purchaseOrderRef the buyer's PO number, and trade the on-account invoice behind a wholesale order {invoiceId, invoiceNumber, invoiceStatus (open, partial, overdue, paid, void), netDays, dueAt, totalCents, amountPaidCents, balanceCents} or null, and buyerCompany the trade buyer's business {id, name}: their company (id set), else their verified business name (id null), or null on a consumer order. orderNumber is the readable order number of a Crossly sale (NNN-NNNNNNN-NNNNNNN, the same number the buyer sees); null on other platforms, whose platformOrderId is readable. Show orderNumber ?? platformOrderId; platformOrderId stays the payment reference of a Crossly sale. clientReferenceId (on the order and on each line item) is YOUR id for the listing that sold, as you set it on POST or PATCH /v1/listings; null when you gave none. Match sales by it rather than by SKU. Each line item also carries dashboardUrl, the sold listing's page in the seller dashboard (https://crossly.net/listings/<id>/edit).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.order.get_order_response import GetOrderResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Get one order, with its sale price, fees, SKU and line items.
        api_response = api_instance.get_order(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->get_order: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetOrderResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_order_cancel_eligibility**
> GetOrderCancelEligibilityResponse get_order_cancel_eligibility(id)

Whether this order can be cancelled, and which reason codes the marketplace accepts.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.order.get_order_cancel_eligibility_response import GetOrderCancelEligibilityResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Whether this order can be cancelled, and which reason codes the marketplace accepts.
        api_response = api_instance.get_order_cancel_eligibility(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->get_order_cancel_eligibility: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetOrderCancelEligibilityResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_order_cancel_request**
> GetOrderCancelRequestResponse get_order_cancel_request(id)

The buyer's cancel request on this order (state, deadline to answer, what the buyer gets back), or null.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.order.get_order_cancel_request_response import GetOrderCancelRequestResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # The buyer's cancel request on this order (state, deadline to answer, what the buyer gets back), or null.
        api_response = api_instance.get_order_cancel_request(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->get_order_cancel_request: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetOrderCancelRequestResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_order_count**
> {str: (float,)} get_order_count()

Tab badge counts by status.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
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
    api_instance = orders_api.OrdersApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Tab badge counts by status.
        api_response = api_instance.get_order_count()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->get_order_count: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**{str: (float,)}**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_order_delivery_photo**
> GetOrderDeliveryPhotoResponse get_order_delivery_photo(id)

The courier's delivery photo for this order, pulled automatically, with where it came from.

Crossly pulls the doorstep photo from whoever has it (the carrier API, e.g. UPS; Trackified when its tracking carries one; the marketplace when its payload does) and stores it on the order. state is found | none | not_delivered; source / sourceLabel say where it came from (\"From UPS\", \"Added by you\"); checked lists who was asked when there is none. Carriers often attach the photo hours after delivery.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.get_order_delivery_photo_response import GetOrderDeliveryPhotoResponse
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
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # The courier's delivery photo for this order, pulled automatically, with where it came from.
        api_response = api_instance.get_order_delivery_photo(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->get_order_delivery_photo: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetOrderDeliveryPhotoResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_order_evidence**
> GetOrderEvidenceResponse get_order_evidence(id)

Everything recorded about how this order was packed and how it arrived.

Returns the packing capture and its attestation verdict, the seal comparison (dispatch vs arrival), the buyer's arrival-condition state, and the identified units that shipped. Absence is reported as absence — an empty section means nothing was recorded, never that nothing happened.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.get_order_evidence_response import GetOrderEvidenceResponse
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
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Everything recorded about how this order was packed and how it arrived.
        api_response = api_instance.get_order_evidence(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->get_order_evidence: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetOrderEvidenceResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_order_label_print**
> file_type get_order_label_print(id)

The order's shipping label as a PDF sized for printing (cropped, upright, fitted).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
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
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 
    size = "4x6" # str | Paper. Default 4x6. (optional)
    flip = "0" # str | Turn the label a half turn. (optional)
    parcel_id = "parcelId_example" # str | A specific parcel's label; default the order's primary. (optional)

    # example passing only required values which don't have defaults set
    try:
        # The order's shipping label as a PDF sized for printing (cropped, upright, fitted).
        api_response = api_instance.get_order_label_print(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->get_order_label_print: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # The order's shipping label as a PDF sized for printing (cropped, upright, fitted).
        api_response = api_instance.get_order_label_print(id, size=size, flip=flip, parcel_id=parcel_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->get_order_label_print: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **size** | **str**| Paper. Default 4x6. | [optional]
 **flip** | **str**| Turn the label a half turn. | [optional]
 **parcel_id** | **str**| A specific parcel&#39;s label; default the order&#39;s primary. | [optional]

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

# **get_order_order_chat**
> GetOrderOrderChatResponse get_order_order_chat(id)

The order's buyer chat thread on the marketplace (separate from listing comments): { orderId, platform, messages: [{ id, sender (buyer|seller|platform), body, sentAt, attachments? }], canSend }, oldest message first.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.order.get_order_order_chat_response import GetOrderOrderChatResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # The order's buyer chat thread on the marketplace (separate from listing comments): { orderId, platform, messages: [{ id, sender (buyer|seller|platform), body, sentAt, attachments? }], canSend }, oldest message first.
        api_response = api_instance.get_order_order_chat(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->get_order_order_chat: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetOrderOrderChatResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_order_packing_slip**
> file_type get_order_packing_slip(id)

Single-order packing slip PDF.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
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
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Single-order packing slip PDF.
        api_response = api_instance.get_order_packing_slip(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->get_order_packing_slip: %s\n" % e)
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

# **get_order_pick_list**
> GetOrderPickListResponse get_order_pick_list()

The items to pull for a batch of orders, grouped by storage bin: groups[{bin, lines[{orderId, orderNumber, platform, title, sku, quantity, buyer}]}], orderCount, itemCount. orderIds (comma list, at most 500) or every order still to ship; storefrontId for one store; format=pdf for the printable list.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.order.get_order_pick_list_response import GetOrderPickListResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    order_ids = "orderIds_example" # str |  (optional)
    format = "json" # str |  (optional)
    storefront_id = "storefrontId_example" # str |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # The items to pull for a batch of orders, grouped by storage bin: groups[{bin, lines[{orderId, orderNumber, platform, title, sku, quantity, buyer}]}], orderCount, itemCount. orderIds (comma list, at most 500) or every order still to ship; storefrontId for one store; format=pdf for the printable list.
        api_response = api_instance.get_order_pick_list(order_ids=order_ids, format=format, storefront_id=storefront_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->get_order_pick_list: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **order_ids** | **str**|  | [optional]
 **format** | **str**|  | [optional]
 **storefront_id** | **str**|  | [optional]

### Return type

**GetOrderPickListResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_order_platform_label_option**
> GetOrderPlatformLabelOptionResponse get_order_platform_label_option(id)

What buying a marketplace label offers for this order (weight tiers, mailbox state).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.order.get_order_platform_label_option_response import GetOrderPlatformLabelOptionResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # What buying a marketplace label offers for this order (weight tiers, mailbox state).
        api_response = api_instance.get_order_platform_label_option(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->get_order_platform_label_option: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetOrderPlatformLabelOptionResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_order_platform_label_packing_slip**
> UrlExpiresInSecondsResponse get_order_platform_label_packing_slip(id)

A fresh link to the marketplace's own packing slip PDF.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.common.url_expires_in_seconds_response import UrlExpiresInSecondsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # A fresh link to the marketplace's own packing slip PDF.
        api_response = api_instance.get_order_platform_label_packing_slip(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->get_order_platform_label_packing_slip: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**UrlExpiresInSecondsResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_order_platform_label_state**
> GetOrderWhatnotShipmentResponse get_order_platform_label_state(id)

The marketplace's shipment for an order (package, label, tracking). Records a label found on it.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.order.get_order_whatnot_shipment_response import GetOrderWhatnotShipmentResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # The marketplace's shipment for an order (package, label, tracking). Records a label found on it.
        api_response = api_instance.get_order_platform_label_state(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->get_order_platform_label_state: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetOrderWhatnotShipmentResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_order_platform_label_url**
> UrlExpiresInSecondsResponse get_order_platform_label_url(id)

A fresh, short-lived link to the marketplace's label sheet. Never stored.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.common.url_expires_in_seconds_response import UrlExpiresInSecondsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # A fresh, short-lived link to the marketplace's label sheet. Never stored.
        api_response = api_instance.get_order_platform_label_url(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->get_order_platform_label_url: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**UrlExpiresInSecondsResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_order_print_queue**
> GetOrderPrintQueueResponse get_order_print_queue()

The labels waiting to print: items (orderId, parcelId, platform, buyerName, itemTitle, labelReady, canPull, weightOz, ageMinutes) and agent (online, agentId, printerName, media; null when none is paired).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.order.get_order_print_queue_response import GetOrderPrintQueueResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # The labels waiting to print: items (orderId, parcelId, platform, buyerName, itemTitle, labelReady, canPull, weightOz, ageMinutes) and agent (online, agentId, printerName, media; null when none is paired).
        api_response = api_instance.get_order_print_queue()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->get_order_print_queue: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetOrderPrintQueueResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_order_proof_of_delivery**
> GetOrderProofOfDeliveryResponse get_order_proof_of_delivery(id)

Proof-of-delivery evidence from the carrier's scan record (PDF, or JSON).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.order.get_order_proof_of_delivery_response import GetOrderProofOfDeliveryResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Proof-of-delivery evidence from the carrier's scan record (PDF, or JSON).
        api_response = api_instance.get_order_proof_of_delivery(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->get_order_proof_of_delivery: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetOrderProofOfDeliveryResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_order_refund_option**
> GetOrderRefundOptionResponse get_order_refund_option(id)

What a refund on this order may be, from the platform's declared capability: whether Crossly can refund it at all, full and/or partial, what a partial is measured against (total = what the buyer paid, item = the item price only), whether it may precede shipment, the platform's own reason keys (when listed, a refund's reason must be one of them), whether a comment is sent, whether the refund IS cancelling the sale (cancelsSale: Mercari, full only), whether the window closes when the order completes (untilCompleted; windowClosed = it has) and a one-line note on what the platform does not allow.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.get_order_refund_option_response import GetOrderRefundOptionResponse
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
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # What a refund on this order may be, from the platform's declared capability: whether Crossly can refund it at all, full and/or partial, what a partial is measured against (total = what the buyer paid, item = the item price only), whether it may precede shipment, the platform's own reason keys (when listed, a refund's reason must be one of them), whether a comment is sent, whether the refund IS cancelling the sale (cancelsSale: Mercari, full only), whether the window closes when the order completes (untilCompleted; windowClosed = it has) and a one-line note on what the platform does not allow.
        api_response = api_instance.get_order_refund_option(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->get_order_refund_option: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetOrderRefundOptionResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_order_sales_tax**
> GetOrderSalesTaxResponse get_order_sales_tax(id)

Who collected sales tax on one Crossly marketplace order, where, and the seller notice.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.get_order_sales_tax_response import GetOrderSalesTaxResponse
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
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Who collected sales tax on one Crossly marketplace order, where, and the seller notice.
        api_response = api_instance.get_order_sales_tax(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->get_order_sales_tax: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetOrderSalesTaxResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_order_scan_form**
> GetOrderScanFormResponse get_order_scan_form(id)

One SCAN form; a queued form is re-read from the carrier and its PDF appears once built.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.order.get_order_scan_form_response import GetOrderScanFormResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # One SCAN form; a queued form is re-read from the carrier and its PDF appears once built.
        api_response = api_instance.get_order_scan_form(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->get_order_scan_form: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetOrderScanFormResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_order_ship_group**
> GetOrderShipGroupResponse get_order_ship_group(key)

One ship-together group. 404 once a member shipped or was cancelled.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.get_order_ship_group_response import GetOrderShipGroupResponse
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
    api_instance = orders_api.OrdersApi(api_client)
    key = "key_example" # str | The group key from GET /v1/orders/ship-groups (a-… or b-…).

    # example passing only required values which don't have defaults set
    try:
        # One ship-together group. 404 once a member shipped or was cancelled.
        api_response = api_instance.get_order_ship_group(key)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->get_order_ship_group: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **key** | **str**| The group key from GET /v1/orders/ship-groups (a-… or b-…). |

### Return type

**GetOrderShipGroupResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_order_shipment**
> GetOrderShipmentResponse get_order_shipment(id)

List the parcels an order shipped in.

An order can ship in more than one box: eBay allows a second label, Poshmark sells up to ten additional ones, and a bundle can need two. The order record carries only the PRIMARY parcel, so this is the only place the rest are visible. totalLabelCostCents sums every non-voided parcel — reading label cost off the order understates a multi-parcel order by a whole label.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.get_order_shipment_response import GetOrderShipmentResponse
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
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # List the parcels an order shipped in.
        api_response = api_instance.get_order_shipment(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->get_order_shipment: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetOrderShipmentResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_order_shipping_protection**
> GetOrderShippingProtectionResponse get_order_shipping_protection(id)

Insurance, signature and customs starting values for a Crossly Shipping label.

The store’s protection rules (insure orders over an amount, require a signature over an amount) applied to this order’s total, whether the label crosses a border and, when it does, the order’s lines as customs items. Send any of insurance / signature / customs on POST /v1/orders/{id}/rates to change them; the quoted rates include the add-on cost and the label bought from one carries them.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.order.get_order_shipping_protection_response import GetOrderShippingProtectionResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Insurance, signature and customs starting values for a Crossly Shipping label.
        api_response = api_instance.get_order_shipping_protection(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->get_order_shipping_protection: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetOrderShippingProtectionResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_order_suggested_parcel**
> GetOrderSuggestedParcelResponse get_order_suggested_parcel(id)

The suggested parcel for this order: source (learned | box | item | none), presetId, presetName, lengthIn, widthIn, heightIn, weightOz, sampleSize.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.get_order_suggested_parcel_response import GetOrderSuggestedParcelResponse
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
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # The suggested parcel for this order: source (learned | box | item | none), presetId, presetName, lengthIn, widthIn, heightIn, weightOz, sampleSize.
        api_response = api_instance.get_order_suggested_parcel(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->get_order_suggested_parcel: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetOrderSuggestedParcelResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_order_whatnot_packing_slip**
> UrlExpiresInSecondsResponse get_order_whatnot_packing_slip(id)

A fresh link to Whatnot's packing slip PDF.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.common.url_expires_in_seconds_response import UrlExpiresInSecondsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # A fresh link to Whatnot's packing slip PDF.
        api_response = api_instance.get_order_whatnot_packing_slip(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->get_order_whatnot_packing_slip: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**UrlExpiresInSecondsResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_order_whatnot_shipment**
> GetOrderWhatnotShipmentResponse get_order_whatnot_shipment(id)

Whatnot shipment for an order (package, label, tracking). Records a label found on it.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.order.get_order_whatnot_shipment_response import GetOrderWhatnotShipmentResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Whatnot shipment for an order (package, label, tracking). Records a label found on it.
        api_response = api_instance.get_order_whatnot_shipment(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->get_order_whatnot_shipment: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetOrderWhatnotShipmentResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_rental**
> GetRentalResponse get_rental(id)

One rental: its timeline, both sides’ condition photos, payments, extensions and what can be done next.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.rental.get_rental_response import GetRentalResponse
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
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # One rental: its timeline, both sides’ condition photos, payments, extensions and what can be done next.
        api_response = api_instance.get_rental(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->get_rental: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetRentalResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_rental_calendar**
> GetRentalCalendarResponse get_rental_calendar(_from, to)

Every rentable item’s bookings (per unit), turnaround buffers and blackouts between two dates (≤ 93 days).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.rental.get_rental_calendar_response import GetRentalCalendarResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    _from = "from_example" # str | 
    to = "to_example" # str | 
    platform_listing_id = "platformListingId_example" # str |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Every rentable item’s bookings (per unit), turnaround buffers and blackouts between two dates (≤ 93 days).
        api_response = api_instance.get_rental_calendar(_from, to)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->get_rental_calendar: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Every rentable item’s bookings (per unit), turnaround buffers and blackouts between two dates (≤ 93 days).
        api_response = api_instance.get_rental_calendar(_from, to, platform_listing_id=platform_listing_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->get_rental_calendar: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **_from** | **str**|  |
 **to** | **str**|  |
 **platform_listing_id** | **str**|  | [optional]

### Return type

**GetRentalCalendarResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_rental_inventory**
> GetRentalInventoryResponse get_rental_inventory(inventory_item_id)

An inventory item’s rentals: units out with a renter now (reserved on the item), upcoming bookings and returns waiting for inspection.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.rental.get_rental_inventory_response import GetRentalInventoryResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    inventory_item_id = "inventoryItemId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # An inventory item’s rentals: units out with a renter now (reserved on the item), upcoming bookings and returns waiting for inspection.
        api_response = api_instance.get_rental_inventory(inventory_item_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->get_rental_inventory: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **inventory_item_id** | **str**|  |

### Return type

**GetRentalInventoryResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_appointment_bookings**
> ListAppointmentBookingsResponse list_appointment_bookings()

Booked appointments: `when=upcoming` (default, soonest first) or `past` (latest first); page with `cursor`.

Each: id, typeId, typeTitle, startsAt, endsAt, timeZone, status (confirmed | pending | cancelled | no_show | completed), invitee { name, email }, buyerUserId, location. Appointments are booked on Calendoro, one account per store; `meta.enabled` is false when Calendoro is not switched on for Crossly.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.appointment.list_appointment_bookings_response import ListAppointmentBookingsResponse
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
    api_instance = orders_api.OrdersApi(api_client)
    when = "upcoming" # str | upcoming (default): from now on, soonest first; past: before now, latest first. (optional)
    cursor = "cursor_example" # str |  (optional)
    limit = 3.14 # float |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Booked appointments: `when=upcoming` (default, soonest first) or `past` (latest first); page with `cursor`.
        api_response = api_instance.list_appointment_bookings(when=when, cursor=cursor, limit=limit)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->list_appointment_bookings: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **when** | **str**| upcoming (default): from now on, soonest first; past: before now, latest first. | [optional]
 **cursor** | **str**|  | [optional]
 **limit** | **float**|  | [optional]

### Return type

**ListAppointmentBookingsResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_appointment_types**
> ListAppointmentTypesResponse list_appointment_types()

Your appointment types (viewings, consignment intake, authentication checks, calls), disabled ones too.

Each: id, title, purpose, durationMinutes, location { kind: in_person | phone | video, value }, buffers, minimumNoticeMinutes, maxHorizonDays, active. Appointments are booked on Calendoro, one account per store; `meta.enabled` is false when Calendoro is not switched on for Crossly.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.appointment.list_appointment_types_response import ListAppointmentTypesResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your appointment types (viewings, consignment intake, authentication checks, calls), disabled ones too.
        api_response = api_instance.list_appointment_types()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->list_appointment_types: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListAppointmentTypesResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_layaways**
> ListLayawaysResponse list_layaways()

Your items on layaway (active and paid off). Do not ship an active one: its order moves to needs_fulfillment when paid in full.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.list_layaways_response import ListLayawaysResponse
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
    api_instance = orders_api.OrdersApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your items on layaway (active and paid off). Do not ship an active one: its order moves to needs_fulfillment when paid in full.
        api_response = api_instance.list_layaways()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->list_layaways: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListLayawaysResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_live_shipments**
> ListLiveShipmentsResponse list_live_shipments()

Your show boxes: every buyer’s orders from one live show, to ship together.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.live.list_live_shipments_response import ListLiveShipmentsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    stream_id = "streamId_example" # str |  (optional)
    status = "open" # str |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Your show boxes: every buyer’s orders from one live show, to ship together.
        api_response = api_instance.list_live_shipments(stream_id=stream_id, status=status)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->list_live_shipments: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **stream_id** | **str**|  | [optional]
 **status** | **str**|  | [optional]

### Return type

**ListLiveShipmentsResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_live_stream_vault_fulfilment**
> ListLiveStreamVaultFulfilmentResponse list_live_stream_vault_fulfilment(id)

A show’s sales the Crossly vault ships, oldest first: each order, whether the vault is shipping it, waits for its ship fee or shipped it, and the tracking.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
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
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # A show’s sales the Crossly vault ships, oldest first: each order, whether the vault is shipping it, waits for its ship fee or shipped it, and the tracking.
        api_response = api_instance.list_live_stream_vault_fulfilment(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->list_live_stream_vault_fulfilment: %s\n" % e)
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

# **list_order_cancel_requests**
> ListOrderCancelRequestsResponse list_order_cancel_requests()

Buyer cancel requests still waiting on you, newest first.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.list_order_cancel_requests_response import ListOrderCancelRequestsResponse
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
    api_instance = orders_api.OrdersApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Buyer cancel requests still waiting on you, newest first.
        api_response = api_instance.list_order_cancel_requests()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->list_order_cancel_requests: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListOrderCancelRequestsResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_order_pickup_ready**
> ListOrderPickupReadyResponse list_order_pickup_ready()

Orders with a purchased Crossly Shipping label a courier can collect or a SCAN form can cover, grouped by carrier.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.order.list_order_pickup_ready_response import ListOrderPickupReadyResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Orders with a purchased Crossly Shipping label a courier can collect or a SCAN form can cover, grouped by carrier.
        api_response = api_instance.list_order_pickup_ready()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->list_order_pickup_ready: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListOrderPickupReadyResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_order_pickups**
> ListOrderPickupsResponse list_order_pickups()

Booked carrier pickups, newest first.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.order.list_order_pickups_response import ListOrderPickupsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Booked carrier pickups, newest first.
        api_response = api_instance.list_order_pickups()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->list_order_pickups: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListOrderPickupsResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_order_refunds**
> ListOrderRefundsResponse list_order_refunds(id)

Every refund requested on this order through the API or a cancel, newest first (amounts in dollars).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.list_order_refunds_response import ListOrderRefundsResponse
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
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Every refund requested on this order through the API or a cancel, newest first (amounts in dollars).
        api_response = api_instance.list_order_refunds(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->list_order_refunds: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**ListOrderRefundsResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_order_scan_forms**
> ListOrderScanFormsResponse list_order_scan_forms()

SCAN forms, newest first.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.list_order_scan_forms_response import ListOrderScanFormsResponse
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
    api_instance = orders_api.OrdersApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # SCAN forms, newest first.
        api_response = api_instance.list_order_scan_forms()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->list_order_scan_forms: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListOrderScanFormsResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_order_ship_groups**
> ListOrderShipGroupsResponse list_order_ship_groups()

Unshipped orders that go to the same buyer at the same address (any marketplace), grouped so they can ship as one parcel with one label. Biggest group first.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.order.list_order_ship_groups_response import ListOrderShipGroupsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Unshipped orders that go to the same buyer at the same address (any marketplace), grouped so they can ship as one parcel with one label. Biggest group first.
        api_response = api_instance.list_order_ship_groups()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->list_order_ship_groups: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListOrderShipGroupsResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_order_units**
> ListOrderUnitsResponse list_order_units(id)

List the identified units that shipped on an order.

The dispute-time read: what physically went out. An empty list means no identity was recorded, which is not the same as the order having no units.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.list_order_units_response import ListOrderUnitsResponse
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
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # List the identified units that shipped on an order.
        api_response = api_instance.list_order_units(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->list_order_units: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**ListOrderUnitsResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_orders**
> ListOrdersResponse list_orders()

List orders, each with its sale price, fees, SKU and line items.

Each order carries its sale exactly as the order.created webhook sent it: salePrice, platformFee, taxCollected and shippingCharged in DOLLARS as JSON numbers (not decimal strings), feeSource (\"exact\" = the fee the marketplace charged, \"estimated\"), sku (the SKU of the listing), quantity (units), and lineItems: one entry per order row {lineKey, listingId, inventoryItemId, platformListingId (the MARKETPLACE listing id), sku (variant SKU, else the listing SKU), variantId, quantity, unitPrice (dollars per unit, rounded to the cent), total (dollars)}. A multi-item marketplace order is one order row per line sharing platformOrderId, each with its own lineKey. detailsPending: true (the sale was recorded before its price and buyer loaded), an order with no sale, or a sale with no listing behind it has null money and lineItems [] (sku and quantity are still given when known). channel is the business channel that sold it (retail, wholesale, auction, live, world, pos), purchaseOrderRef the buyer's PO number, and trade the on-account invoice behind a wholesale order {invoiceId, invoiceNumber, invoiceStatus (open, partial, overdue, paid, void), netDays, dueAt, totalCents, amountPaidCents, balanceCents} or null, and buyerCompany the trade buyer's business {id, name}: their company (id set), else their verified business name (id null), or null on a consumer order. orderNumber is the readable order number of a Crossly sale (NNN-NNNNNNN-NNNNNNN, the same number the buyer sees); null on other platforms, whose platformOrderId is readable. Show orderNumber ?? platformOrderId; platformOrderId stays the payment reference of a Crossly sale. clientReferenceId (on the order and on each line item) is YOUR id for the listing that sold, as you set it on POST or PATCH /v1/listings; null when you gave none. Match sales by it rather than by SKU. Each line item also carries dashboardUrl, the sold listing's page in the seller dashboard (https://crossly.net/listings/<id>/edit).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.common.error import Error
from crossly.model.order.list_orders_response import ListOrdersResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    page = 1 # int |  (optional) if omitted the server will use the default value of 1
    limit = 25 # int |  (optional) if omitted the server will use the default value of 25
    status = "status_example" # str |  (optional)
    platform = "platform_example" # str |  (optional)
    channel = "retail" # str | Only orders sold through this business channel (e.g. wholesale). (optional)
    details = "pending" # str | pending = only orders whose sale details (price, buyer) have not loaded yet. (optional) if omitted the server will use the default value of "pending"
    unlinked = "1" # str | 1 or true = only orders whose sale is not linked to any listing (an orphan sale). (optional)
    order_number = "orderNumber_example" # str | Find an order by the number the buyer quotes: a Crossly order number (NNN-NNNNNNN-NNNNNNN, also accepted without dashes or with a leading #) or a marketplace order id (exact match on platformOrderId). (optional)
    updated_since = dateutil_parser('1970-01-01T00:00:00.00Z') # datetime | Only orders created or changed at or after this time (ISO 8601): poll with the time of your last call to catch new orders and status/tracking changes. (optional)
    assignee = "assignee_example" # str | Work assignment: 'me' (your own seat), 'none' (unassigned), 'any' (assigned to someone) or a team member id. (optional)
    client_reference_id = "clientReferenceId_example" # str | Only rows whose listing carries this clientReferenceId of yours (your own item id, set on POST or PATCH /v1/listings). (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # List orders, each with its sale price, fees, SKU and line items.
        api_response = api_instance.list_orders(page=page, limit=limit, status=status, platform=platform, channel=channel, details=details, unlinked=unlinked, order_number=order_number, updated_since=updated_since, assignee=assignee, client_reference_id=client_reference_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->list_orders: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **page** | **int**|  | [optional] if omitted the server will use the default value of 1
 **limit** | **int**|  | [optional] if omitted the server will use the default value of 25
 **status** | **str**|  | [optional]
 **platform** | **str**|  | [optional]
 **channel** | **str**| Only orders sold through this business channel (e.g. wholesale). | [optional]
 **details** | **str**| pending &#x3D; only orders whose sale details (price, buyer) have not loaded yet. | [optional] if omitted the server will use the default value of "pending"
 **unlinked** | **str**| 1 or true &#x3D; only orders whose sale is not linked to any listing (an orphan sale). | [optional]
 **order_number** | **str**| Find an order by the number the buyer quotes: a Crossly order number (NNN-NNNNNNN-NNNNNNN, also accepted without dashes or with a leading #) or a marketplace order id (exact match on platformOrderId). | [optional]
 **updated_since** | **datetime**| Only orders created or changed at or after this time (ISO 8601): poll with the time of your last call to catch new orders and status/tracking changes. | [optional]
 **assignee** | **str**| Work assignment: &#39;me&#39; (your own seat), &#39;none&#39; (unassigned), &#39;any&#39; (assigned to someone) or a team member id. | [optional]
 **client_reference_id** | **str**| Only rows whose listing carries this clientReferenceId of yours (your own item id, set on POST or PATCH /v1/listings). | [optional]

### Return type

**ListOrdersResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_rental_history**
> ListRentalHistoryResponse list_rental_history()

Active rentals and history, filtered by view, status, dates, item or a search.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.rental.list_rental_history_response import ListRentalHistoryResponse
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
    api_instance = orders_api.OrdersApi(api_client)
    view = "active" # str |  (optional)
    status = [
        "status_example",
    ] # [str] |  (optional)
    q = "q_example" # str |  (optional)
    _from = "from_example" # str |  (optional)
    to = "to_example" # str |  (optional)
    platform_listing_id = "platformListingId_example" # str |  (optional)
    limit = 3.14 # float |  (optional)
    offset = 3.14 # float |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Active rentals and history, filtered by view, status, dates, item or a search.
        api_response = api_instance.list_rental_history(view=view, status=status, q=q, _from=_from, to=to, platform_listing_id=platform_listing_id, limit=limit, offset=offset)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->list_rental_history: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **view** | **str**|  | [optional]
 **status** | **[str]**|  | [optional]
 **q** | **str**|  | [optional]
 **_from** | **str**|  | [optional]
 **to** | **str**|  | [optional]
 **platform_listing_id** | **str**|  | [optional]
 **limit** | **float**|  | [optional]
 **offset** | **float**|  | [optional]

### Return type

**ListRentalHistoryResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_rentals**
> ListRentalsResponse list_rentals()

Rentals of your items, with the ship-to and the outbound label.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.rental.list_rentals_response import ListRentalsResponse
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
    api_instance = orders_api.OrdersApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Rentals of your items, with the ship-to and the outbound label.
        api_response = api_instance.list_rentals()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->list_rentals: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListRentalsResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **update_appointment_availability**
> UpdateAppointmentAvailabilityResponse update_appointment_availability()

Replace your weekly appointment hours (a missing or empty day is closed).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.appointment.update_appointment_availability_response import UpdateAppointmentAvailabilityResponse
from crossly.model.common.error import Error
from crossly.model.appointment.update_appointment_availability_request import UpdateAppointmentAvailabilityRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    update_appointment_availability_request = UpdateAppointmentAvailabilityRequest(
        time_zone="time_zone_example",
        weekly=UpdateAppointmentAvailabilityRequestWeekly(
            _1=[
                StartEnd(
                    start="start_example",
                    end="end_example",
                ),
            ],
            _2=[
                StartEnd(
                    start="start_example",
                    end="end_example",
                ),
            ],
            _3=[
                StartEnd(
                    start="start_example",
                    end="end_example",
                ),
            ],
            _4=[
                StartEnd(
                    start="start_example",
                    end="end_example",
                ),
            ],
            _5=[
                StartEnd(
                    start="start_example",
                    end="end_example",
                ),
            ],
            _6=[
                StartEnd(
                    start="start_example",
                    end="end_example",
                ),
            ],
            _7=[
                StartEnd(
                    start="start_example",
                    end="end_example",
                ),
            ],
        ),
        overrides=[
            GetAppointmentAvailabilityResponseDataOverrides(
                date="date_example",
                ranges=[
                    {
                        "key": None,
                    },
                ],
            ),
        ],
    ) # UpdateAppointmentAvailabilityRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Replace your weekly appointment hours (a missing or empty day is closed).
        api_response = api_instance.update_appointment_availability(update_appointment_availability_request=update_appointment_availability_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->update_appointment_availability: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_appointment_availability_request** | **UpdateAppointmentAvailabilityRequest**|  | [optional]

### Return type

**UpdateAppointmentAvailabilityResponse**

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

# **update_appointment_type**
> CreateAppointmentTypeResponse update_appointment_type(id)

Change an appointment type; `active: false` disables it (booked appointments stand).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.appointment.update_appointment_type_request import UpdateAppointmentTypeRequest
from crossly.model.appointment.create_appointment_type_response import CreateAppointmentTypeResponse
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
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 
    update_appointment_type_request = UpdateAppointmentTypeRequest(
        title="title_example",
        description="description_example",
        purpose="other",
        duration_minutes=3.14,
        location=CreateAppointmentTypeRequestLocation(
            kind="phone",
            value="value_example",
        ),
        buffer_before_minutes=3.14,
        buffer_after_minutes=3.14,
        minimum_notice_minutes=3.14,
        max_horizon_days=3.14,
        active=True,
    ) # UpdateAppointmentTypeRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Change an appointment type; `active: false` disables it (booked appointments stand).
        api_response = api_instance.update_appointment_type(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->update_appointment_type: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Change an appointment type; `active: false` disables it (booked appointments stand).
        api_response = api_instance.update_appointment_type(id, update_appointment_type_request=update_appointment_type_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->update_appointment_type: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_appointment_type_request** | **UpdateAppointmentTypeRequest**|  | [optional]

### Return type

**CreateAppointmentTypeResponse**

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

# **update_order**
> UpdateOrderResponse update_order(id, update_order_request)

Update order (status, notes, tracking).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
from crossly.model.order.update_order_request import UpdateOrderRequest
from crossly.model.common.error import Error
from crossly.model.order.update_order_response import UpdateOrderResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 
    update_order_request = UpdateOrderRequest(
        notes="notes_example",
        tracking_number="tracking_number_example",
        carrier="carrier_example",
        status="needs_fulfillment",
        label_cost=3.14,
    ) # UpdateOrderRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Update order (status, notes, tracking).
        api_response = api_instance.update_order(id, update_order_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->update_order: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_order_request** | **UpdateOrderRequest**|  |

### Return type

**UpdateOrderResponse**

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

# **update_order_assignee**
> UpdateOrderAssigneeResponse update_order_assignee()

Assign many orders to a teammate, round robin across several, or unassign them (null).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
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
    api_instance = orders_api.OrdersApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Assign many orders to a teammate, round robin across several, or unassign them (null).
        api_response = api_instance.update_order_assignee()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->update_order_assignee: %s\n" % e)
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

# **update_order_assignee_by_id**
> UpdateOrderAssigneeByIdResponse update_order_assignee_by_id(id)

Assign one order to a teammate, or unassign it (null).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import orders_api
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
    api_instance = orders_api.OrdersApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Assign one order to a teammate, or unassign it (null).
        api_response = api_instance.update_order_assignee_by_id(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling OrdersApi->update_order_assignee_by_id: %s\n" % e)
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

