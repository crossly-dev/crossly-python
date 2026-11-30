# crossly.StorefrontApi

All URIs are relative to *https://crossly.net/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_storefront_highlight**](StorefrontApi.md#create_storefront_highlight) | **POST** /v1/storefront/highlights | Create a highlight: title (up to 24 characters), optional coverUrl, and optional storyIds (your live or archived stories) to save into it. Up to 50 per store.
[**create_storefront_highlight_item**](StorefrontApi.md#create_storefront_highlight_item) | **POST** /v1/storefront/highlights/{id}/items | Save stories into a highlight (appended in the order given). Each is copied, so it stays after the story expires. A story already in the highlight is skipped.
[**create_storefront_profile_suggest_shelve**](StorefrontApi.md#create_storefront_profile_suggest_shelve) | **POST** /v1/storefront/profile/suggest-shelves | Profile shelves proposed from your top tags and categories (not saved).
[**create_storefront_section**](StorefrontApi.md#create_storefront_section) | **POST** /v1/storefront/sections | Add a section at the bottom: kind hero | listings | collections | about | policies | social | announcement | faq (default listings), with its config.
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
[**get_storefront**](StorefrontApi.md#get_storefront) | **GET** /v1/storefront | Your storefront design: banner, logo, tagline, bio, theme, SEO title and description, social links, and whether it is published.
[**get_storefront_merch**](StorefrontApi.md#get_storefront_merch) | **GET** /v1/storefront/merch | Your store&#39;s live listings by tag, category, condition and brand, with the price range: what product sources can select.
[**get_storefront_profile**](StorefrontApi.md#get_storefront_profile) | **GET** /v1/storefront/profile | Your shop profile (the Crossly Shop page): banner, logo, tagline, bio, accent, announcement, shelves, blocks and All items options.
[**get_storefront_shipping**](StorefrontApi.md#get_storefront_shipping) | **GET** /v1/storefront/shipping | Your Crossly shipping policy (domestic and international services, which countries you ship to) and the default ship-from address of the store named by X-Storefront-Id (else your default store).
[**get_storefront_site**](StorefrontApi.md#get_storefront_site) | **GET** /v1/storefront/site | Your store website: the draft design, what is live, when each changed, whether the site is switched on, and its custom domain.
[**get_storefront_trade_site**](StorefrontApi.md#get_storefront_trade_site) | **GET** /v1/storefront/trade-site | Your store&#39;s trade (wholesale) site at /site/:slug/trade: the draft, what is live, whether it is on and its gating (public | prices_private | approved_only).
[**list_storefront_highlights**](StorefrontApi.md#list_storefront_highlights) | **GET** /v1/storefront/highlights | Your store’s story highlights in display order, each with its saved stories (media, overlays, product tie-in, when posted). Empty highlights included.
[**list_storefront_sections**](StorefrontApi.md#list_storefront_sections) | **GET** /v1/storefront/sections | Your storefront sections in display order: kind, title, visible, config, and listing ids for listings shelves.
[**list_storefront_site_versions**](StorefrontApi.md#list_storefront_site_versions) | **GET** /v1/storefront/site/versions | Saved versions of the website, newest first (publish, restore and template points; up to 30).
[**list_storefront_story_archive**](StorefrontApi.md#list_storefront_story_archive) | **GET** /v1/storefront/stories/archive | Your stories, live and expired, newest first: what can be saved to a highlight. Paginated: pass before &#x3D; meta.nextCursor of the previous page.
[**update_storefront**](StorefrontApi.md#update_storefront) | **PUT** /v1/storefront | Update your storefront design. Omitted fields are unchanged, null clears. published&#x3D;false keeps the design as a draft and buyers see the standard storefront.
[**update_storefront_highlight**](StorefrontApi.md#update_storefront_highlight) | **PATCH** /v1/storefront/highlights/{id} | Rename a highlight or change its cover (coverUrl null &#x3D; use the first story).
[**update_storefront_highlight_item_order**](StorefrontApi.md#update_storefront_highlight_item_order) | **PUT** /v1/storefront/highlights/{id}/items/order | Set the order of a highlight’s saved stories: every item id, first to last.
[**update_storefront_highlight_order**](StorefrontApi.md#update_storefront_highlight_order) | **PUT** /v1/storefront/highlights/order | Set the highlight order in one call: every highlight id, first to last.
[**update_storefront_profile**](StorefrontApi.md#update_storefront_profile) | **PUT** /v1/storefront/profile | Replace your shop profile (a complete ShopProfile). Saved straight away.
[**update_storefront_section**](StorefrontApi.md#update_storefront_section) | **PATCH** /v1/storefront/sections/{id} | Rename, show/hide, refill (listings shelves) or reconfigure a section.
[**update_storefront_section_reorder**](StorefrontApi.md#update_storefront_section_reorder) | **PUT** /v1/storefront/sections/reorder | Set the section order in one atomic call: every section id, top to bottom.
[**update_storefront_shipping**](StorefrontApi.md#update_storefront_shipping) | **PUT** /v1/storefront/shipping | Set your shipping policy (international.enabled, shipsTo worldwide or ISO codes, excludes) and/or the default ship-from address of the store named by X-Storefront-Id, else your default store (any country; 422 for a sanctioned origin).
[**update_storefront_site_draft**](StorefrontApi.md#update_storefront_site_draft) | **PUT** /v1/storefront/site/draft | Save the website draft (a complete SiteDesign). Validated strictly (a bad field is a 400 naming its path) and sanitized; buyers see nothing until you publish.
[**update_storefront_site_enabled**](StorefrontApi.md#update_storefront_site_enabled) | **PUT** /v1/storefront/site/enabled | Switch the website on or off. On requires a publish first; off makes /site/:slug 404 and the custom domain show the shop profile.
[**update_storefront_trade_site_draft**](StorefrontApi.md#update_storefront_trade_site_draft) | **PUT** /v1/storefront/trade-site/draft | Save the trade site draft (a complete SiteDesign; trade sections included). Validated strictly and sanitized.
[**update_storefront_trade_site_enabled**](StorefrontApi.md#update_storefront_trade_site_enabled) | **PUT** /v1/storefront/trade-site/enabled | Switch the trade site on (needs a publish first) or off.
[**update_storefront_trade_site_gating**](StorefrontApi.md#update_storefront_trade_site_gating) | **PUT** /v1/storefront/trade-site/gating | Who sees the trade site: public (everyone, with prices), prices_private (everyone, prices for approved buyers) or approved_only (approved buyers; others get the apply page).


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
> UpdateGroupBuyResponse delete_storefront_section(id)

Remove a section. Listings on a removed shelf stay live.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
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
    api_instance = storefront_api.StorefrontApi(api_client)
    id = "id_example" # str | 
    create_listing_by_id_request = CreateListingByIdRequest(
        ids=[
            "ids_example",
        ],
    ) # CreateListingByIdRequest |  (optional)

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
        api_response = api_instance.update_storefront_highlight_item_order(id, create_listing_by_id_request=create_listing_by_id_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->update_storefront_highlight_item_order: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_listing_by_id_request** | **CreateListingByIdRequest**|  | [optional]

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
    api_instance = storefront_api.StorefrontApi(api_client)
    create_listing_by_id_request = CreateListingByIdRequest(
        ids=[
            "ids_example",
        ],
    ) # CreateListingByIdRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Set the highlight order in one call: every highlight id, first to last.
        api_response = api_instance.update_storefront_highlight_order(create_listing_by_id_request=create_listing_by_id_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->update_storefront_highlight_order: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_listing_by_id_request** | **CreateListingByIdRequest**|  | [optional]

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
> StorefrontResponse4 update_storefront_section_reorder(create_listing_by_id_request)

Set the section order in one atomic call: every section id, top to bottom.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import storefront_api
from crossly.model.listing.create_listing_by_id_request import CreateListingByIdRequest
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
    create_listing_by_id_request = CreateListingByIdRequest(
        ids=[
            "ids_example",
        ],
    ) # CreateListingByIdRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Set the section order in one atomic call: every section id, top to bottom.
        api_response = api_instance.update_storefront_section_reorder(create_listing_by_id_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling StorefrontApi->update_storefront_section_reorder: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_listing_by_id_request** | **CreateListingByIdRequest**|  |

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

