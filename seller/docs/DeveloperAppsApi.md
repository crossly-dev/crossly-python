# crossly.DeveloperAppsApi

All URIs are relative to *https://crossly.net/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_developer_app**](DeveloperAppsApi.md#create_developer_app) | **POST** /v1/developer/apps | Register an OAuth app for one of your stores (storefrontId; default: the store in X-Storefront-Id, else your default store). The store is paid what the app earns. clientSecret is returned ONCE.
[**create_developer_app_certification_submit**](DeveloperAppsApi.md#create_developer_app_certification_submit) | **POST** /v1/developer/apps/{appId}/certification/submit | Send the application to Crossly review. Needs a passing conformance run on this client version and report-menu evidence.
[**create_developer_app_certification_withdraw**](DeveloperAppsApi.md#create_developer_app_certification_withdraw) | **POST** /v1/developer/apps/{appId}/certification/withdraw | Take the application out of review to edit it.
[**create_developer_app_client_version**](DeveloperAppsApi.md#create_developer_app_client_version) | **POST** /v1/developer/apps/{appId}/client-versions | Register a new release of your certified client and start its conformance run. A pass on the same major version carries the certification automatically; a new major version goes to Crossly review; a failure keeps your previous certified version.
[**create_developer_app_client_version_run**](DeveloperAppsApi.md#create_developer_app_client_version_run) | **POST** /v1/developer/apps/{appId}/client-versions/{versionId}/run | Start a new conformance run for a release whose run failed, expired or was aborted.
[**create_developer_app_conformance_run**](DeveloperAppsApi.md#create_developer_app_conformance_run) | **POST** /v1/developer/apps/{appId}/conformance-runs | Start a conformance run: a test experience only your app, signed in as you, can join. Join it with POST /v1/worlds/experiences/{experienceId}/join and follow the instruction.
[**create_developer_app_conformance_run_abort**](DeveloperAppsApi.md#create_developer_app_conformance_run_abort) | **POST** /v1/developer/apps/{appId}/conformance-runs/{runId}/abort | Abort an open run.
[**create_developer_app_verification_check_domain**](DeveloperAppsApi.md#create_developer_app_verification_check_domain) | **POST** /v1/developer/apps/{appId}/verification/check-domain | Look up the DNS TXT record crossly-app-verification&#x3D;&lt;token&gt; on your domain (or _crossly.&lt;domain&gt;) now.
[**create_developer_app_verification_submit**](DeveloperAppsApi.md#create_developer_app_verification_submit) | **POST** /v1/developer/apps/{appId}/verification/submit | Send the verification to Crossly review (each scope is decided separately).
[**create_developer_app_verification_withdraw**](DeveloperAppsApi.md#create_developer_app_verification_withdraw) | **POST** /v1/developer/apps/{appId}/verification/withdraw | Take the verification out of review to edit it.
[**get_developer_app**](DeveloperAppsApi.md#get_developer_app) | **GET** /v1/developer/apps/{appId} | One of your OAuth apps, with the store that owns it.
[**get_developer_app_certification**](DeveloperAppsApi.md#get_developer_app_certification) | **GET** /v1/developer/apps/{appId}/certification | The Crossly Carnival client certification application (null until you create it): status, client, evidence, the passing run and what still blocks submission.
[**get_developer_app_client_version**](DeveloperAppsApi.md#get_developer_app_client_version) | **GET** /v1/developer/apps/{appId}/client-versions/{versionId} | One client release and its re-certification.
[**get_developer_app_conformance_run**](DeveloperAppsApi.md#get_developer_app_conformance_run) | **GET** /v1/developer/apps/{appId}/conformance-runs/{runId} | A run&#39;s step, instruction and every check with its verdict.
[**get_developer_app_health**](DeveloperAppsApi.md#get_developer_app_health) | **GET** /v1/developer/apps/{appId}/health | Your app&#39;s API health: write-request counts by status class (24 h, 7 d) across every seller using it, top error codes with advice, a retry-storm flag, the last 50 failed requests (message and correlation id only on requests made with your own account), and from Atlas: how many people authorized the app and with which scopes (counts, never who) and the token endpoint&#39;s OAuth errors by code (e.g. invalid_grant) with the latest one.
[**get_developer_app_profile**](DeveloperAppsApi.md#get_developer_app_profile) | **GET** /v1/developer/apps/{appId}/profile | Your app&#39;s public directory profile: every editable field, the listing status, what still needs review, and &#x60;preview&#x60; — the profile exactly as /seller-apps or /buyer-apps will show it.
[**get_developer_app_review**](DeveloperAppsApi.md#get_developer_app_review) | **GET** /v1/developer/apps/{appId}/review | Your app&#39;s Crossly Carnival client certification, verification and review history in one read.
[**get_developer_app_verification**](DeveloperAppsApi.md#get_developer_app_verification) | **GET** /v1/developer/apps/{appId}/verification | The app verification for worlds:publish / worlds:monetize (null until created): domain proof, policies, justifications and per-scope decisions.
[**list_developer_app_client_versions**](DeveloperAppsApi.md#list_developer_app_client_versions) | **GET** /v1/developer/apps/{appId}/client-versions | Releases of your certified client, newest first: the re-certification status (awaiting_run, running, carried, ops_review, approved, rejected, failed, superseded), the rule that decided it and its checks.
[**list_developer_app_conformance_runs**](DeveloperAppsApi.md#list_developer_app_conformance_runs) | **GET** /v1/developer/apps/{appId}/conformance-runs | Your app&#39;s conformance runs, newest first.
[**list_developer_apps**](DeveloperAppsApi.md#list_developer_apps) | **GET** /v1/developer/apps | Your stores&#39; OAuth apps (and any of yours still waiting for a store): filter by storefrontId, status or q; page with page + pageSize. meta.stores lists the stores you may register apps for.
[**update_developer_app**](DeveloperAppsApi.md#update_developer_app) | **PATCH** /v1/developer/apps/{appId} | Edit an app&#39;s name, redirect URIs, scopes and revenue share. Existing installs keep the terms they agreed to.
[**update_developer_app_certification**](DeveloperAppsApi.md#update_developer_app_certification) | **PUT** /v1/developer/apps/{appId}/certification | Create or edit the application: client name, platform, version, build and source URLs, description and evidence (report menu, chat, Policy UI). Changing the client clears the passing run.
[**update_developer_app_listing**](DeveloperAppsApi.md#update_developer_app_listing) | **PUT** /v1/developer/apps/{appId}/listing | Turn \&quot;Listed publicly\&quot; on or off. On: an app Crossly approved whose name, scopes and audience are unchanged is listed at once; anything else goes to review (pending_review). Off: unlisted immediately.
[**update_developer_app_profile**](DeveloperAppsApi.md#update_developer_app_profile) | **PATCH** /v1/developer/apps/{appId}/profile | Edit your app&#39;s directory profile: name, developerName (\&quot;Built by\&quot; on the consent screen, 1–80 chars, null &#x3D; your store name; a name passing as Crossly is refused), slug, tagline, description, longDescription (markdown), category, audience (auto|seller|buyer|both), logoUrl, bannerUrl (4:1, 1600×400), screenshots (≤6), demoVideoUrl, homepageUrl, installUrl, support/privacy/terms links, docsLinks [{label,url}] and pricingNote. Absent keys are kept, null clears. Images not on Crossly&#39;s CDN are copied onto it. Renaming a listed app, or changing its developerName or audience, sends it back to review.
[**update_developer_app_store**](DeveloperAppsApi.md#update_developer_app_store) | **PUT** /v1/developer/apps/{appId}/store | Choose (or change) the store that owns an app: a store of the same business. Its unpaid earnings move with it; client id, secret, installs and webhooks don&#39;t change.
[**update_developer_app_verification**](DeveloperAppsApi.md#update_developer_app_verification) | **PUT** /v1/developer/apps/{appId}/verification | Create or edit the verification: domain, requested scopes with a justification each, privacy policy, terms, support email, demo.


# **create_developer_app**
> CreateDeveloperAppResponse create_developer_app(create_developer_app_request)

Register an OAuth app for one of your stores (storefrontId; default: the store in X-Storefront-Id, else your default store). The store is paid what the app earns. clientSecret is returned ONCE.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import developer_apps_api
from crossly.model.developer.create_developer_app_response import CreateDeveloperAppResponse
from crossly.model.common.error import Error
from crossly.model.developer.create_developer_app_request import CreateDeveloperAppRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = developer_apps_api.DeveloperAppsApi(api_client)
    create_developer_app_request = CreateDeveloperAppRequest(
        name="name_example",
        description="description_example",
        homepage_url="homepage_url_example",
        logo_url="logo_url_example",
        redirect_uris=[
            "redirect_uris_example",
        ],
        scopes=[
            "scopes_example",
        ],
        is_public=False,
        tagline="tagline_example",
        category="category_example",
        screenshots=[
            "screenshots_example",
        ],
        support_email="B98JL.5iL60'aa'+Ctq9dcsc+2'790gAa7X.5u50ArrlGpCQjkQVRmfnjddwcDM+9fvlxVU94mAsDwtJsoLm-U1QzcAPbMGoFtYYnOi2Uynm6'iBP.DeXK6FerdNFRGYVtmAOl4_Cq1Rl3hC1QiYJ.AOF66DBqQaK8-sLp3g3V8O'5oXadaJrr2kIA7m74_YUSTN'PJy7dgSQzlarQkEaQ6MSI_JXg-j6ljZfgn1bLVkPG+jh'SQfnnB.Lmok3'qyj99FnMcAQc0s9zY+4cKhAX-a4bAbk37VRGGhVIVFbPoXoEqb0EjLwWHMEWw.Y_Z1TcNg0eoeI9Sh++EKMforDc6IjMfFpU-G7-osd5el'_scVo3+3LpdT6v9MWCK.''bQ1llJ+xnhemZK1YEVOdfGqWVRaJTQ5NZjv6Fim73dl95u9bfVK0siac4xO25.mDLWjJ2jQl.x-EM6QTdbq.Kkuy28oC4lk-tnyKSHbk'zevT9KaSOnxfj5h2vQb4v7wk5Sg73h4ND.QoZsM+l5i5i9X2nW0dw7EowTNIWEw8A8emf3X0K2ldM04JZUuA7.9fOZ8xEnRJanu-Ocoq1B6wgBww8.SjSFoe-3JADnYUXiaAascLalMZXWxP+coV2OkuIqL1NwG0Q04bVN7'C3QbrRP7.ARC3fth-O_ATmjWCKOzvZrmHsFgm0BjNZgMZgeBXCs.wU6tvyWzRc3xEuKdFMjyAKR8T_PAefg2k06A939LQ-hCGauKqQO6invEoLeDe'T1Fa.49Eugu8mSRm09hhMc_fyRqSs5qs5m959uapkGM+emZJKhxxu+cSv3lgZI.28ZAPj4072DZ5eFRHoCI21RZpIF0hrunoV1CN7hBG2asQY8si-0no9Lr18sCi4fusnO-Pt8m_.BzmDQ+rY'+dWc7IoIfsO.xrxONEet9y1E0ta1WBnlIeVDDvoQkWfnHqpzl27HSun956NTGpyvcLUvLesddb6ZeMnxTiEdp.QB149xPgTL9jsXt5AS'qrAWtRiUTSPvdeYfIa4D8W9m2zlielNqY46V4GNavSBLiBzZE.'XN4w4vzvhhxxZvZ5DSZk6t+Yolw2zRnvW43JVAgX4uBCBgOEU'-z7IvupQn0Ln6KN8'Rm7grr.yUXM@Awn8zGLfibFlAiPGyvhU8Ye52iQcNh1XhyIjU5N0a56m2ONPCsy2yJE2MQH9Vtj3dWmBLqETJauRy5wUhGt7xNZoWfe9JGrar3Z.FRc4dSsd0RIlQ1YUo31fGOwi1Xfgvhhe4JPG5EYj9qSsH3icZps5aXdx--TYsRRGn8p-Q2t9ufMVk0G3LCRAkC2MHGjL.XDChVzm1sl-Bu5nHUPV3J.4LLtzHgWd203hy3cgItmozD9jSoTmm.HQzmeuMjs4cmyHkc7OcKpa5ZkmXKIhuWWL1.P8JQFInAlUihvIRKWmd74vVNVouUUq7lr13izMpQeXTwCX7eZR4diuBp12rqicd-pO1.GrK6eZP-b1SuInOS2bPzpLsEcD.8JOefS2IKCBgZkZ.aVM5iisCMqqvZJfQbTm0l8TqUvVVYQzBM3pTF3YFunJjn79ryX76dFbUfrQdChCsMXdVXhXKWhK7aKxfLZMGV1t5ZLSwBh.ieSp3g1WqnxFKTMlmqL5kYD0D-QlZnDQWB6CfFrfdWwDlB5yxG2ZsNwUTxPepPDck0MHjx1bWWk.YueuyZwIYJFC-DPXpDz0q9BcSZ.rSO3Fm1Aw-wm4asDrqk8Aqw1gHodBjUGpKTy8xuN4TvW3wydnv61CL6-M.Q5v-Kci4bPbKvnn4ON1zDx0RE5Nx-CnGmqNNhQQuMJYkjplO3Qdqu9Y32Xm.hws1aTVFSrXW-Cc3Zlfh6YwbO-wd61ok6dkgj3fNObedaoZA1F02Pi3.BdBRfK7kZq-foRRQUAGEMz-biz--psyEvzi6C8Y.kwwxrOADQYuRsYgAFe2Oz26sXflDj3ZKPbbJ5LwwjH.MZfj0bJ3cHAnEwK3LXdBrD99XSqFR6aV9uyoVGqoEJe-wvWZmWi2Ihctr-seZcIsU78A-6x6.wNyWuBas5q7-lfce9-8Do101kYW1tCLjm3EPHhKxmyhBJAlX.gQZqOkDB7wcPWkqotc6fQJs52XQKpgtkhgJP2pCWDI.ZtgTZsY7xlN3E7zxLDrXBGblu1s7At6U2M5.UH33HhkJR.ecrz91Mnqr4yUQy3nOCQv4yqYRM8d7UUXqQdz8ORLX7PhYoA5ITVLr1rCs1RdaEl0tG5.LEnpOOAVHva9i7wKGIOmsYkpwPB08qBqbgiKD8h-jhgoAD6oEaEIg9hqdBk87piJu2.LTHWNw1WGbDvKMClEM0pWG7gx2ybjAuT6q1dUr.iN6NPK0brTSwMFavOBDfY.nSWUkJ7XO32vfW9YRgab03cIqVgnG7dDviEQYeYsVp6bNv9XqJoDDSwcwkJvnEdiYdDcV.tRMsgGfQl-tGvdMn.BnxRe7EAipxSvUxD.9hGX0wQGc87DOhmM3dQkRuht7pIqysrRPSNqVg2qV7yPxS6zN1jFxe9RVYcK-Jhhbgms67HfNYbVp9o.g6x-W9PX.BTeltcxjzVBajOnyD0pkOF1WFBnFimcWC6Ggb7ozlleM8QgTjBaA9mfSMCxZLogapWzy373M4zkkTNr-.hdkUMXZbHzFcOhyLEEaimeLa3YKjuAetlS3K.13re5yyNydVmSrcU07T2IefMatN49EwBjoSdfp0qUZT9.pikdceGh-PrN5eZiRnbnxhaAGJdNWy8YuT1nhbdHhnszeIEGYoiOAz3w8t8JeOqPk8.7dt3n9Q18SKzea-IlLBLRzcEhoqVuUCEMQ93-aK7kTUKwGpNFs6oxf4rK2c2cqKr6NdT0mVcCzXpEYgd4j2pfz.shgwjHo70TeTNn-kC1tWGTwvSe04Vuj8uQ5FMrHjWbBFG.9prQcHDQ9XaR45mJyb0kvP09gLqmLT2ZBctrFe4rKz49D8bgU2rmVhxKQwKj2Cvvce.R-a4qXa3zFRMnF0LCTb2XXgfhZnLhogeg-lX38MmIJ9H8XwoZJXltyM.MvaJ2YVjDcbdQ3VQQRHJ.kzsoJEJN7qLewjxfK3R3v.GYDnMtqbnX0dYax2JyQF6TkCgEB.6KhM4sm4rjZsdx7lu4l53pRPPb8XS149u1VRYFMhW1wnOrz.C53Dpcj0YE965xb8tPZiBISh06UNhxOXkofWvDZlXae8vxS3voQDpISEjIe.4NXpuCSEy9-XmRCnV0niE1U4rp1ZPlh3wlN47VgugUYKQDrYL92AwFYYryDXtlnvo.Ypnq9Y0ZwTAz6XEBkT.ztai7aKxwHuzIkrJeJ-oI4Mz-yiFXstaMYYePTr5BYMF4-A7DFKe3ZUZP6eBl2t-dBZc-tJQSmmC0rxlMJoSAg.s79j69O4t11hvcqgP35-N3ip.8rK9GmfL20x7w7TWlGsR-F41zDI6SQArXdgwuFEVb.P3iwlrKz1Fy-xZq53PmNrIC8f06zV7KLtpOwpZ87LSz3cmXgnmwpmvgp6cQ8lS2ooCWYglI2BlSOChtdxX4QGr9.GNlZaptZ1bq1IS8F-5et24cV618sltl94PSjILy7rGGXqmEok4CQbCgX2Eb5cMxm.UamVH-RBGWIxDmXfLHijBoztEsBN4GqfjGeSpNHk3h9IDa95xRFMFxDHBj2rrqs8w91QPWB0nd7O3.l4X08vnrJzHWtg749JwAIxhCyhBLIS77fmRDyeqoBxkGCtoJ1Pg6g7qTn.b40YEgtZkoixHTS0JsvxdJjmSeym.HxZDW.rVmnLJPNtEapDegXXh.BBtHZZx1Io3fpdQyf7bdyxW76itcs5CPi3.rP3jLvWanxz31GuOQ9oyO.JZYnxYW9OpKjpZsy0izNnoT94YUxr5wPKY8FHupxUbB.p0d.HmyODEaOnp2cmNv2d5wPdeXjf35jkyFh0eVgDMzd6uS6A2e2F90GCWH8fHsG6C7SyFmW01iTzRExmVbvLssEqkyOt6FeqjY3IQYS.6kC2vqn65EvBFl.DsJEVie8.NkI8UbWP54t8D6zffkKAmVEg6chDkQK-YCp3SRXvFM.zlEFFRAExVPmE2VLCrvO7THhyzNxNT-llRVGEVj-e6rTRaasTc-DIA8yGvEJbibyNtX8hxhAO88LGxEAFvPmTuqMIQAngnHtC.J-YKxJKaokiWFS.bMsn9p7C840-yAWJ.CSjuO1RF0kiFh1YkSgrBLtlP7wEmWV1QA6wD7tgmuTe5ZKQEQZIvgjSoxL.nOu2Tt-wIMnzMa3c-gG5pCHwj678q9-xjo4rk93CS7AXvMNC-Dk4L-t6QIJaWxeOWIsX0HRxVdMoVPL.Rk6Pmmyp87e4dah5wADlFl0mcS43QlNOup8zLROvAWp.bvco35H9ETeWcc7Y4tvGptHAFWaC7nSP-Fv50IT6Nqcuw3o7bGJFAxDmj.qR-rlInxKc3EWfJNqE1K4apn48yZsSVG3J-AF4D.XuVl3-gzCoPa6NH8uYAYnFhjOMxcVlFx769xLyCkvcyrX4XwUaFjjcAJOxFj6JvDku71n9hXalEOJUWu8S9tkVHM3wE8eW1.N0aMA7XCZsrbApBluVWWTKwxKWEUwUrLfBJVq9sI8MnreF75dEOr3NCKVv-E5lBDGA5-p3oSewsqlFb7WkpQyYJRS6r.OZE18LeVfVFWhdB8C1WJq6C.tQ0myIE0STBltecm3cFEBDaqDFeljIT-AeHDpWw5FgLvdxGYfrUUb6Cj6W6pMm2GSXl8G8cW.U1lxEygBELNuh9RGIq7LzcwfB9GzFCGJe1mjIH45xQgdAr9jQGpEHYx9mMJN7TkBamhuYMhQ8R64h4FaBOkUmKybBxAfSWORfGs.1Jjx4J.y3HSk9c1IeaGR14S6kQ0NCUxxjJQqnClDrZ8PB4DxS4g1scIsHqkJeb3SteHfjC.G3KxCS-kNkIadwz1SdeziSpCvW92Y8PJrz7TkiEamqvf.YEjEEHykOfZOOcAcIiZEJyaxIzCfnwrFFs",
        support_url="support_url_example",
        privacy_url="privacy_url_example",
        terms_url="terms_url_example",
        monetization="free",
        rev_share_bps=0,
        rev_share_cap_cents=0,
        rev_share_min_order_cents=0,
        payout_method="external",
        storefront_id="ffffffff-ffff-ffff-ffff-ffffffffffff",
    ) # CreateDeveloperAppRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Register an OAuth app for one of your stores (storefrontId; default: the store in X-Storefront-Id, else your default store). The store is paid what the app earns. clientSecret is returned ONCE.
        api_response = api_instance.create_developer_app(create_developer_app_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DeveloperAppsApi->create_developer_app: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_developer_app_request** | **CreateDeveloperAppRequest**|  |

### Return type

**CreateDeveloperAppResponse**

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

# **create_developer_app_certification_submit**
> DeveloperAppCertificationResponse create_developer_app_certification_submit(app_id)

Send the application to Crossly review. Needs a passing conformance run on this client version and report-menu evidence.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import developer_apps_api
from crossly.model.common.error import Error
from crossly.model.common.developer_app_certification_response import DeveloperAppCertificationResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = developer_apps_api.DeveloperAppsApi(api_client)
    app_id = "appId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Send the application to Crossly review. Needs a passing conformance run on this client version and report-menu evidence.
        api_response = api_instance.create_developer_app_certification_submit(app_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DeveloperAppsApi->create_developer_app_certification_submit: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**|  |

### Return type

**DeveloperAppCertificationResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_developer_app_certification_withdraw**
> DeveloperAppCertificationResponse create_developer_app_certification_withdraw(app_id)

Take the application out of review to edit it.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import developer_apps_api
from crossly.model.common.error import Error
from crossly.model.common.developer_app_certification_response import DeveloperAppCertificationResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = developer_apps_api.DeveloperAppsApi(api_client)
    app_id = "appId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Take the application out of review to edit it.
        api_response = api_instance.create_developer_app_certification_withdraw(app_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DeveloperAppsApi->create_developer_app_certification_withdraw: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**|  |

### Return type

**DeveloperAppCertificationResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_developer_app_client_version**
> CreateDeveloperAppClientVersionResponse create_developer_app_client_version(app_id)

Register a new release of your certified client and start its conformance run. A pass on the same major version carries the certification automatically; a new major version goes to Crossly review; a failure keeps your previous certified version.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import developer_apps_api
from crossly.model.developer.create_developer_app_client_version_response import CreateDeveloperAppClientVersionResponse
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
    api_instance = developer_apps_api.DeveloperAppsApi(api_client)
    app_id = "appId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Register a new release of your certified client and start its conformance run. A pass on the same major version carries the certification automatically; a new major version goes to Crossly review; a failure keeps your previous certified version.
        api_response = api_instance.create_developer_app_client_version(app_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DeveloperAppsApi->create_developer_app_client_version: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**|  |

### Return type

**CreateDeveloperAppClientVersionResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_developer_app_client_version_run**
> CreateDeveloperAppClientVersionResponse create_developer_app_client_version_run(app_id, version_id)

Start a new conformance run for a release whose run failed, expired or was aborted.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import developer_apps_api
from crossly.model.developer.create_developer_app_client_version_response import CreateDeveloperAppClientVersionResponse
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
    api_instance = developer_apps_api.DeveloperAppsApi(api_client)
    app_id = "appId_example" # str | 
    version_id = "versionId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Start a new conformance run for a release whose run failed, expired or was aborted.
        api_response = api_instance.create_developer_app_client_version_run(app_id, version_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DeveloperAppsApi->create_developer_app_client_version_run: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**|  |
 **version_id** | **str**|  |

### Return type

**CreateDeveloperAppClientVersionResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_developer_app_conformance_run**
> GetDeveloperAppConformanceRunResponse create_developer_app_conformance_run(app_id)

Start a conformance run: a test experience only your app, signed in as you, can join. Join it with POST /v1/worlds/experiences/{experienceId}/join and follow the instruction.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import developer_apps_api
from crossly.model.developer.get_developer_app_conformance_run_response import GetDeveloperAppConformanceRunResponse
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
    api_instance = developer_apps_api.DeveloperAppsApi(api_client)
    app_id = "appId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Start a conformance run: a test experience only your app, signed in as you, can join. Join it with POST /v1/worlds/experiences/{experienceId}/join and follow the instruction.
        api_response = api_instance.create_developer_app_conformance_run(app_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DeveloperAppsApi->create_developer_app_conformance_run: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**|  |

### Return type

**GetDeveloperAppConformanceRunResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_developer_app_conformance_run_abort**
> CreateDeveloperAppConformanceRunAbortResponse create_developer_app_conformance_run_abort(app_id, run_id)

Abort an open run.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import developer_apps_api
from crossly.model.developer.create_developer_app_conformance_run_abort_response import CreateDeveloperAppConformanceRunAbortResponse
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
    api_instance = developer_apps_api.DeveloperAppsApi(api_client)
    app_id = "appId_example" # str | 
    run_id = "runId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Abort an open run.
        api_response = api_instance.create_developer_app_conformance_run_abort(app_id, run_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DeveloperAppsApi->create_developer_app_conformance_run_abort: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**|  |
 **run_id** | **str**|  |

### Return type

**CreateDeveloperAppConformanceRunAbortResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_developer_app_verification_check_domain**
> DeveloperAppVerificationResponse create_developer_app_verification_check_domain(app_id)

Look up the DNS TXT record crossly-app-verification=<token> on your domain (or _crossly.<domain>) now.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import developer_apps_api
from crossly.model.common.error import Error
from crossly.model.common.developer_app_verification_response import DeveloperAppVerificationResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = developer_apps_api.DeveloperAppsApi(api_client)
    app_id = "appId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Look up the DNS TXT record crossly-app-verification=<token> on your domain (or _crossly.<domain>) now.
        api_response = api_instance.create_developer_app_verification_check_domain(app_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DeveloperAppsApi->create_developer_app_verification_check_domain: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**|  |

### Return type

**DeveloperAppVerificationResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_developer_app_verification_submit**
> DeveloperAppVerificationResponse create_developer_app_verification_submit(app_id)

Send the verification to Crossly review (each scope is decided separately).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import developer_apps_api
from crossly.model.common.error import Error
from crossly.model.common.developer_app_verification_response import DeveloperAppVerificationResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = developer_apps_api.DeveloperAppsApi(api_client)
    app_id = "appId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Send the verification to Crossly review (each scope is decided separately).
        api_response = api_instance.create_developer_app_verification_submit(app_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DeveloperAppsApi->create_developer_app_verification_submit: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**|  |

### Return type

**DeveloperAppVerificationResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_developer_app_verification_withdraw**
> DeveloperAppVerificationResponse create_developer_app_verification_withdraw(app_id)

Take the verification out of review to edit it.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import developer_apps_api
from crossly.model.common.error import Error
from crossly.model.common.developer_app_verification_response import DeveloperAppVerificationResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = developer_apps_api.DeveloperAppsApi(api_client)
    app_id = "appId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Take the verification out of review to edit it.
        api_response = api_instance.create_developer_app_verification_withdraw(app_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DeveloperAppsApi->create_developer_app_verification_withdraw: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**|  |

### Return type

**DeveloperAppVerificationResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_developer_app**
> GetDeveloperAppResponse get_developer_app(app_id)

One of your OAuth apps, with the store that owns it.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import developer_apps_api
from crossly.model.developer.get_developer_app_response import GetDeveloperAppResponse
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
    api_instance = developer_apps_api.DeveloperAppsApi(api_client)
    app_id = "appId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # One of your OAuth apps, with the store that owns it.
        api_response = api_instance.get_developer_app(app_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DeveloperAppsApi->get_developer_app: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**|  |

### Return type

**GetDeveloperAppResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_developer_app_certification**
> GetDeveloperAppCertificationResponse get_developer_app_certification(app_id)

The Crossly Carnival client certification application (null until you create it): status, client, evidence, the passing run and what still blocks submission.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import developer_apps_api
from crossly.model.common.error import Error
from crossly.model.developer.get_developer_app_certification_response import GetDeveloperAppCertificationResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = developer_apps_api.DeveloperAppsApi(api_client)
    app_id = "appId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # The Crossly Carnival client certification application (null until you create it): status, client, evidence, the passing run and what still blocks submission.
        api_response = api_instance.get_developer_app_certification(app_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DeveloperAppsApi->get_developer_app_certification: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**|  |

### Return type

**GetDeveloperAppCertificationResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_developer_app_client_version**
> GetDeveloperAppClientVersionResponse get_developer_app_client_version(app_id, version_id)

One client release and its re-certification.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import developer_apps_api
from crossly.model.common.error import Error
from crossly.model.developer.get_developer_app_client_version_response import GetDeveloperAppClientVersionResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = developer_apps_api.DeveloperAppsApi(api_client)
    app_id = "appId_example" # str | 
    version_id = "versionId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # One client release and its re-certification.
        api_response = api_instance.get_developer_app_client_version(app_id, version_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DeveloperAppsApi->get_developer_app_client_version: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**|  |
 **version_id** | **str**|  |

### Return type

**GetDeveloperAppClientVersionResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_developer_app_conformance_run**
> GetDeveloperAppConformanceRunResponse get_developer_app_conformance_run(app_id, run_id)

A run's step, instruction and every check with its verdict.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import developer_apps_api
from crossly.model.developer.get_developer_app_conformance_run_response import GetDeveloperAppConformanceRunResponse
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
    api_instance = developer_apps_api.DeveloperAppsApi(api_client)
    app_id = "appId_example" # str | 
    run_id = "runId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # A run's step, instruction and every check with its verdict.
        api_response = api_instance.get_developer_app_conformance_run(app_id, run_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DeveloperAppsApi->get_developer_app_conformance_run: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**|  |
 **run_id** | **str**|  |

### Return type

**GetDeveloperAppConformanceRunResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_developer_app_health**
> GetDeveloperAppHealthResponse get_developer_app_health(app_id)

Your app's API health: write-request counts by status class (24 h, 7 d) across every seller using it, top error codes with advice, a retry-storm flag, the last 50 failed requests (message and correlation id only on requests made with your own account), and from Atlas: how many people authorized the app and with which scopes (counts, never who) and the token endpoint's OAuth errors by code (e.g. invalid_grant) with the latest one.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import developer_apps_api
from crossly.model.common.error import Error
from crossly.model.developer.get_developer_app_health_response import GetDeveloperAppHealthResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = developer_apps_api.DeveloperAppsApi(api_client)
    app_id = "appId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Your app's API health: write-request counts by status class (24 h, 7 d) across every seller using it, top error codes with advice, a retry-storm flag, the last 50 failed requests (message and correlation id only on requests made with your own account), and from Atlas: how many people authorized the app and with which scopes (counts, never who) and the token endpoint's OAuth errors by code (e.g. invalid_grant) with the latest one.
        api_response = api_instance.get_developer_app_health(app_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DeveloperAppsApi->get_developer_app_health: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**|  |

### Return type

**GetDeveloperAppHealthResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_developer_app_profile**
> GetDeveloperAppProfileResponse get_developer_app_profile(app_id)

Your app's public directory profile: every editable field, the listing status, what still needs review, and `preview` — the profile exactly as /seller-apps or /buyer-apps will show it.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import developer_apps_api
from crossly.model.common.error import Error
from crossly.model.developer.get_developer_app_profile_response import GetDeveloperAppProfileResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = developer_apps_api.DeveloperAppsApi(api_client)
    app_id = "appId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Your app's public directory profile: every editable field, the listing status, what still needs review, and `preview` — the profile exactly as /seller-apps or /buyer-apps will show it.
        api_response = api_instance.get_developer_app_profile(app_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DeveloperAppsApi->get_developer_app_profile: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**|  |

### Return type

**GetDeveloperAppProfileResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_developer_app_review**
> GetDeveloperAppReviewResponse get_developer_app_review(app_id)

Your app's Crossly Carnival client certification, verification and review history in one read.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import developer_apps_api
from crossly.model.developer.get_developer_app_review_response import GetDeveloperAppReviewResponse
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
    api_instance = developer_apps_api.DeveloperAppsApi(api_client)
    app_id = "appId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Your app's Crossly Carnival client certification, verification and review history in one read.
        api_response = api_instance.get_developer_app_review(app_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DeveloperAppsApi->get_developer_app_review: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**|  |

### Return type

**GetDeveloperAppReviewResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_developer_app_verification**
> GetDeveloperAppVerificationResponse get_developer_app_verification(app_id)

The app verification for worlds:publish / worlds:monetize (null until created): domain proof, policies, justifications and per-scope decisions.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import developer_apps_api
from crossly.model.common.error import Error
from crossly.model.developer.get_developer_app_verification_response import GetDeveloperAppVerificationResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = developer_apps_api.DeveloperAppsApi(api_client)
    app_id = "appId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # The app verification for worlds:publish / worlds:monetize (null until created): domain proof, policies, justifications and per-scope decisions.
        api_response = api_instance.get_developer_app_verification(app_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DeveloperAppsApi->get_developer_app_verification: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**|  |

### Return type

**GetDeveloperAppVerificationResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_developer_app_client_versions**
> ListDeveloperAppClientVersionsResponse list_developer_app_client_versions(app_id)

Releases of your certified client, newest first: the re-certification status (awaiting_run, running, carried, ops_review, approved, rejected, failed, superseded), the rule that decided it and its checks.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import developer_apps_api
from crossly.model.common.error import Error
from crossly.model.developer.list_developer_app_client_versions_response import ListDeveloperAppClientVersionsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = developer_apps_api.DeveloperAppsApi(api_client)
    app_id = "appId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Releases of your certified client, newest first: the re-certification status (awaiting_run, running, carried, ops_review, approved, rejected, failed, superseded), the rule that decided it and its checks.
        api_response = api_instance.list_developer_app_client_versions(app_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DeveloperAppsApi->list_developer_app_client_versions: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**|  |

### Return type

**ListDeveloperAppClientVersionsResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_developer_app_conformance_runs**
> ListDeveloperAppConformanceRunsResponse list_developer_app_conformance_runs(app_id)

Your app's conformance runs, newest first.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import developer_apps_api
from crossly.model.common.error import Error
from crossly.model.developer.list_developer_app_conformance_runs_response import ListDeveloperAppConformanceRunsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = developer_apps_api.DeveloperAppsApi(api_client)
    app_id = "appId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Your app's conformance runs, newest first.
        api_response = api_instance.list_developer_app_conformance_runs(app_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DeveloperAppsApi->list_developer_app_conformance_runs: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**|  |

### Return type

**ListDeveloperAppConformanceRunsResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_developer_apps**
> ListDeveloperAppsResponse list_developer_apps()

Your stores' OAuth apps (and any of yours still waiting for a store): filter by storefrontId, status or q; page with page + pageSize. meta.stores lists the stores you may register apps for.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import developer_apps_api
from crossly.model.developer.list_developer_apps_response import ListDeveloperAppsResponse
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
    api_instance = developer_apps_api.DeveloperAppsApi(api_client)
    storefront_id = "storefrontId_example" # str |  (optional)
    q = "q_example" # str |  (optional)
    status = "live" # str |  (optional)
    page = 1 # int |  (optional)
    page_size = 1 # int |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Your stores' OAuth apps (and any of yours still waiting for a store): filter by storefrontId, status or q; page with page + pageSize. meta.stores lists the stores you may register apps for.
        api_response = api_instance.list_developer_apps(storefront_id=storefront_id, q=q, status=status, page=page, page_size=page_size)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DeveloperAppsApi->list_developer_apps: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **storefront_id** | **str**|  | [optional]
 **q** | **str**|  | [optional]
 **status** | **str**|  | [optional]
 **page** | **int**|  | [optional]
 **page_size** | **int**|  | [optional]

### Return type

**ListDeveloperAppsResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **update_developer_app**
> UpdateDeveloperAppResponse update_developer_app(app_id, update_developer_app_request)

Edit an app's name, redirect URIs, scopes and revenue share. Existing installs keep the terms they agreed to.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import developer_apps_api
from crossly.model.common.error import Error
from crossly.model.developer.update_developer_app_response import UpdateDeveloperAppResponse
from crossly.model.developer.update_developer_app_request import UpdateDeveloperAppRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = developer_apps_api.DeveloperAppsApi(api_client)
    app_id = "appId_example" # str | 
    update_developer_app_request = UpdateDeveloperAppRequest(
        name="name_example",
        description="description_example",
        homepage_url="homepage_url_example",
        logo_url="logo_url_example",
        redirect_uris=[
            "redirect_uris_example",
        ],
        scopes=[
            "scopes_example",
        ],
        is_public=False,
        tagline="tagline_example",
        category="category_example",
        screenshots=[
            "screenshots_example",
        ],
        support_email="B98JL.5iL60'aa'+Ctq9dcsc+2'790gAa7X.5u50ArrlGpCQjkQVRmfnjddwcDM+9fvlxVU94mAsDwtJsoLm-U1QzcAPbMGoFtYYnOi2Uynm6'iBP.DeXK6FerdNFRGYVtmAOl4_Cq1Rl3hC1QiYJ.AOF66DBqQaK8-sLp3g3V8O'5oXadaJrr2kIA7m74_YUSTN'PJy7dgSQzlarQkEaQ6MSI_JXg-j6ljZfgn1bLVkPG+jh'SQfnnB.Lmok3'qyj99FnMcAQc0s9zY+4cKhAX-a4bAbk37VRGGhVIVFbPoXoEqb0EjLwWHMEWw.Y_Z1TcNg0eoeI9Sh++EKMforDc6IjMfFpU-G7-osd5el'_scVo3+3LpdT6v9MWCK.''bQ1llJ+xnhemZK1YEVOdfGqWVRaJTQ5NZjv6Fim73dl95u9bfVK0siac4xO25.mDLWjJ2jQl.x-EM6QTdbq.Kkuy28oC4lk-tnyKSHbk'zevT9KaSOnxfj5h2vQb4v7wk5Sg73h4ND.QoZsM+l5i5i9X2nW0dw7EowTNIWEw8A8emf3X0K2ldM04JZUuA7.9fOZ8xEnRJanu-Ocoq1B6wgBww8.SjSFoe-3JADnYUXiaAascLalMZXWxP+coV2OkuIqL1NwG0Q04bVN7'C3QbrRP7.ARC3fth-O_ATmjWCKOzvZrmHsFgm0BjNZgMZgeBXCs.wU6tvyWzRc3xEuKdFMjyAKR8T_PAefg2k06A939LQ-hCGauKqQO6invEoLeDe'T1Fa.49Eugu8mSRm09hhMc_fyRqSs5qs5m959uapkGM+emZJKhxxu+cSv3lgZI.28ZAPj4072DZ5eFRHoCI21RZpIF0hrunoV1CN7hBG2asQY8si-0no9Lr18sCi4fusnO-Pt8m_.BzmDQ+rY'+dWc7IoIfsO.xrxONEet9y1E0ta1WBnlIeVDDvoQkWfnHqpzl27HSun956NTGpyvcLUvLesddb6ZeMnxTiEdp.QB149xPgTL9jsXt5AS'qrAWtRiUTSPvdeYfIa4D8W9m2zlielNqY46V4GNavSBLiBzZE.'XN4w4vzvhhxxZvZ5DSZk6t+Yolw2zRnvW43JVAgX4uBCBgOEU'-z7IvupQn0Ln6KN8'Rm7grr.yUXM@Awn8zGLfibFlAiPGyvhU8Ye52iQcNh1XhyIjU5N0a56m2ONPCsy2yJE2MQH9Vtj3dWmBLqETJauRy5wUhGt7xNZoWfe9JGrar3Z.FRc4dSsd0RIlQ1YUo31fGOwi1Xfgvhhe4JPG5EYj9qSsH3icZps5aXdx--TYsRRGn8p-Q2t9ufMVk0G3LCRAkC2MHGjL.XDChVzm1sl-Bu5nHUPV3J.4LLtzHgWd203hy3cgItmozD9jSoTmm.HQzmeuMjs4cmyHkc7OcKpa5ZkmXKIhuWWL1.P8JQFInAlUihvIRKWmd74vVNVouUUq7lr13izMpQeXTwCX7eZR4diuBp12rqicd-pO1.GrK6eZP-b1SuInOS2bPzpLsEcD.8JOefS2IKCBgZkZ.aVM5iisCMqqvZJfQbTm0l8TqUvVVYQzBM3pTF3YFunJjn79ryX76dFbUfrQdChCsMXdVXhXKWhK7aKxfLZMGV1t5ZLSwBh.ieSp3g1WqnxFKTMlmqL5kYD0D-QlZnDQWB6CfFrfdWwDlB5yxG2ZsNwUTxPepPDck0MHjx1bWWk.YueuyZwIYJFC-DPXpDz0q9BcSZ.rSO3Fm1Aw-wm4asDrqk8Aqw1gHodBjUGpKTy8xuN4TvW3wydnv61CL6-M.Q5v-Kci4bPbKvnn4ON1zDx0RE5Nx-CnGmqNNhQQuMJYkjplO3Qdqu9Y32Xm.hws1aTVFSrXW-Cc3Zlfh6YwbO-wd61ok6dkgj3fNObedaoZA1F02Pi3.BdBRfK7kZq-foRRQUAGEMz-biz--psyEvzi6C8Y.kwwxrOADQYuRsYgAFe2Oz26sXflDj3ZKPbbJ5LwwjH.MZfj0bJ3cHAnEwK3LXdBrD99XSqFR6aV9uyoVGqoEJe-wvWZmWi2Ihctr-seZcIsU78A-6x6.wNyWuBas5q7-lfce9-8Do101kYW1tCLjm3EPHhKxmyhBJAlX.gQZqOkDB7wcPWkqotc6fQJs52XQKpgtkhgJP2pCWDI.ZtgTZsY7xlN3E7zxLDrXBGblu1s7At6U2M5.UH33HhkJR.ecrz91Mnqr4yUQy3nOCQv4yqYRM8d7UUXqQdz8ORLX7PhYoA5ITVLr1rCs1RdaEl0tG5.LEnpOOAVHva9i7wKGIOmsYkpwPB08qBqbgiKD8h-jhgoAD6oEaEIg9hqdBk87piJu2.LTHWNw1WGbDvKMClEM0pWG7gx2ybjAuT6q1dUr.iN6NPK0brTSwMFavOBDfY.nSWUkJ7XO32vfW9YRgab03cIqVgnG7dDviEQYeYsVp6bNv9XqJoDDSwcwkJvnEdiYdDcV.tRMsgGfQl-tGvdMn.BnxRe7EAipxSvUxD.9hGX0wQGc87DOhmM3dQkRuht7pIqysrRPSNqVg2qV7yPxS6zN1jFxe9RVYcK-Jhhbgms67HfNYbVp9o.g6x-W9PX.BTeltcxjzVBajOnyD0pkOF1WFBnFimcWC6Ggb7ozlleM8QgTjBaA9mfSMCxZLogapWzy373M4zkkTNr-.hdkUMXZbHzFcOhyLEEaimeLa3YKjuAetlS3K.13re5yyNydVmSrcU07T2IefMatN49EwBjoSdfp0qUZT9.pikdceGh-PrN5eZiRnbnxhaAGJdNWy8YuT1nhbdHhnszeIEGYoiOAz3w8t8JeOqPk8.7dt3n9Q18SKzea-IlLBLRzcEhoqVuUCEMQ93-aK7kTUKwGpNFs6oxf4rK2c2cqKr6NdT0mVcCzXpEYgd4j2pfz.shgwjHo70TeTNn-kC1tWGTwvSe04Vuj8uQ5FMrHjWbBFG.9prQcHDQ9XaR45mJyb0kvP09gLqmLT2ZBctrFe4rKz49D8bgU2rmVhxKQwKj2Cvvce.R-a4qXa3zFRMnF0LCTb2XXgfhZnLhogeg-lX38MmIJ9H8XwoZJXltyM.MvaJ2YVjDcbdQ3VQQRHJ.kzsoJEJN7qLewjxfK3R3v.GYDnMtqbnX0dYax2JyQF6TkCgEB.6KhM4sm4rjZsdx7lu4l53pRPPb8XS149u1VRYFMhW1wnOrz.C53Dpcj0YE965xb8tPZiBISh06UNhxOXkofWvDZlXae8vxS3voQDpISEjIe.4NXpuCSEy9-XmRCnV0niE1U4rp1ZPlh3wlN47VgugUYKQDrYL92AwFYYryDXtlnvo.Ypnq9Y0ZwTAz6XEBkT.ztai7aKxwHuzIkrJeJ-oI4Mz-yiFXstaMYYePTr5BYMF4-A7DFKe3ZUZP6eBl2t-dBZc-tJQSmmC0rxlMJoSAg.s79j69O4t11hvcqgP35-N3ip.8rK9GmfL20x7w7TWlGsR-F41zDI6SQArXdgwuFEVb.P3iwlrKz1Fy-xZq53PmNrIC8f06zV7KLtpOwpZ87LSz3cmXgnmwpmvgp6cQ8lS2ooCWYglI2BlSOChtdxX4QGr9.GNlZaptZ1bq1IS8F-5et24cV618sltl94PSjILy7rGGXqmEok4CQbCgX2Eb5cMxm.UamVH-RBGWIxDmXfLHijBoztEsBN4GqfjGeSpNHk3h9IDa95xRFMFxDHBj2rrqs8w91QPWB0nd7O3.l4X08vnrJzHWtg749JwAIxhCyhBLIS77fmRDyeqoBxkGCtoJ1Pg6g7qTn.b40YEgtZkoixHTS0JsvxdJjmSeym.HxZDW.rVmnLJPNtEapDegXXh.BBtHZZx1Io3fpdQyf7bdyxW76itcs5CPi3.rP3jLvWanxz31GuOQ9oyO.JZYnxYW9OpKjpZsy0izNnoT94YUxr5wPKY8FHupxUbB.p0d.HmyODEaOnp2cmNv2d5wPdeXjf35jkyFh0eVgDMzd6uS6A2e2F90GCWH8fHsG6C7SyFmW01iTzRExmVbvLssEqkyOt6FeqjY3IQYS.6kC2vqn65EvBFl.DsJEVie8.NkI8UbWP54t8D6zffkKAmVEg6chDkQK-YCp3SRXvFM.zlEFFRAExVPmE2VLCrvO7THhyzNxNT-llRVGEVj-e6rTRaasTc-DIA8yGvEJbibyNtX8hxhAO88LGxEAFvPmTuqMIQAngnHtC.J-YKxJKaokiWFS.bMsn9p7C840-yAWJ.CSjuO1RF0kiFh1YkSgrBLtlP7wEmWV1QA6wD7tgmuTe5ZKQEQZIvgjSoxL.nOu2Tt-wIMnzMa3c-gG5pCHwj678q9-xjo4rk93CS7AXvMNC-Dk4L-t6QIJaWxeOWIsX0HRxVdMoVPL.Rk6Pmmyp87e4dah5wADlFl0mcS43QlNOup8zLROvAWp.bvco35H9ETeWcc7Y4tvGptHAFWaC7nSP-Fv50IT6Nqcuw3o7bGJFAxDmj.qR-rlInxKc3EWfJNqE1K4apn48yZsSVG3J-AF4D.XuVl3-gzCoPa6NH8uYAYnFhjOMxcVlFx769xLyCkvcyrX4XwUaFjjcAJOxFj6JvDku71n9hXalEOJUWu8S9tkVHM3wE8eW1.N0aMA7XCZsrbApBluVWWTKwxKWEUwUrLfBJVq9sI8MnreF75dEOr3NCKVv-E5lBDGA5-p3oSewsqlFb7WkpQyYJRS6r.OZE18LeVfVFWhdB8C1WJq6C.tQ0myIE0STBltecm3cFEBDaqDFeljIT-AeHDpWw5FgLvdxGYfrUUb6Cj6W6pMm2GSXl8G8cW.U1lxEygBELNuh9RGIq7LzcwfB9GzFCGJe1mjIH45xQgdAr9jQGpEHYx9mMJN7TkBamhuYMhQ8R64h4FaBOkUmKybBxAfSWORfGs.1Jjx4J.y3HSk9c1IeaGR14S6kQ0NCUxxjJQqnClDrZ8PB4DxS4g1scIsHqkJeb3SteHfjC.G3KxCS-kNkIadwz1SdeziSpCvW92Y8PJrz7TkiEamqvf.YEjEEHykOfZOOcAcIiZEJyaxIzCfnwrFFs",
        support_url="support_url_example",
        privacy_url="privacy_url_example",
        terms_url="terms_url_example",
        monetization="free",
        rev_share_bps=0,
        rev_share_cap_cents=0,
        rev_share_min_order_cents=0,
        payout_method="external",
    ) # UpdateDeveloperAppRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Edit an app's name, redirect URIs, scopes and revenue share. Existing installs keep the terms they agreed to.
        api_response = api_instance.update_developer_app(app_id, update_developer_app_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DeveloperAppsApi->update_developer_app: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**|  |
 **update_developer_app_request** | **UpdateDeveloperAppRequest**|  |

### Return type

**UpdateDeveloperAppResponse**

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

# **update_developer_app_certification**
> DeveloperAppCertificationResponse update_developer_app_certification(app_id)

Create or edit the application: client name, platform, version, build and source URLs, description and evidence (report menu, chat, Policy UI). Changing the client clears the passing run.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import developer_apps_api
from crossly.model.common.error import Error
from crossly.model.common.developer_app_certification_response import DeveloperAppCertificationResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = developer_apps_api.DeveloperAppsApi(api_client)
    app_id = "appId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Create or edit the application: client name, platform, version, build and source URLs, description and evidence (report menu, chat, Policy UI). Changing the client clears the passing run.
        api_response = api_instance.update_developer_app_certification(app_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DeveloperAppsApi->update_developer_app_certification: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**|  |

### Return type

**DeveloperAppCertificationResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **update_developer_app_listing**
> UpdateDeveloperAppListingResponse update_developer_app_listing(app_id)

Turn \"Listed publicly\" on or off. On: an app Crossly approved whose name, scopes and audience are unchanged is listed at once; anything else goes to review (pending_review). Off: unlisted immediately.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import developer_apps_api
from crossly.model.common.error import Error
from crossly.model.developer.update_developer_app_listing_request import UpdateDeveloperAppListingRequest
from crossly.model.developer.update_developer_app_listing_response import UpdateDeveloperAppListingResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = developer_apps_api.DeveloperAppsApi(api_client)
    app_id = "appId_example" # str | 
    update_developer_app_listing_request = UpdateDeveloperAppListingRequest(
        listed=True,
    ) # UpdateDeveloperAppListingRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Turn \"Listed publicly\" on or off. On: an app Crossly approved whose name, scopes and audience are unchanged is listed at once; anything else goes to review (pending_review). Off: unlisted immediately.
        api_response = api_instance.update_developer_app_listing(app_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DeveloperAppsApi->update_developer_app_listing: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Turn \"Listed publicly\" on or off. On: an app Crossly approved whose name, scopes and audience are unchanged is listed at once; anything else goes to review (pending_review). Off: unlisted immediately.
        api_response = api_instance.update_developer_app_listing(app_id, update_developer_app_listing_request=update_developer_app_listing_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DeveloperAppsApi->update_developer_app_listing: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**|  |
 **update_developer_app_listing_request** | **UpdateDeveloperAppListingRequest**|  | [optional]

### Return type

**UpdateDeveloperAppListingResponse**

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

# **update_developer_app_profile**
> UpdateDeveloperAppProfileResponse update_developer_app_profile(app_id)

Edit your app's directory profile: name, developerName (\"Built by\" on the consent screen, 1–80 chars, null = your store name; a name passing as Crossly is refused), slug, tagline, description, longDescription (markdown), category, audience (auto|seller|buyer|both), logoUrl, bannerUrl (4:1, 1600×400), screenshots (≤6), demoVideoUrl, homepageUrl, installUrl, support/privacy/terms links, docsLinks [{label,url}] and pricingNote. Absent keys are kept, null clears. Images not on Crossly's CDN are copied onto it. Renaming a listed app, or changing its developerName or audience, sends it back to review.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import developer_apps_api
from crossly.model.developer.update_developer_app_profile_response import UpdateDeveloperAppProfileResponse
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
    api_instance = developer_apps_api.DeveloperAppsApi(api_client)
    app_id = "appId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Edit your app's directory profile: name, developerName (\"Built by\" on the consent screen, 1–80 chars, null = your store name; a name passing as Crossly is refused), slug, tagline, description, longDescription (markdown), category, audience (auto|seller|buyer|both), logoUrl, bannerUrl (4:1, 1600×400), screenshots (≤6), demoVideoUrl, homepageUrl, installUrl, support/privacy/terms links, docsLinks [{label,url}] and pricingNote. Absent keys are kept, null clears. Images not on Crossly's CDN are copied onto it. Renaming a listed app, or changing its developerName or audience, sends it back to review.
        api_response = api_instance.update_developer_app_profile(app_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DeveloperAppsApi->update_developer_app_profile: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**|  |

### Return type

**UpdateDeveloperAppProfileResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **update_developer_app_store**
> UpdateDeveloperAppStoreResponse update_developer_app_store(app_id, update_developer_app_store_request)

Choose (or change) the store that owns an app: a store of the same business. Its unpaid earnings move with it; client id, secret, installs and webhooks don't change.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import developer_apps_api
from crossly.model.developer.update_developer_app_store_response import UpdateDeveloperAppStoreResponse
from crossly.model.common.error import Error
from crossly.model.developer.update_developer_app_store_request import UpdateDeveloperAppStoreRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = developer_apps_api.DeveloperAppsApi(api_client)
    app_id = "appId_example" # str | 
    update_developer_app_store_request = UpdateDeveloperAppStoreRequest(
        storefront_id="storefront_id_example",
    ) # UpdateDeveloperAppStoreRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Choose (or change) the store that owns an app: a store of the same business. Its unpaid earnings move with it; client id, secret, installs and webhooks don't change.
        api_response = api_instance.update_developer_app_store(app_id, update_developer_app_store_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DeveloperAppsApi->update_developer_app_store: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**|  |
 **update_developer_app_store_request** | **UpdateDeveloperAppStoreRequest**|  |

### Return type

**UpdateDeveloperAppStoreResponse**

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

# **update_developer_app_verification**
> DeveloperAppVerificationResponse update_developer_app_verification(app_id)

Create or edit the verification: domain, requested scopes with a justification each, privacy policy, terms, support email, demo.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import developer_apps_api
from crossly.model.common.error import Error
from crossly.model.common.developer_app_verification_response import DeveloperAppVerificationResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = developer_apps_api.DeveloperAppsApi(api_client)
    app_id = "appId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Create or edit the verification: domain, requested scopes with a justification each, privacy policy, terms, support email, demo.
        api_response = api_instance.update_developer_app_verification(app_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling DeveloperAppsApi->update_developer_app_verification: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**|  |

### Return type

**DeveloperAppVerificationResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

