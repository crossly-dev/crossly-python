# crossly.TemplatesApi

All URIs are relative to *https://crossly.net/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_me_template**](TemplatesApi.md#create_me_template) | **POST** /v1/me/templates | Create a template.
[**create_me_template_apply_bulk**](TemplatesApi.md#create_me_template_apply_bulk) | **POST** /v1/me/templates/{id}/apply-bulk | Apply a template to many listings.
[**create_me_template_import**](TemplatesApi.md#create_me_template_import) | **POST** /v1/me/templates/import | Bulk-create templates from an exported payload.
[**create_me_template_render**](TemplatesApi.md#create_me_template_render) | **POST** /v1/me/templates/{id}/render | Render a template&#39;s title + description against a context.
[**create_me_template_share**](TemplatesApi.md#create_me_template_share) | **POST** /v1/me/templates/{id}/share | Mint or return an existing share token for a template.
[**delete_me_template**](TemplatesApi.md#delete_me_template) | **DELETE** /v1/me/templates/{id} | Delete a template.
[**delete_me_template_share**](TemplatesApi.md#delete_me_template_share) | **DELETE** /v1/me/templates/{id}/share | Revoke a template share link.
[**get_me_template**](TemplatesApi.md#get_me_template) | **GET** /v1/me/templates/{id} | Fetch one template in full.
[**get_me_template_suggest**](TemplatesApi.md#get_me_template_suggest) | **GET** /v1/me/templates/suggest | The seller&#39;s default template for a category (no category: the default for all new listings).
[**get_public_template**](TemplatesApi.md#get_public_template) | **GET** /v1/public/templates/{token} | A shared template by its share token (public, no auth).
[**list_me_templates**](TemplatesApi.md#list_me_templates) | **GET** /v1/me/templates | List the seller&#39;s templates.
[**update_me_template**](TemplatesApi.md#update_me_template) | **PATCH** /v1/me/templates/{id} | Patch a template.


# **create_me_template**
> ListMeTemplatesItem create_me_template(create_me_template_request)

Create a template.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import templates_api
from crossly.model.me.create_me_template_request import CreateMeTemplateRequest
from crossly.model.common.error import Error
from crossly.model.me.list_me_templates_item import ListMeTemplatesItem
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = templates_api.TemplatesApi(api_client)
    create_me_template_request = CreateMeTemplateRequest(
        scope="description",
        name="name_example",
        notes="notes_example",
        description="description_example",
        description_variants=[
            "description_variants_example",
        ],
        title="title_example",
        title_variants=[
            "title_variants_example",
        ],
        brand="brand_example",
        condition="new",
        color="color_example",
        material="material_example",
        size="size_example",
        size_system="size_system_example",
        weight_oz=3.14,
        dimensions=CreateMeTemplateRequestDimensions(
            length_in=3.14,
            width_in=3.14,
            height_in=3.14,
        ),
        category_path=CreateMeTemplateRequestCategoryPath(
            main="main_example",
            sub="sub_example",
            sub2="sub2_example",
        ),
        department="department_example",
        gender="gender_example",
        style="style_example",
        pattern="pattern_example",
        item_type="item_type_example",
        tags=[
            "tags_example",
        ],
        platform_overrides={
            "key": None,
        },
        default_for_category="default_for_category_example",
        is_default=True,
        default_for_all=True,
        extras={
            "key": None,
        },
        sort_order=3.14,
    ) # CreateMeTemplateRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Create a template.
        api_response = api_instance.create_me_template(create_me_template_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling TemplatesApi->create_me_template: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_me_template_request** | **CreateMeTemplateRequest**|  |

### Return type

**ListMeTemplatesItem**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_me_template_apply_bulk**
> CreateMeTemplateApplyBulkResponse create_me_template_apply_bulk(id)

Apply a template to many listings.

Writes the template into each listing in `ids` (up to 500, the caller's own). `mode` fill_empty (the default) fills only the fields a listing has no value for; overwrite replaces every field the template fills. Title and description render against each listing ({brand}, {size}, …) and are pushed to the marketplaces the listing is live on through a bulk job (`bulkJobId`); the other fields land on the listing and go out with its next publish or sync. Returns { matched, updated, unchanged, bulkJobId }.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import templates_api
from crossly.model.me.create_me_template_apply_bulk_request import CreateMeTemplateApplyBulkRequest
from crossly.model.me.create_me_template_apply_bulk_response import CreateMeTemplateApplyBulkResponse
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
    api_instance = templates_api.TemplatesApi(api_client)
    id = "id_example" # str | 
    create_me_template_apply_bulk_request = CreateMeTemplateApplyBulkRequest(
        ids=[
            "ids_example",
        ],
        mode="overwrite",
    ) # CreateMeTemplateApplyBulkRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Apply a template to many listings.
        api_response = api_instance.create_me_template_apply_bulk(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling TemplatesApi->create_me_template_apply_bulk: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Apply a template to many listings.
        api_response = api_instance.create_me_template_apply_bulk(id, create_me_template_apply_bulk_request=create_me_template_apply_bulk_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling TemplatesApi->create_me_template_apply_bulk: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_me_template_apply_bulk_request** | **CreateMeTemplateApplyBulkRequest**|  | [optional]

### Return type

**CreateMeTemplateApplyBulkResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_me_template_import**
> CreateMeTemplateImportResponse create_me_template_import()

Bulk-create templates from an exported payload.

Accepts one template object or an array of them. Entries that fail validation are SKIPPED rather than failing the batch — an import is usually someone else's export, and rejecting fifty good templates over one bad row helps nobody. The response reports how many landed, so a short count is visible rather than silent.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import templates_api
from crossly.model.common.error import Error
from crossly.model.me.create_me_template_import_response import CreateMeTemplateImportResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = templates_api.TemplatesApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Bulk-create templates from an exported payload.
        api_response = api_instance.create_me_template_import()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling TemplatesApi->create_me_template_import: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**CreateMeTemplateImportResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_me_template_render**
> CreateMeTemplateRenderResponse create_me_template_render(id)

Render a template's title + description against a context.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import templates_api
from crossly.model.me.create_me_template_render_request import CreateMeTemplateRenderRequest
from crossly.model.common.error import Error
from crossly.model.me.create_me_template_render_response import CreateMeTemplateRenderResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = templates_api.TemplatesApi(api_client)
    id = "id_example" # str | 
    create_me_template_render_request = CreateMeTemplateRenderRequest(
        context={
            "key": None,
        },
        variant_index=3.14,
    ) # CreateMeTemplateRenderRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Render a template's title + description against a context.
        api_response = api_instance.create_me_template_render(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling TemplatesApi->create_me_template_render: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Render a template's title + description against a context.
        api_response = api_instance.create_me_template_render(id, create_me_template_render_request=create_me_template_render_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling TemplatesApi->create_me_template_render: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_me_template_render_request** | **CreateMeTemplateRenderRequest**|  | [optional]

### Return type

**CreateMeTemplateRenderResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_me_template_share**
> TokenObject create_me_template_share(id)

Mint or return an existing share token for a template.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import templates_api
from crossly.model.common.error import Error
from crossly.model.common.token_object import TokenObject
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = templates_api.TemplatesApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Mint or return an existing share token for a template.
        api_response = api_instance.create_me_template_share(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling TemplatesApi->create_me_template_share: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**TokenObject**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **delete_me_template**
> OkResponse delete_me_template(id)

Delete a template.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import templates_api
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
    api_instance = templates_api.TemplatesApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Delete a template.
        api_response = api_instance.delete_me_template(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling TemplatesApi->delete_me_template: %s\n" % e)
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

# **delete_me_template_share**
> SuccessResponse delete_me_template_share(id)

Revoke a template share link.

Clears the share token, so the public link stops resolving. The template itself is untouched. Sharing again mints a NEW token — the old link is dead for good, which is the point of revoking.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import templates_api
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
    api_instance = templates_api.TemplatesApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Revoke a template share link.
        api_response = api_instance.delete_me_template_share(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling TemplatesApi->delete_me_template_share: %s\n" % e)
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

# **get_me_template**
> ListMeTemplatesItem get_me_template(id)

Fetch one template in full.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import templates_api
from crossly.model.common.error import Error
from crossly.model.me.list_me_templates_item import ListMeTemplatesItem
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = templates_api.TemplatesApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Fetch one template in full.
        api_response = api_instance.get_me_template(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling TemplatesApi->get_me_template: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**ListMeTemplatesItem**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_me_template_suggest**
> GetMeTemplateSuggestResponse get_me_template_suggest()

The seller's default template for a category (no category: the default for all new listings).

Returns { template: null } rather than 404 when the seller has no default for that category — \"no default\" is a normal answer, not an error, and callers hydrate a form from it.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import templates_api
from crossly.model.common.error import Error
from crossly.model.me.get_me_template_suggest_response import GetMeTemplateSuggestResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = templates_api.TemplatesApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # The seller's default template for a category (no category: the default for all new listings).
        api_response = api_instance.get_me_template_suggest()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling TemplatesApi->get_me_template_suggest: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetMeTemplateSuggestResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_public_template**
> GetPublicTemplateResponse get_public_template(token)

A shared template by its share token (public, no auth).

### Example


```python
import time
import crossly
from crossly.api import templates_api
from crossly.model.publics.get_public_template_response import GetPublicTemplateResponse
from crossly.model.common.error import Error
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)


# Enter a context with an instance of the API client
with crossly.ApiClient() as api_client:
    # Create an instance of the API class
    api_instance = templates_api.TemplatesApi(api_client)
    token = "token_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # A shared template by its share token (public, no auth).
        api_response = api_instance.get_public_template(token)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling TemplatesApi->get_public_template: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **token** | **str**|  |

### Return type

**GetPublicTemplateResponse**

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_me_templates**
> ListMeTemplatesResponse list_me_templates()

List the seller's templates.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import templates_api
from crossly.model.me.list_me_templates_response import ListMeTemplatesResponse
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
    api_instance = templates_api.TemplatesApi(api_client)
    scope = "description" # str |  (optional)
    category = "category_example" # str |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # List the seller's templates.
        api_response = api_instance.list_me_templates(scope=scope, category=category)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling TemplatesApi->list_me_templates: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **scope** | **str**|  | [optional]
 **category** | **str**|  | [optional]

### Return type

**ListMeTemplatesResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **update_me_template**
> ListMeTemplatesItem update_me_template(id, create_me_template_request)

Patch a template.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import templates_api
from crossly.model.me.create_me_template_request import CreateMeTemplateRequest
from crossly.model.common.error import Error
from crossly.model.me.list_me_templates_item import ListMeTemplatesItem
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = templates_api.TemplatesApi(api_client)
    id = "id_example" # str | 
    create_me_template_request = CreateMeTemplateRequest(
        scope="description",
        name="name_example",
        notes="notes_example",
        description="description_example",
        description_variants=[
            "description_variants_example",
        ],
        title="title_example",
        title_variants=[
            "title_variants_example",
        ],
        brand="brand_example",
        condition="new",
        color="color_example",
        material="material_example",
        size="size_example",
        size_system="size_system_example",
        weight_oz=3.14,
        dimensions=CreateMeTemplateRequestDimensions(
            length_in=3.14,
            width_in=3.14,
            height_in=3.14,
        ),
        category_path=CreateMeTemplateRequestCategoryPath(
            main="main_example",
            sub="sub_example",
            sub2="sub2_example",
        ),
        department="department_example",
        gender="gender_example",
        style="style_example",
        pattern="pattern_example",
        item_type="item_type_example",
        tags=[
            "tags_example",
        ],
        platform_overrides={
            "key": None,
        },
        default_for_category="default_for_category_example",
        is_default=True,
        default_for_all=True,
        extras={
            "key": None,
        },
        sort_order=3.14,
    ) # CreateMeTemplateRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Patch a template.
        api_response = api_instance.update_me_template(id, create_me_template_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling TemplatesApi->update_me_template: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_me_template_request** | **CreateMeTemplateRequest**|  |

### Return type

**ListMeTemplatesItem**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

