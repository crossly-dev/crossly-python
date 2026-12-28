# crossly.PartnerApi

All URIs are relative to *https://crossly.net/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_partner_connect_session_cooky**](PartnerApi.md#create_partner_connect_session_cooky) | **POST** /v1/partner/connect-sessions/{id}/cookies | Upload the signed-in session (from the app, with the upload token)
[**create_partner_connect_session_relay**](PartnerApi.md#create_partner_connect_session_relay) | **POST** /v1/partner/connect-sessions/{id}/relay | Renew the relay route (from the app, with the upload token)
[**create_partner_seller**](PartnerApi.md#create_partner_seller) | **POST** /v1/partner/sellers | Create a managed seller (idempotent on externalId)
[**create_partner_seller_connect_session**](PartnerApi.md#create_partner_seller_connect_session) | **POST** /v1/partner/sellers/{id}/connect-sessions | Start connecting a managed seller to a marketplace
[**create_partner_seller_token**](PartnerApi.md#create_partner_seller_token) | **POST** /v1/partner/sellers/{id}/tokens | Mint a 15-minute seller token
[**create_partner_webhook_rotate_secret**](PartnerApi.md#create_partner_webhook_rotate_secret) | **POST** /v1/partner/webhook/rotate-secret | Rotate the webhook signing secret
[**delete_partner_seller**](PartnerApi.md#delete_partner_seller) | **DELETE** /v1/partner/sellers/{id} | Delete a managed seller and its data (GDPR)
[**get_partner_connect_session**](PartnerApi.md#get_partner_connect_session) | **GET** /v1/partner/connect-sessions/{id} | A connect session&#39;s status
[**get_partner_seller**](PartnerApi.md#get_partner_seller) | **GET** /v1/partner/sellers/{id} | A managed seller and its marketplace connections
[**get_partner_usage**](PartnerApi.md#get_partner_usage) | **GET** /v1/partner/usage | Daily usage and month-to-date monthly active sellers
[**get_partner_webhook**](PartnerApi.md#get_partner_webhook) | **GET** /v1/partner/webhook | The partner webhook URL
[**list_partner_sellers**](PartnerApi.md#list_partner_sellers) | **GET** /v1/partner/sellers | List managed sellers
[**update_partner_ai_key**](PartnerApi.md#update_partner_ai_key) | **PUT** /v1/partner/ai-key | Set the partner&#39;s AI key (BYOK)
[**update_partner_seller**](PartnerApi.md#update_partner_seller) | **PATCH** /v1/partner/sellers/{id} | Suspend or resume a managed seller
[**update_partner_webhook**](PartnerApi.md#update_partner_webhook) | **PUT** /v1/partner/webhook | Set the partner webhook URL


# **create_partner_connect_session_cooky**
> CreatePartnerConnectSessionCookyResponse create_partner_connect_session_cooky(id, create_partner_connect_session_cooky_request)

Upload the signed-in session (from the app, with the upload token)

Authorization: Bearer <uploadToken>. Single use. Answers `uploaded`; the connection is verified with one server-side read and the partner hears connection.active or connection.failed.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import partner_api
from crossly.model.partner.create_partner_connect_session_cooky_request import CreatePartnerConnectSessionCookyRequest
from crossly.model.common.error import Error
from crossly.model.partner.create_partner_connect_session_cooky_response import CreatePartnerConnectSessionCookyResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = partner_api.PartnerApi(api_client)
    id = "id_example" # str | 
    create_partner_connect_session_cooky_request = CreatePartnerConnectSessionCookyRequest(
        cookies=[
            CreatePartnerConnectSessionCookyRequestCookies(
                name="name_example",
                value="value_example",
                domain="domain_example",
                path="path_example",
                expires=3.14,
                http_only=True,
                secure=True,
                same_site="Strict",
            ),
        ],
        user_agent="user_agent_example",
        platform_user="platform_user_example",
    ) # CreatePartnerConnectSessionCookyRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Upload the signed-in session (from the app, with the upload token)
        api_response = api_instance.create_partner_connect_session_cooky(id, create_partner_connect_session_cooky_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PartnerApi->create_partner_connect_session_cooky: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_partner_connect_session_cooky_request** | **CreatePartnerConnectSessionCookyRequest**|  |

### Return type

**CreatePartnerConnectSessionCookyResponse**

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

# **create_partner_connect_session_relay**
> CreatePartnerConnectSessionRelayResponse create_partner_connect_session_relay(id)

Renew the relay route (from the app, with the upload token)

Authorization: Bearer <uploadToken>.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import partner_api
from crossly.model.common.error import Error
from crossly.model.partner.create_partner_connect_session_relay_response import CreatePartnerConnectSessionRelayResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = partner_api.PartnerApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Renew the relay route (from the app, with the upload token)
        api_response = api_instance.create_partner_connect_session_relay(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PartnerApi->create_partner_connect_session_relay: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**CreatePartnerConnectSessionRelayResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_partner_seller**
> CreatePartnerSellerResponse create_partner_seller(create_partner_seller_request)

Create a managed seller (idempotent on externalId)

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import partner_api
from crossly.model.common.error import Error
from crossly.model.partner.create_partner_seller_response import CreatePartnerSellerResponse
from crossly.model.partner.create_partner_seller_request import CreatePartnerSellerRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = partner_api.PartnerApi(api_client)
    create_partner_seller_request = CreatePartnerSellerRequest(
        external_id="external_id_example",
        email="B98JL.5iL60'aa'+Ctq9dcsc+2'790gAa7X.5u50ArrlGpCQjkQVRmfnjddwcDM+9fvlxVU94mAsDwtJsoLm-U1QzcAPbMGoFtYYnOi2Uynm6'iBP.DeXK6FerdNFRGYVtmAOl4_Cq1Rl3hC1QiYJ.AOF66DBqQaK8-sLp3g3V8O'5oXadaJrr2kIA7m74_YUSTN'PJy7dgSQzlarQkEaQ6MSI_JXg-j6ljZfgn1bLVkPG+jh'SQfnnB.Lmok3'qyj99FnMcAQc0s9zY+4cKhAX-a4bAbk37VRGGhVIVFbPoXoEqb0EjLwWHMEWw.Y_Z1TcNg0eoeI9Sh++EKMforDc6IjMfFpU-G7-osd5el'_scVo3+3LpdT6v9MWCK.''bQ1llJ+xnhemZK1YEVOdfGqWVRaJTQ5NZjv6Fim73dl95u9bfVK0siac4xO25.mDLWjJ2jQl.x-EM6QTdbq.Kkuy28oC4lk-tnyKSHbk'zevT9KaSOnxfj5h2vQb4v7wk5Sg73h4ND.QoZsM+l5i5i9X2nW0dw7EowTNIWEw8A8emf3X0K2ldM04JZUuA7.9fOZ8xEnRJanu-Ocoq1B6wgBww8.SjSFoe-3JADnYUXiaAascLalMZXWxP+coV2OkuIqL1NwG0Q04bVN7'C3QbrRP7.ARC3fth-O_ATmjWCKOzvZrmHsFgm0BjNZgMZgeBXCs.wU6tvyWzRc3xEuKdFMjyAKR8T_PAefg2k06A939LQ-hCGauKqQO6invEoLeDe'T1Fa.49Eugu8mSRm09hhMc_fyRqSs5qs5m959uapkGM+emZJKhxxu+cSv3lgZI.28ZAPj4072DZ5eFRHoCI21RZpIF0hrunoV1CN7hBG2asQY8si-0no9Lr18sCi4fusnO-Pt8m_.BzmDQ+rY'+dWc7IoIfsO.xrxONEet9y1E0ta1WBnlIeVDDvoQkWfnHqpzl27HSun956NTGpyvcLUvLesddb6ZeMnxTiEdp.QB149xPgTL9jsXt5AS'qrAWtRiUTSPvdeYfIa4D8W9m2zlielNqY46V4GNavSBLiBzZE.'XN4w4vzvhhxxZvZ5DSZk6t+Yolw2zRnvW43JVAgX4uBCBgOEU'-z7IvupQn0Ln6KN8'Rm7grr.yUXM@Awn8zGLfibFlAiPGyvhU8Ye52iQcNh1XhyIjU5N0a56m2ONPCsy2yJE2MQH9Vtj3dWmBLqETJauRy5wUhGt7xNZoWfe9JGrar3Z.FRc4dSsd0RIlQ1YUo31fGOwi1Xfgvhhe4JPG5EYj9qSsH3icZps5aXdx--TYsRRGn8p-Q2t9ufMVk0G3LCRAkC2MHGjL.XDChVzm1sl-Bu5nHUPV3J.4LLtzHgWd203hy3cgItmozD9jSoTmm.HQzmeuMjs4cmyHkc7OcKpa5ZkmXKIhuWWL1.P8JQFInAlUihvIRKWmd74vVNVouUUq7lr13izMpQeXTwCX7eZR4diuBp12rqicd-pO1.GrK6eZP-b1SuInOS2bPzpLsEcD.8JOefS2IKCBgZkZ.aVM5iisCMqqvZJfQbTm0l8TqUvVVYQzBM3pTF3YFunJjn79ryX76dFbUfrQdChCsMXdVXhXKWhK7aKxfLZMGV1t5ZLSwBh.ieSp3g1WqnxFKTMlmqL5kYD0D-QlZnDQWB6CfFrfdWwDlB5yxG2ZsNwUTxPepPDck0MHjx1bWWk.YueuyZwIYJFC-DPXpDz0q9BcSZ.rSO3Fm1Aw-wm4asDrqk8Aqw1gHodBjUGpKTy8xuN4TvW3wydnv61CL6-M.Q5v-Kci4bPbKvnn4ON1zDx0RE5Nx-CnGmqNNhQQuMJYkjplO3Qdqu9Y32Xm.hws1aTVFSrXW-Cc3Zlfh6YwbO-wd61ok6dkgj3fNObedaoZA1F02Pi3.BdBRfK7kZq-foRRQUAGEMz-biz--psyEvzi6C8Y.kwwxrOADQYuRsYgAFe2Oz26sXflDj3ZKPbbJ5LwwjH.MZfj0bJ3cHAnEwK3LXdBrD99XSqFR6aV9uyoVGqoEJe-wvWZmWi2Ihctr-seZcIsU78A-6x6.wNyWuBas5q7-lfce9-8Do101kYW1tCLjm3EPHhKxmyhBJAlX.gQZqOkDB7wcPWkqotc6fQJs52XQKpgtkhgJP2pCWDI.ZtgTZsY7xlN3E7zxLDrXBGblu1s7At6U2M5.UH33HhkJR.ecrz91Mnqr4yUQy3nOCQv4yqYRM8d7UUXqQdz8ORLX7PhYoA5ITVLr1rCs1RdaEl0tG5.LEnpOOAVHva9i7wKGIOmsYkpwPB08qBqbgiKD8h-jhgoAD6oEaEIg9hqdBk87piJu2.LTHWNw1WGbDvKMClEM0pWG7gx2ybjAuT6q1dUr.iN6NPK0brTSwMFavOBDfY.nSWUkJ7XO32vfW9YRgab03cIqVgnG7dDviEQYeYsVp6bNv9XqJoDDSwcwkJvnEdiYdDcV.tRMsgGfQl-tGvdMn.BnxRe7EAipxSvUxD.9hGX0wQGc87DOhmM3dQkRuht7pIqysrRPSNqVg2qV7yPxS6zN1jFxe9RVYcK-Jhhbgms67HfNYbVp9o.g6x-W9PX.BTeltcxjzVBajOnyD0pkOF1WFBnFimcWC6Ggb7ozlleM8QgTjBaA9mfSMCxZLogapWzy373M4zkkTNr-.hdkUMXZbHzFcOhyLEEaimeLa3YKjuAetlS3K.13re5yyNydVmSrcU07T2IefMatN49EwBjoSdfp0qUZT9.pikdceGh-PrN5eZiRnbnxhaAGJdNWy8YuT1nhbdHhnszeIEGYoiOAz3w8t8JeOqPk8.7dt3n9Q18SKzea-IlLBLRzcEhoqVuUCEMQ93-aK7kTUKwGpNFs6oxf4rK2c2cqKr6NdT0mVcCzXpEYgd4j2pfz.shgwjHo70TeTNn-kC1tWGTwvSe04Vuj8uQ5FMrHjWbBFG.9prQcHDQ9XaR45mJyb0kvP09gLqmLT2ZBctrFe4rKz49D8bgU2rmVhxKQwKj2Cvvce.R-a4qXa3zFRMnF0LCTb2XXgfhZnLhogeg-lX38MmIJ9H8XwoZJXltyM.MvaJ2YVjDcbdQ3VQQRHJ.kzsoJEJN7qLewjxfK3R3v.GYDnMtqbnX0dYax2JyQF6TkCgEB.6KhM4sm4rjZsdx7lu4l53pRPPb8XS149u1VRYFMhW1wnOrz.C53Dpcj0YE965xb8tPZiBISh06UNhxOXkofWvDZlXae8vxS3voQDpISEjIe.4NXpuCSEy9-XmRCnV0niE1U4rp1ZPlh3wlN47VgugUYKQDrYL92AwFYYryDXtlnvo.Ypnq9Y0ZwTAz6XEBkT.ztai7aKxwHuzIkrJeJ-oI4Mz-yiFXstaMYYePTr5BYMF4-A7DFKe3ZUZP6eBl2t-dBZc-tJQSmmC0rxlMJoSAg.s79j69O4t11hvcqgP35-N3ip.8rK9GmfL20x7w7TWlGsR-F41zDI6SQArXdgwuFEVb.P3iwlrKz1Fy-xZq53PmNrIC8f06zV7KLtpOwpZ87LSz3cmXgnmwpmvgp6cQ8lS2ooCWYglI2BlSOChtdxX4QGr9.GNlZaptZ1bq1IS8F-5et24cV618sltl94PSjILy7rGGXqmEok4CQbCgX2Eb5cMxm.UamVH-RBGWIxDmXfLHijBoztEsBN4GqfjGeSpNHk3h9IDa95xRFMFxDHBj2rrqs8w91QPWB0nd7O3.l4X08vnrJzHWtg749JwAIxhCyhBLIS77fmRDyeqoBxkGCtoJ1Pg6g7qTn.b40YEgtZkoixHTS0JsvxdJjmSeym.HxZDW.rVmnLJPNtEapDegXXh.BBtHZZx1Io3fpdQyf7bdyxW76itcs5CPi3.rP3jLvWanxz31GuOQ9oyO.JZYnxYW9OpKjpZsy0izNnoT94YUxr5wPKY8FHupxUbB.p0d.HmyODEaOnp2cmNv2d5wPdeXjf35jkyFh0eVgDMzd6uS6A2e2F90GCWH8fHsG6C7SyFmW01iTzRExmVbvLssEqkyOt6FeqjY3IQYS.6kC2vqn65EvBFl.DsJEVie8.NkI8UbWP54t8D6zffkKAmVEg6chDkQK-YCp3SRXvFM.zlEFFRAExVPmE2VLCrvO7THhyzNxNT-llRVGEVj-e6rTRaasTc-DIA8yGvEJbibyNtX8hxhAO88LGxEAFvPmTuqMIQAngnHtC.J-YKxJKaokiWFS.bMsn9p7C840-yAWJ.CSjuO1RF0kiFh1YkSgrBLtlP7wEmWV1QA6wD7tgmuTe5ZKQEQZIvgjSoxL.nOu2Tt-wIMnzMa3c-gG5pCHwj678q9-xjo4rk93CS7AXvMNC-Dk4L-t6QIJaWxeOWIsX0HRxVdMoVPL.Rk6Pmmyp87e4dah5wADlFl0mcS43QlNOup8zLROvAWp.bvco35H9ETeWcc7Y4tvGptHAFWaC7nSP-Fv50IT6Nqcuw3o7bGJFAxDmj.qR-rlInxKc3EWfJNqE1K4apn48yZsSVG3J-AF4D.XuVl3-gzCoPa6NH8uYAYnFhjOMxcVlFx769xLyCkvcyrX4XwUaFjjcAJOxFj6JvDku71n9hXalEOJUWu8S9tkVHM3wE8eW1.N0aMA7XCZsrbApBluVWWTKwxKWEUwUrLfBJVq9sI8MnreF75dEOr3NCKVv-E5lBDGA5-p3oSewsqlFb7WkpQyYJRS6r.OZE18LeVfVFWhdB8C1WJq6C.tQ0myIE0STBltecm3cFEBDaqDFeljIT-AeHDpWw5FgLvdxGYfrUUb6Cj6W6pMm2GSXl8G8cW.U1lxEygBELNuh9RGIq7LzcwfB9GzFCGJe1mjIH45xQgdAr9jQGpEHYx9mMJN7TkBamhuYMhQ8R64h4FaBOkUmKybBxAfSWORfGs.1Jjx4J.y3HSk9c1IeaGR14S6kQ0NCUxxjJQqnClDrZ8PB4DxS4g1scIsHqkJeb3SteHfjC.G3KxCS-kNkIadwz1SdeziSpCvW92Y8PJrz7TkiEamqvf.YEjEEHykOfZOOcAcIiZEJyaxIzCfnwrFFs",
        name="name_example",
        country="country_example",
    ) # CreatePartnerSellerRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Create a managed seller (idempotent on externalId)
        api_response = api_instance.create_partner_seller(create_partner_seller_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PartnerApi->create_partner_seller: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_partner_seller_request** | **CreatePartnerSellerRequest**|  |

### Return type

**CreatePartnerSellerResponse**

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

# **create_partner_seller_connect_session**
> GetPartnerConnectSessionResponse create_partner_seller_connect_session(id, create_partner_seller_connect_session_request)

Start connecting a managed seller to a marketplace

Cookie marketplaces: a login page, logged-in matchers and a 15-minute relay route (the app must route the login through it; there is no direct path). OAuth marketplaces: an authorizeUrl. Hand the session to the app; its uploadToken is shown once.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import partner_api
from crossly.model.partner.create_partner_seller_connect_session_request import CreatePartnerSellerConnectSessionRequest
from crossly.model.partner.get_partner_connect_session_response import GetPartnerConnectSessionResponse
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
    api_instance = partner_api.PartnerApi(api_client)
    id = "id_example" # str | 
    create_partner_seller_connect_session_request = CreatePartnerSellerConnectSessionRequest(
        platform="platform_example",
        account_id="ffffffff-ffff-ffff-ffff-ffffffffffff",
        new_account=True,
    ) # CreatePartnerSellerConnectSessionRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Start connecting a managed seller to a marketplace
        api_response = api_instance.create_partner_seller_connect_session(id, create_partner_seller_connect_session_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PartnerApi->create_partner_seller_connect_session: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_partner_seller_connect_session_request** | **CreatePartnerSellerConnectSessionRequest**|  |

### Return type

**GetPartnerConnectSessionResponse**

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

# **create_partner_seller_token**
> CreatePartnerSellerTokenResponse create_partner_seller_token(id, create_partner_seller_token_request)

Mint a 15-minute seller token

Use it as the Bearer on the /v1 seller API (and in a white-label extension) to act as this seller.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import partner_api
from crossly.model.partner.create_partner_seller_token_request import CreatePartnerSellerTokenRequest
from crossly.model.common.error import Error
from crossly.model.partner.create_partner_seller_token_response import CreatePartnerSellerTokenResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = partner_api.PartnerApi(api_client)
    id = "id_example" # str | 
    create_partner_seller_token_request = CreatePartnerSellerTokenRequest(
        scopes=[
            "scopes_example",
        ],
    ) # CreatePartnerSellerTokenRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Mint a 15-minute seller token
        api_response = api_instance.create_partner_seller_token(id, create_partner_seller_token_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PartnerApi->create_partner_seller_token: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_partner_seller_token_request** | **CreatePartnerSellerTokenRequest**|  |

### Return type

**CreatePartnerSellerTokenResponse**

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

# **create_partner_webhook_rotate_secret**
> CreatePartnerWebhookRotateSecretResponse create_partner_webhook_rotate_secret()

Rotate the webhook signing secret

The new secret is returned once; the old one stops at once.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import partner_api
from crossly.model.common.error import Error
from crossly.model.partner.create_partner_webhook_rotate_secret_response import CreatePartnerWebhookRotateSecretResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = partner_api.PartnerApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Rotate the webhook signing secret
        api_response = api_instance.create_partner_webhook_rotate_secret()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PartnerApi->create_partner_webhook_rotate_secret: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**CreatePartnerWebhookRotateSecretResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **delete_partner_seller**
> DeleteStoryResponse delete_partner_seller(id)

Delete a managed seller and its data (GDPR)

Releases every proxy the seller holds, sends seller.deleted, then erases the account. Irreversible.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import partner_api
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
    api_instance = partner_api.PartnerApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Delete a managed seller and its data (GDPR)
        api_response = api_instance.delete_partner_seller(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PartnerApi->delete_partner_seller: %s\n" % e)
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

# **get_partner_connect_session**
> GetPartnerConnectSessionResponse get_partner_connect_session(id)

A connect session's status

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import partner_api
from crossly.model.partner.get_partner_connect_session_response import GetPartnerConnectSessionResponse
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
    api_instance = partner_api.PartnerApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # A connect session's status
        api_response = api_instance.get_partner_connect_session(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PartnerApi->get_partner_connect_session: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetPartnerConnectSessionResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_partner_seller**
> GetPartnerSellerResponse get_partner_seller(id)

A managed seller and its marketplace connections

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import partner_api
from crossly.model.common.error import Error
from crossly.model.partner.get_partner_seller_response import GetPartnerSellerResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = partner_api.PartnerApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # A managed seller and its marketplace connections
        api_response = api_instance.get_partner_seller(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PartnerApi->get_partner_seller: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetPartnerSellerResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_partner_usage**
> GetPartnerUsageResponse get_partner_usage()

Daily usage and month-to-date monthly active sellers

from/to: UTC days; default this month.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import partner_api
from crossly.model.partner.get_partner_usage_response import GetPartnerUsageResponse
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
    api_instance = partner_api.PartnerApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Daily usage and month-to-date monthly active sellers
        api_response = api_instance.get_partner_usage()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PartnerApi->get_partner_usage: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetPartnerUsageResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_partner_webhook**
> GetPartnerWebhookResponse get_partner_webhook()

The partner webhook URL

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import partner_api
from crossly.model.partner.get_partner_webhook_response import GetPartnerWebhookResponse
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
    api_instance = partner_api.PartnerApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # The partner webhook URL
        api_response = api_instance.get_partner_webhook()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PartnerApi->get_partner_webhook: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetPartnerWebhookResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_partner_sellers**
> ListPartnerSellersResponse list_partner_sellers()

List managed sellers

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import partner_api
from crossly.model.partner.list_partner_sellers_response import ListPartnerSellersResponse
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
    api_instance = partner_api.PartnerApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # List managed sellers
        api_response = api_instance.list_partner_sellers()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PartnerApi->list_partner_sellers: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListPartnerSellersResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **update_partner_ai_key**
> UpdatePartnerAiKeyResponse update_partner_ai_key(update_partner_ai_key_request)

Set the partner's AI key (BYOK)

Used for every managed seller with no AI key of its own. Stored encrypted; never returned.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import partner_api
from crossly.model.partner.update_partner_ai_key_response import UpdatePartnerAiKeyResponse
from crossly.model.partner.update_partner_ai_key_request import UpdatePartnerAiKeyRequest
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
    api_instance = partner_api.PartnerApi(api_client)
    update_partner_ai_key_request = UpdatePartnerAiKeyRequest(
        provider="provider_example",
        api_key="api_key_example",
    ) # UpdatePartnerAiKeyRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Set the partner's AI key (BYOK)
        api_response = api_instance.update_partner_ai_key(update_partner_ai_key_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PartnerApi->update_partner_ai_key: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_partner_ai_key_request** | **UpdatePartnerAiKeyRequest**|  |

### Return type

**UpdatePartnerAiKeyResponse**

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

# **update_partner_seller**
> CreatePartnerSellerResponse update_partner_seller(id, update_partner_seller_request)

Suspend or resume a managed seller

A suspended seller's tokens answer 401 seller_suspended.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import partner_api
from crossly.model.partner.update_partner_seller_request import UpdatePartnerSellerRequest
from crossly.model.common.error import Error
from crossly.model.partner.create_partner_seller_response import CreatePartnerSellerResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = partner_api.PartnerApi(api_client)
    id = "id_example" # str | 
    update_partner_seller_request = UpdatePartnerSellerRequest(
        suspended=True,
    ) # UpdatePartnerSellerRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Suspend or resume a managed seller
        api_response = api_instance.update_partner_seller(id, update_partner_seller_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PartnerApi->update_partner_seller: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_partner_seller_request** | **UpdatePartnerSellerRequest**|  |

### Return type

**CreatePartnerSellerResponse**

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

# **update_partner_webhook**
> UpdatePartnerWebhookResponse update_partner_webhook(update_partner_webhook_request)

Set the partner webhook URL

Events are POSTed signed with Crossly-Signature: t=<unix>,v1=<hex HMAC-SHA256(secret, \"<t>.<body>\")>. The first URL set also returns the signing secret, once.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import partner_api
from crossly.model.common.error import Error
from crossly.model.partner.update_partner_webhook_request import UpdatePartnerWebhookRequest
from crossly.model.partner.update_partner_webhook_response import UpdatePartnerWebhookResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = partner_api.PartnerApi(api_client)
    update_partner_webhook_request = UpdatePartnerWebhookRequest(
        url="url_example",
    ) # UpdatePartnerWebhookRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Set the partner webhook URL
        api_response = api_instance.update_partner_webhook(update_partner_webhook_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PartnerApi->update_partner_webhook: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_partner_webhook_request** | **UpdatePartnerWebhookRequest**|  |

### Return type

**UpdatePartnerWebhookResponse**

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

