# crossly_buyer.BuyerCheckoutApi

All URIs are relative to *https://crossly.net/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_buyer_checkout**](BuyerCheckoutApi.md#create_buyer_checkout) | **POST** /v1/buyer/checkout | Buy a listing without being present.
[**get_buyer_checkout_control**](BuyerCheckoutApi.md#get_buyer_checkout_control) | **GET** /v1/buyer/checkout/controls | What this key is allowed to spend.
[**update_buyer_checkout_control**](BuyerCheckoutApi.md#update_buyer_checkout_control) | **PUT** /v1/buyer/checkout/controls | Switch this key on for spending, and set its limits.


# **create_buyer_checkout**
> CreateBuyerCheckoutResponse create_buyer_checkout(create_buyer_checkout_request)

Buy a listing without being present.

An Idempotency-Key header is REQUIRED — this endpoint refuses without one, because a retried request would otherwise buy the item twice and a retry is the most likely thing an automated buyer does. Derive the key from what you are buying and reuse it across retries; a fresh random value per attempt satisfies the check and keeps the bug. The item is QUOTED first and the delivered total is checked against both your maxTotalCents and this key's limits before anything is charged. Pass shippingServiceId to choose the shipping speed (default: the cheapest). On a listing with options (catalog detail `variants`), pass listingVariantId: without one the quote is refused and `details.options` names them. A card that demands 3-D Secure cannot be charged unattended; that answers 402 with `authentication_required` and the purchase must be finished on Crossly. Optional payInCurrency (e.g. \"eur\") charges the card in that currency at the rate quoted in this request, including a 3% conversion charge; the response then carries chargeCurrency + chargeAmountMinor. Limits and maxTotalCents stay in USD cents. Pre-orders cannot be paid in another currency (422 currency_unavailable).

### Example

* Bearer Authentication (BuyerOAuth):

```python
import time
import crossly_buyer
from crossly_buyer.api import buyer_checkout_api
from crossly_buyer.model.checkout.create_buyer_checkout_request import CreateBuyerCheckoutRequest
from crossly_buyer.model.checkout.create_buyer_checkout_response import CreateBuyerCheckoutResponse
from crossly_buyer.model.common.error import Error
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly_buyer.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: BuyerOAuth
configuration = crossly_buyer.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly_buyer.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = buyer_checkout_api.BuyerCheckoutApi(api_client)
    create_buyer_checkout_request = CreateBuyerCheckoutRequest(
        listing_slug="listing_slug_example",
        payment_method_id="payment_method_id_example",
        listing_variant_id="listing_variant_id_example",
        quantity=None,
        authentication="direct",
        protection_plan_id="protection_plan_id_example",
        gift=CreateBuyerCheckoutRequestGift(
            recipient_name="recipient_name_example",
            recipient_email="recipient_email_example",
            message="message_example",
            teaser_at="teaser_at_example",
            sender_name="sender_name_example",
        ),
        ship_to=CreateBuyerCheckoutRequestShipTo(
            name="name_example",
            street1="street1_example",
            city="city_example",
            street2="street2_example",
            state="state_example",
            zip="zip_example",
            country="country_example",
            phone="phone_example",
        ),
        local_pickup=True,
        shipping_service_id="shipping_service_id_example",
        pickup_point=CreateBuyerCheckoutRequestPickupPoint(
            carrier="ups",
            id="id_example",
            name="name_example",
            address=CreateBuyerCheckoutRequestPickupPointAddress(
                line1="line1_example",
                city="city_example",
                state="state_example",
                zip="zip_example",
                country="country_example",
                line2="line2_example",
            ),
            distance_mi=3.14,
            hours="hours_example",
        ),
        max_total_cents=None,
        pay_in_currency="pay_in_currency_example",
    ) # CreateBuyerCheckoutRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Buy a listing without being present.
        api_response = api_instance.create_buyer_checkout(create_buyer_checkout_request)
        pprint(api_response)
    except crossly_buyer.ApiException as e:
        print("Exception when calling BuyerCheckoutApi->create_buyer_checkout: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_buyer_checkout_request** | **CreateBuyerCheckoutRequest**|  |

### Return type

**CreateBuyerCheckoutResponse**

### Authorization

[BuyerOAuth](../README.md#BuyerOAuth)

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

# **get_buyer_checkout_control**
> GetBuyerCheckoutControlResponse get_buyer_checkout_control()

What this key is allowed to spend.

Reports the controls for the key making the call — not for your account. Every key has its own switch and its own limits.

### Example

* Bearer Authentication (BuyerOAuth):

```python
import time
import crossly_buyer
from crossly_buyer.api import buyer_checkout_api
from crossly_buyer.model.checkout.get_buyer_checkout_control_response import GetBuyerCheckoutControlResponse
from crossly_buyer.model.common.error import Error
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly_buyer.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: BuyerOAuth
configuration = crossly_buyer.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly_buyer.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = buyer_checkout_api.BuyerCheckoutApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # What this key is allowed to spend.
        api_response = api_instance.get_buyer_checkout_control()
        pprint(api_response)
    except crossly_buyer.ApiException as e:
        print("Exception when calling BuyerCheckoutApi->get_buyer_checkout_control: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetBuyerCheckoutControlResponse**

### Authorization

[BuyerOAuth](../README.md#BuyerOAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **update_buyer_checkout_control**
> GetBuyerCheckoutControlResponse update_buyer_checkout_control(update_buyer_checkout_control_request)

Switch this key on for spending, and set its limits.

A key can only ever raise or lower ITS OWN limits, and only if the token already carries buyer:checkout:write. Turning it off takes effect immediately.

### Example

* Bearer Authentication (BuyerOAuth):

```python
import time
import crossly_buyer
from crossly_buyer.api import buyer_checkout_api
from crossly_buyer.model.checkout.get_buyer_checkout_control_response import GetBuyerCheckoutControlResponse
from crossly_buyer.model.checkout.update_buyer_checkout_control_request import UpdateBuyerCheckoutControlRequest
from crossly_buyer.model.common.error import Error
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly_buyer.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: BuyerOAuth
configuration = crossly_buyer.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly_buyer.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = buyer_checkout_api.BuyerCheckoutApi(api_client)
    update_buyer_checkout_control_request = UpdateBuyerCheckoutControlRequest(
        enabled=True,
        daily_limit_cents=3.14,
        per_order_limit_cents=3.14,
        max_units_per_listing_per_day=3.14,
    ) # UpdateBuyerCheckoutControlRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Switch this key on for spending, and set its limits.
        api_response = api_instance.update_buyer_checkout_control(update_buyer_checkout_control_request)
        pprint(api_response)
    except crossly_buyer.ApiException as e:
        print("Exception when calling BuyerCheckoutApi->update_buyer_checkout_control: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_buyer_checkout_control_request** | **UpdateBuyerCheckoutControlRequest**|  |

### Return type

**GetBuyerCheckoutControlResponse**

### Authorization

[BuyerOAuth](../README.md#BuyerOAuth)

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

