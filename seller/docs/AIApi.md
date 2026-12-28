# crossly.AIApi

All URIs are relative to *https://crossly.net/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_ai_categorize**](AIApi.md#create_ai_categorize) | **POST** /v1/ai/categorize | Taxonomy guess from a single image URL.
[**create_ai_categorize_from_image**](AIApi.md#create_ai_categorize_from_image) | **POST** /v1/ai/categorize-from-image | Taxonomy guess from a single base64 image.
[**create_ai_copy**](AIApi.md#create_ai_copy) | **POST** /v1/ai/copy | Draft store copy (ads, branding, policy wording, lookbook copy) from the facts you give, on your AI key.
[**create_ai_enhance_description**](AIApi.md#create_ai_enhance_description) | **POST** /v1/ai/enhance-description | SEO-rewrite a listing description.
[**create_ai_enhance_listing**](AIApi.md#create_ai_enhance_listing) | **POST** /v1/ai/enhance-listing | Rewrite title + description + tags in one call.
[**create_ai_enhance_title**](AIApi.md#create_ai_enhance_title) | **POST** /v1/ai/enhance-title | SEO-rewrite a listing title.
[**create_ai_extract_receipt**](AIApi.md#create_ai_extract_receipt) | **POST** /v1/ai/extract-receipt | Structured data extraction from a receipt photo.
[**create_ai_generate_listing**](AIApi.md#create_ai_generate_listing) | **POST** /v1/ai/generate-listing | Generate full listing fields from up to 4 image URLs.
[**create_ai_help**](AIApi.md#create_ai_help) | **POST** /v1/ai/help | In-app help Q&amp;A grounded in supplied docs.
[**create_ai_key**](AIApi.md#create_ai_key) | **POST** /v1/ai/keys | Connect an AI provider key to the store, with scopes and priority.
[**create_ai_key_test**](AIApi.md#create_ai_key_test) | **POST** /v1/ai/keys/test | Test an AI provider key before saving it.
[**create_ai_key_test_by_id**](AIApi.md#create_ai_key_test_by_id) | **POST** /v1/ai/keys/{id}/test | Re-test a saved AI key.
[**create_ai_magic_listing**](AIApi.md#create_ai_magic_listing) | **POST** /v1/ai/magic-listing | Generate full listing fields from base64 photos.
[**create_ai_test_key**](AIApi.md#create_ai_test_key) | **POST** /v1/ai/test-key | Live-ping a candidate BYO-key.
[**create_listing_ai_image**](AIApi.md#create_listing_ai_image) | **POST** /v1/listings/ai-image | Generate a listing photo with the caller&#39;s own image-provider key; the result is marked AI-generated.
[**create_listing_ai_image_prompt**](AIApi.md#create_listing_ai_image_prompt) | **POST** /v1/listings/ai-image/prompt | Build the AI product-photo prompt for a listing (no image is generated).
[**delete_ai_key**](AIApi.md#delete_ai_key) | **DELETE** /v1/ai/key | Remove the store&#39;s BYO-key for a provider.
[**delete_ai_key_by_id**](AIApi.md#delete_ai_key_by_id) | **DELETE** /v1/ai/keys/{id} | Disconnect an AI provider key.
[**get_ai_key**](AIApi.md#get_ai_key) | **GET** /v1/ai/keys | The store&#39;s AI provider keys with their scopes and priority (never the key).
[**get_ai_key_resolution**](AIApi.md#get_ai_key_resolution) | **GET** /v1/ai/keys/resolution | Which key runs each AI feature (store providers, your personal key, Crossly credits) and its calls in the last 30 days.
[**get_ai_provider**](AIApi.md#get_ai_provider) | **GET** /v1/ai/providers | Static catalog of supported AI providers.
[**get_ai_routing**](AIApi.md#get_ai_routing) | **GET** /v1/ai/routing | Which AI provider serves each feature of the store, in order, and whether it is on.
[**get_ai_status**](AIApi.md#get_ai_status) | **GET** /v1/ai/status | BYO-key state for the calling user.
[**update_ai_image_config**](AIApi.md#update_ai_image_config) | **PUT** /v1/ai/image-config | Choose the AI image provider/model, independently of the text provider.
[**update_ai_key**](AIApi.md#update_ai_key) | **PUT** /v1/ai/key | Save a BYO-key for an AI provider on the store and make it the store&#39;s default.
[**update_ai_key_by_id**](AIApi.md#update_ai_key_by_id) | **PATCH** /v1/ai/keys/{id} | Edit an AI key: replace it, rename it, or change its scopes, priority and models.
[**update_ai_routing**](AIApi.md#update_ai_routing) | **PUT** /v1/ai/routing/{scope} | Set one AI feature&#39;s provider chain, model or on/off.


# **create_ai_categorize**
> CreateAiCategorizeResponse create_ai_categorize(create_ai_categorize_request)

Taxonomy guess from a single image URL.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ai_api
from crossly.model.ai.create_ai_categorize_request import CreateAiCategorizeRequest
from crossly.model.common.error import Error
from crossly.model.ai.create_ai_categorize_response import CreateAiCategorizeResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ai_api.AIApi(api_client)
    create_ai_categorize_request = CreateAiCategorizeRequest(
        image_url="image_url_example",
    ) # CreateAiCategorizeRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Taxonomy guess from a single image URL.
        api_response = api_instance.create_ai_categorize(create_ai_categorize_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AIApi->create_ai_categorize: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_ai_categorize_request** | **CreateAiCategorizeRequest**|  |

### Return type

**CreateAiCategorizeResponse**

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

# **create_ai_categorize_from_image**
> CreateAiCategorizeResponse create_ai_categorize_from_image(create_ai_extract_receipt_request)

Taxonomy guess from a single base64 image.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ai_api
from crossly.model.common.error import Error
from crossly.model.ai.create_ai_extract_receipt_request import CreateAiExtractReceiptRequest
from crossly.model.ai.create_ai_categorize_response import CreateAiCategorizeResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ai_api.AIApi(api_client)
    create_ai_extract_receipt_request = CreateAiExtractReceiptRequest(
        image_base64="image_base64_example",
    ) # CreateAiExtractReceiptRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Taxonomy guess from a single base64 image.
        api_response = api_instance.create_ai_categorize_from_image(create_ai_extract_receipt_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AIApi->create_ai_categorize_from_image: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_ai_extract_receipt_request** | **CreateAiExtractReceiptRequest**|  |

### Return type

**CreateAiCategorizeResponse**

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

# **create_ai_copy**
> CreateAiCopyResponse create_ai_copy()

Draft store copy (ads, branding, policy wording, lookbook copy) from the facts you give, on your AI key.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ai_api
from crossly.model.ai.create_ai_copy_request import CreateAiCopyRequest
from crossly.model.ai.create_ai_copy_response import CreateAiCopyResponse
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
    api_instance = ai_api.AIApi(api_client)
    create_ai_copy_request = CreateAiCopyRequest(
        action="ads-copy",
        kind="kind_example",
        facts={
            "key": None,
        },
        current="current_example",
        tone="friendly",
        variants=3.14,
        max_chars=3.14,
    ) # CreateAiCopyRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Draft store copy (ads, branding, policy wording, lookbook copy) from the facts you give, on your AI key.
        api_response = api_instance.create_ai_copy(create_ai_copy_request=create_ai_copy_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AIApi->create_ai_copy: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_ai_copy_request** | **CreateAiCopyRequest**|  | [optional]

### Return type

**CreateAiCopyResponse**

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

# **create_ai_enhance_description**
> CreateAiEnhanceDescriptionResponse create_ai_enhance_description(create_ai_enhance_description_request)

SEO-rewrite a listing description.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ai_api
from crossly.model.common.error import Error
from crossly.model.ai.create_ai_enhance_description_request import CreateAiEnhanceDescriptionRequest
from crossly.model.ai.create_ai_enhance_description_response import CreateAiEnhanceDescriptionResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ai_api.AIApi(api_client)
    create_ai_enhance_description_request = CreateAiEnhanceDescriptionRequest(
        title="title_example",
        description="description_example",
        brand="brand_example",
        condition="condition_example",
        category="category_example",
        platform_style="platform_style_example",
        template_id="template_id_example",
    ) # CreateAiEnhanceDescriptionRequest | 

    # example passing only required values which don't have defaults set
    try:
        # SEO-rewrite a listing description.
        api_response = api_instance.create_ai_enhance_description(create_ai_enhance_description_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AIApi->create_ai_enhance_description: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_ai_enhance_description_request** | **CreateAiEnhanceDescriptionRequest**|  |

### Return type

**CreateAiEnhanceDescriptionResponse**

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

# **create_ai_enhance_listing**
> CreateAiEnhanceListingResponse create_ai_enhance_listing(create_ai_enhance_listing_request)

Rewrite title + description + tags in one call.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ai_api
from crossly.model.ai.create_ai_enhance_listing_request import CreateAiEnhanceListingRequest
from crossly.model.common.error import Error
from crossly.model.ai.create_ai_enhance_listing_response import CreateAiEnhanceListingResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ai_api.AIApi(api_client)
    create_ai_enhance_listing_request = CreateAiEnhanceListingRequest(
        title="title_example",
        description="description_example",
        category="category_example",
        brand="brand_example",
        condition="condition_example",
        image_base64="image_base64_example",
    ) # CreateAiEnhanceListingRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Rewrite title + description + tags in one call.
        api_response = api_instance.create_ai_enhance_listing(create_ai_enhance_listing_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AIApi->create_ai_enhance_listing: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_ai_enhance_listing_request** | **CreateAiEnhanceListingRequest**|  |

### Return type

**CreateAiEnhanceListingResponse**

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

# **create_ai_enhance_title**
> CreateAiEnhanceTitleResponse create_ai_enhance_title(create_ai_enhance_title_request)

SEO-rewrite a listing title.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ai_api
from crossly.model.ai.create_ai_enhance_title_request import CreateAiEnhanceTitleRequest
from crossly.model.common.error import Error
from crossly.model.ai.create_ai_enhance_title_response import CreateAiEnhanceTitleResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ai_api.AIApi(api_client)
    create_ai_enhance_title_request = CreateAiEnhanceTitleRequest(
        title="title_example",
        brand="brand_example",
        category="category_example",
        template_id="template_id_example",
    ) # CreateAiEnhanceTitleRequest | 

    # example passing only required values which don't have defaults set
    try:
        # SEO-rewrite a listing title.
        api_response = api_instance.create_ai_enhance_title(create_ai_enhance_title_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AIApi->create_ai_enhance_title: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_ai_enhance_title_request** | **CreateAiEnhanceTitleRequest**|  |

### Return type

**CreateAiEnhanceTitleResponse**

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

# **create_ai_extract_receipt**
> CreateAiExtractReceiptResponse create_ai_extract_receipt(create_ai_extract_receipt_request)

Structured data extraction from a receipt photo.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ai_api
from crossly.model.common.error import Error
from crossly.model.ai.create_ai_extract_receipt_request import CreateAiExtractReceiptRequest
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
    api_instance = ai_api.AIApi(api_client)
    create_ai_extract_receipt_request = CreateAiExtractReceiptRequest(
        image_base64="image_base64_example",
    ) # CreateAiExtractReceiptRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Structured data extraction from a receipt photo.
        api_response = api_instance.create_ai_extract_receipt(create_ai_extract_receipt_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AIApi->create_ai_extract_receipt: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_ai_extract_receipt_request** | **CreateAiExtractReceiptRequest**|  |

### Return type

**CreateAiExtractReceiptResponse**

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

# **create_ai_generate_listing**
> CreateAiMagicListingResponse create_ai_generate_listing(create_ai_generate_listing_request)

Generate full listing fields from up to 4 image URLs.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ai_api
from crossly.model.ai.create_ai_generate_listing_request import CreateAiGenerateListingRequest
from crossly.model.common.error import Error
from crossly.model.ai.create_ai_magic_listing_response import CreateAiMagicListingResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ai_api.AIApi(api_client)
    create_ai_generate_listing_request = CreateAiGenerateListingRequest(
        image_urls=[
            "image_urls_example",
        ],
        brand="brand_example",
        category="category_example",
        condition="condition_example",
        notes="notes_example",
        model="model_example",
        template_id="template_id_example",
    ) # CreateAiGenerateListingRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Generate full listing fields from up to 4 image URLs.
        api_response = api_instance.create_ai_generate_listing(create_ai_generate_listing_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AIApi->create_ai_generate_listing: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_ai_generate_listing_request** | **CreateAiGenerateListingRequest**|  |

### Return type

**CreateAiMagicListingResponse**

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

# **create_ai_help**
> CreateAiHelpResponse create_ai_help(create_ai_help_request)

In-app help Q&A grounded in supplied docs.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ai_api
from crossly.model.common.error import Error
from crossly.model.ai.create_ai_help_response import CreateAiHelpResponse
from crossly.model.ai.create_ai_help_request import CreateAiHelpRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ai_api.AIApi(api_client)
    create_ai_help_request = CreateAiHelpRequest(
        question="question_example",
        context=[
            CreateAiHelpRequestContext(
                title="title_example",
                slug="slug_example",
                body="body_example",
            ),
        ],
        model="model_example",
    ) # CreateAiHelpRequest | 

    # example passing only required values which don't have defaults set
    try:
        # In-app help Q&A grounded in supplied docs.
        api_response = api_instance.create_ai_help(create_ai_help_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AIApi->create_ai_help: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_ai_help_request** | **CreateAiHelpRequest**|  |

### Return type

**CreateAiHelpResponse**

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

# **create_ai_key**
> CreateAiKeyResponse create_ai_key()

Connect an AI provider key to the store, with scopes and priority.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ai_api
from crossly.model.ai.create_ai_key_request import CreateAiKeyRequest
from crossly.model.common.error import Error
from crossly.model.ai.create_ai_key_response import CreateAiKeyResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ai_api.AIApi(api_client)
    create_ai_key_request = CreateAiKeyRequest(
        provider="custom",
        api_key="api_key_example",
        label="label_example",
        custom_config=UpdateAiKeyRequestCustomConfig(
            base_url="base_url_example",
            text_model="text_model_example",
            vision_model="vision_model_example",
            supports_vision=True,
            supports_json_mode=True,
        ),
        grants=[
            CreateAiKeyResponseKeyGrants(
                scope="scope_example",
                priority=3.14,
                model="model_example",
            ),
        ],
        test=True,
    ) # CreateAiKeyRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Connect an AI provider key to the store, with scopes and priority.
        api_response = api_instance.create_ai_key(create_ai_key_request=create_ai_key_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AIApi->create_ai_key: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_ai_key_request** | **CreateAiKeyRequest**|  | [optional]

### Return type

**CreateAiKeyResponse**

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

# **create_ai_key_test**
> CreateAiKeyTestResponse create_ai_key_test()

Test an AI provider key before saving it.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ai_api
from crossly.model.ai.create_ai_key_test_request import CreateAiKeyTestRequest
from crossly.model.common.error import Error
from crossly.model.ai.create_ai_key_test_response import CreateAiKeyTestResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ai_api.AIApi(api_client)
    create_ai_key_test_request = CreateAiKeyTestRequest(
        provider="custom",
        api_key="api_key_example",
        custom_config=UpdateAiKeyRequestCustomConfig(
            base_url="base_url_example",
            text_model="text_model_example",
            vision_model="vision_model_example",
            supports_vision=True,
            supports_json_mode=True,
        ),
    ) # CreateAiKeyTestRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Test an AI provider key before saving it.
        api_response = api_instance.create_ai_key_test(create_ai_key_test_request=create_ai_key_test_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AIApi->create_ai_key_test: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_ai_key_test_request** | **CreateAiKeyTestRequest**|  | [optional]

### Return type

**CreateAiKeyTestResponse**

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

# **create_ai_key_test_by_id**
> CreateAiKeyTestResponse create_ai_key_test_by_id(id)

Re-test a saved AI key.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ai_api
from crossly.model.common.error import Error
from crossly.model.ai.create_ai_key_test_response import CreateAiKeyTestResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ai_api.AIApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Re-test a saved AI key.
        api_response = api_instance.create_ai_key_test_by_id(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AIApi->create_ai_key_test_by_id: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**CreateAiKeyTestResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_ai_magic_listing**
> CreateAiMagicListingResponse create_ai_magic_listing(create_ai_magic_listing_request)

Generate full listing fields from base64 photos.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ai_api
from crossly.model.common.error import Error
from crossly.model.ai.create_ai_magic_listing_response import CreateAiMagicListingResponse
from crossly.model.ai.create_ai_magic_listing_request import CreateAiMagicListingRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ai_api.AIApi(api_client)
    create_ai_magic_listing_request = CreateAiMagicListingRequest(
        images_base64=[
            "images_base64_example",
        ],
        brand_hint="brand_hint_example",
        condition_hint="condition_hint_example",
    ) # CreateAiMagicListingRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Generate full listing fields from base64 photos.
        api_response = api_instance.create_ai_magic_listing(create_ai_magic_listing_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AIApi->create_ai_magic_listing: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_ai_magic_listing_request** | **CreateAiMagicListingRequest**|  |

### Return type

**CreateAiMagicListingResponse**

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

# **create_ai_test_key**
> CreateAiTestKeyResponse create_ai_test_key(update_ai_key_request)

Live-ping a candidate BYO-key.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ai_api
from crossly.model.ai.update_ai_key_request import UpdateAiKeyRequest
from crossly.model.common.error import Error
from crossly.model.ai.create_ai_test_key_response import CreateAiTestKeyResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ai_api.AIApi(api_client)
    update_ai_key_request = UpdateAiKeyRequest(
        api_key="api_key_example",
        provider="custom",
        custom_config=UpdateAiKeyRequestCustomConfig(
            base_url="base_url_example",
            text_model="text_model_example",
            vision_model="vision_model_example",
            supports_vision=True,
            supports_json_mode=True,
        ),
    ) # UpdateAiKeyRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Live-ping a candidate BYO-key.
        api_response = api_instance.create_ai_test_key(update_ai_key_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AIApi->create_ai_test_key: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_ai_key_request** | **UpdateAiKeyRequest**|  |

### Return type

**CreateAiTestKeyResponse**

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

# **create_listing_ai_image**
> CreateListingAiImageResponse create_listing_ai_image()

Generate a listing photo with the caller's own image-provider key; the result is marked AI-generated.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ai_api
from crossly.model.listing.create_listing_ai_image_response import CreateListingAiImageResponse
from crossly.model.listing.create_listing_ai_image_request import CreateListingAiImageRequest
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
    api_instance = ai_api.AIApi(api_client)
    create_listing_ai_image_request = CreateListingAiImageRequest(
        listing_id="listing_id_example",
        title="title_example",
        brand="brand_example",
        model="model_example",
        color=None,
        material="material_example",
        size="size_example",
        condition="condition_example",
        category="category_example",
        description="description_example",
        style="detail",
        extra="extra_example",
        reference_image_url="reference_image_url_example",
        prompt="prompt_example",
    ) # CreateListingAiImageRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Generate a listing photo with the caller's own image-provider key; the result is marked AI-generated.
        api_response = api_instance.create_listing_ai_image(create_listing_ai_image_request=create_listing_ai_image_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AIApi->create_listing_ai_image: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_listing_ai_image_request** | **CreateListingAiImageRequest**|  | [optional]

### Return type

**CreateListingAiImageResponse**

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

# **create_listing_ai_image_prompt**
> CreateListingAiImagePromptResponse create_listing_ai_image_prompt()

Build the AI product-photo prompt for a listing (no image is generated).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ai_api
from crossly.model.listing.create_listing_ai_image_prompt_request import CreateListingAiImagePromptRequest
from crossly.model.common.error import Error
from crossly.model.listing.create_listing_ai_image_prompt_response import CreateListingAiImagePromptResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ai_api.AIApi(api_client)
    create_listing_ai_image_prompt_request = CreateListingAiImagePromptRequest(
        listing_id="listing_id_example",
        title="title_example",
        brand="brand_example",
        model="model_example",
        color=None,
        material="material_example",
        size="size_example",
        condition="condition_example",
        category="category_example",
        description="description_example",
        style="detail",
        extra="extra_example",
        reference_image_url="reference_image_url_example",
    ) # CreateListingAiImagePromptRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Build the AI product-photo prompt for a listing (no image is generated).
        api_response = api_instance.create_listing_ai_image_prompt(create_listing_ai_image_prompt_request=create_listing_ai_image_prompt_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AIApi->create_listing_ai_image_prompt: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_listing_ai_image_prompt_request** | **CreateListingAiImagePromptRequest**|  | [optional]

### Return type

**CreateListingAiImagePromptResponse**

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

# **delete_ai_key**
> SuccessResponse delete_ai_key()

Remove the store's BYO-key for a provider.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ai_api
from crossly.model.common.error import Error
from crossly.model.common.success_response import SuccessResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ai_api.AIApi(api_client)
    provider = "custom" # str |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Remove the store's BYO-key for a provider.
        api_response = api_instance.delete_ai_key(provider=provider)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AIApi->delete_ai_key: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **provider** | **str**|  | [optional]

### Return type

**SuccessResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **delete_ai_key_by_id**
> SuccessResponse delete_ai_key_by_id(id)

Disconnect an AI provider key.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ai_api
from crossly.model.common.error import Error
from crossly.model.common.success_response import SuccessResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ai_api.AIApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Disconnect an AI provider key.
        api_response = api_instance.delete_ai_key_by_id(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AIApi->delete_ai_key_by_id: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**SuccessResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_ai_key**
> GetAiKeyResponse get_ai_key()

The store's AI provider keys with their scopes and priority (never the key).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ai_api
from crossly.model.ai.get_ai_key_response import GetAiKeyResponse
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
    api_instance = ai_api.AIApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # The store's AI provider keys with their scopes and priority (never the key).
        api_response = api_instance.get_ai_key()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AIApi->get_ai_key: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetAiKeyResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_ai_key_resolution**
> GetAiKeyResolutionResponse get_ai_key_resolution()

Which key runs each AI feature (store providers, your personal key, Crossly credits) and its calls in the last 30 days.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ai_api
from crossly.model.common.error import Error
from crossly.model.ai.get_ai_key_resolution_response import GetAiKeyResolutionResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ai_api.AIApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Which key runs each AI feature (store providers, your personal key, Crossly credits) and its calls in the last 30 days.
        api_response = api_instance.get_ai_key_resolution()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AIApi->get_ai_key_resolution: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetAiKeyResolutionResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_ai_provider**
> GetAiProviderResponse get_ai_provider()

Static catalog of supported AI providers.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ai_api
from crossly.model.common.error import Error
from crossly.model.ai.get_ai_provider_response import GetAiProviderResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ai_api.AIApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Static catalog of supported AI providers.
        api_response = api_instance.get_ai_provider()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AIApi->get_ai_provider: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetAiProviderResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_ai_routing**
> GetAiRoutingResponse get_ai_routing()

Which AI provider serves each feature of the store, in order, and whether it is on.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ai_api
from crossly.model.common.error import Error
from crossly.model.ai.get_ai_routing_response import GetAiRoutingResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ai_api.AIApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Which AI provider serves each feature of the store, in order, and whether it is on.
        api_response = api_instance.get_ai_routing()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AIApi->get_ai_routing: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetAiRoutingResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_ai_status**
> GetAiStatusResponse get_ai_status()

BYO-key state for the calling user.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ai_api
from crossly.model.common.error import Error
from crossly.model.ai.get_ai_status_response import GetAiStatusResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ai_api.AIApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # BYO-key state for the calling user.
        api_response = api_instance.get_ai_status()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AIApi->get_ai_status: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetAiStatusResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **update_ai_image_config**
> UpdateAiImageConfigResponse update_ai_image_config()

Choose the AI image provider/model, independently of the text provider.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ai_api
from crossly.model.common.error import Error
from crossly.model.ai.update_ai_image_config_request import UpdateAiImageConfigRequest
from crossly.model.ai.update_ai_image_config_response import UpdateAiImageConfigResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ai_api.AIApi(api_client)
    update_ai_image_config_request = UpdateAiImageConfigRequest(
        provider="openai",
        model="model_example",
    ) # UpdateAiImageConfigRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Choose the AI image provider/model, independently of the text provider.
        api_response = api_instance.update_ai_image_config(update_ai_image_config_request=update_ai_image_config_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AIApi->update_ai_image_config: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_ai_image_config_request** | **UpdateAiImageConfigRequest**|  | [optional]

### Return type

**UpdateAiImageConfigResponse**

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

# **update_ai_key**
> SuccessResponse update_ai_key(update_ai_key_request)

Save a BYO-key for an AI provider on the store and make it the store's default.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ai_api
from crossly.model.ai.update_ai_key_request import UpdateAiKeyRequest
from crossly.model.common.error import Error
from crossly.model.common.success_response import SuccessResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ai_api.AIApi(api_client)
    update_ai_key_request = UpdateAiKeyRequest(
        api_key="api_key_example",
        provider="custom",
        custom_config=UpdateAiKeyRequestCustomConfig(
            base_url="base_url_example",
            text_model="text_model_example",
            vision_model="vision_model_example",
            supports_vision=True,
            supports_json_mode=True,
        ),
    ) # UpdateAiKeyRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Save a BYO-key for an AI provider on the store and make it the store's default.
        api_response = api_instance.update_ai_key(update_ai_key_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AIApi->update_ai_key: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_ai_key_request** | **UpdateAiKeyRequest**|  |

### Return type

**SuccessResponse**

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

# **update_ai_key_by_id**
> CreateAiKeyResponse update_ai_key_by_id(id)

Edit an AI key: replace it, rename it, or change its scopes, priority and models.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ai_api
from crossly.model.ai.update_ai_key_by_id_request import UpdateAiKeyByIdRequest
from crossly.model.common.error import Error
from crossly.model.ai.create_ai_key_response import CreateAiKeyResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ai_api.AIApi(api_client)
    id = "id_example" # str | 
    update_ai_key_by_id_request = UpdateAiKeyByIdRequest(
        api_key="api_key_example",
        label="label_example",
        custom_config=UpdateAiKeyRequestCustomConfig(
            base_url="base_url_example",
            text_model="text_model_example",
            vision_model="vision_model_example",
            supports_vision=True,
            supports_json_mode=True,
        ),
        grants=[
            CreateAiKeyResponseKeyGrants(
                scope="scope_example",
                priority=3.14,
                model="model_example",
            ),
        ],
    ) # UpdateAiKeyByIdRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Edit an AI key: replace it, rename it, or change its scopes, priority and models.
        api_response = api_instance.update_ai_key_by_id(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AIApi->update_ai_key_by_id: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Edit an AI key: replace it, rename it, or change its scopes, priority and models.
        api_response = api_instance.update_ai_key_by_id(id, update_ai_key_by_id_request=update_ai_key_by_id_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AIApi->update_ai_key_by_id: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_ai_key_by_id_request** | **UpdateAiKeyByIdRequest**|  | [optional]

### Return type

**CreateAiKeyResponse**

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

# **update_ai_routing**
> UpdateAiRoutingResponse update_ai_routing(scope)

Set one AI feature's provider chain, model or on/off.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import ai_api
from crossly.model.ai.update_ai_routing_response import UpdateAiRoutingResponse
from crossly.model.ai.update_ai_routing_request import UpdateAiRoutingRequest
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
    api_instance = ai_api.AIApi(api_client)
    scope = "scope_example" # str | 
    update_ai_routing_request = UpdateAiRoutingRequest(
        chain=[
            UpdateAiRoutingRequestChain(
                key_id="key_id_example",
                model="model_example",
            ),
        ],
        enabled=True,
        model="model_example",
    ) # UpdateAiRoutingRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Set one AI feature's provider chain, model or on/off.
        api_response = api_instance.update_ai_routing(scope)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AIApi->update_ai_routing: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Set one AI feature's provider chain, model or on/off.
        api_response = api_instance.update_ai_routing(scope, update_ai_routing_request=update_ai_routing_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AIApi->update_ai_routing: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **scope** | **str**|  |
 **update_ai_routing_request** | **UpdateAiRoutingRequest**|  | [optional]

### Return type

**UpdateAiRoutingResponse**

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

