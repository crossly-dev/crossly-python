# crossly.PolicyPresetsApi

All URIs are relative to *https://crossly.net/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_geo_location_check**](PolicyPresetsApi.md#create_geo_location_check) | **POST** /v1/geo/location-check | Check whether a shipping policy ships to an address.
[**create_policy_preset**](PolicyPresetsApi.md#create_policy_preset) | **POST** /v1/policy-presets | Create a return / shipping / payment / pricing policy preset.
[**create_policy_preset_duplicate**](PolicyPresetsApi.md#create_policy_preset_duplicate) | **POST** /v1/policy-presets/{id}/duplicate | Copy a policy preset (\&quot;&lt;name&gt; (copy)\&quot;, never the default; a pricing copy applies nowhere yet).
[**delete_policy_preset**](PolicyPresetsApi.md#delete_policy_preset) | **DELETE** /v1/policy-presets/{id} | Delete a policy preset. Listings that used it switch to the default preset of its kind.
[**get_policy**](PolicyPresetsApi.md#get_policy) | **GET** /v1/policies | The store&#39;s shipping / return / payment policy presets by kind, with each kind&#39;s default (X-Storefront-Id, else the default store).
[**get_policy_general**](PolicyPresetsApi.md#get_policy_general) | **GET** /v1/policies/general | Settings that fit no policy kind: vacation mode (schedule, scope, message, auto-actions).
[**get_policy_preset**](PolicyPresetsApi.md#get_policy_preset) | **GET** /v1/policy-presets/{id} | One policy: its fields, how many listings use it, where it applies per platform account (use this policy / the marketplace&#39;s own setting / default for that marketplace) with what each marketplace receives, and its history.
[**list_policy_preset_accounts**](PolicyPresetsApi.md#list_policy_preset_accounts) | **GET** /v1/policy-presets/accounts | The connected platform accounts a policy can apply to (\&quot;Where this applies\&quot;).
[**list_policy_presets**](PolicyPresetsApi.md#list_policy_presets) | **GET** /v1/policy-presets | List the seller&#39;s return / shipping / payment / pricing policy presets (no kind &#x3D; the three listing kinds). meta.migrationNotices lists defaults the policy migration demoted (kind still has no default).
[**update_policy_general**](PolicyPresetsApi.md#update_policy_general) | **PUT** /v1/policies/general | Save vacation mode: on now or scheduled, everywhere or chosen accounts, message, auto-actions.
[**update_policy_preset**](PolicyPresetsApi.md#update_policy_preset) | **PATCH** /v1/policy-presets/{id} | Update a policy preset.
[**update_policy_preset_application**](PolicyPresetsApi.md#update_policy_preset_application) | **PUT** /v1/policy-presets/{id}/applications | Replace where a policy applies: per platform account, push (use this policy), marketplace (the marketplace&#39;s own setting, optionally an eBay business policy id) or off (pricing), and isDefault (default for that marketplace).


# **create_geo_location_check**
> CreateGeoLocationCheckResponse create_geo_location_check(create_geo_location_check_request)

Check whether a shipping policy ships to an address.

Pass an unsaved `policy` draft or a `presetId` (neither = your default shipping policy), an `address`, and optionally `consolidateVia` (a ship-together hub). Returns `ships`, and when it does not: `reason`, `stage` (buyer | hub), `message` and the deciding `rule`. `partial` means a fuller address (state, ZIP) could change the answer. A draft that is not a valid shipping policy is a 422; a presetId that is not yours is a 404.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import policy_presets_api
from crossly.model.geo.create_geo_location_check_response import CreateGeoLocationCheckResponse
from crossly.model.common.error import Error
from crossly.model.geo.create_geo_location_check_request import CreateGeoLocationCheckRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = policy_presets_api.PolicyPresetsApi(api_client)
    create_geo_location_check_request = CreateGeoLocationCheckRequest(
        address=CreateGeoLocationCheckRequestAddress(
            country="country_example",
            state="state_example",
            zip="zip_example",
            street1="street1_example",
            street2="street2_example",
        ),
        preset_id="preset_id_example",
        policy={
            "key": None,
        },
        consolidate_via=CreateGeoLocationCheckRequestAddress(
            country="country_example",
            state="state_example",
            zip="zip_example",
            street1="street1_example",
            street2="street2_example",
        ),
    ) # CreateGeoLocationCheckRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Check whether a shipping policy ships to an address.
        api_response = api_instance.create_geo_location_check(create_geo_location_check_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PolicyPresetsApi->create_geo_location_check: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_geo_location_check_request** | **CreateGeoLocationCheckRequest**|  |

### Return type

**CreateGeoLocationCheckResponse**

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

# **create_policy_preset**
> CreatePolicyPresetResponse create_policy_preset(create_policy_preset_request)

Create a return / shipping / payment / pricing policy preset.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import policy_presets_api
from crossly.model.policy.create_policy_preset_request import CreatePolicyPresetRequest
from crossly.model.policy.create_policy_preset_response import CreatePolicyPresetResponse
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
    api_instance = policy_presets_api.PolicyPresetsApi(api_client)
    create_policy_preset_request = CreatePolicyPresetRequest(
        kind="shipping",
        name="name_example",
        policy={
            "key": None,
        },
        is_default=True,
    ) # CreatePolicyPresetRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Create a return / shipping / payment / pricing policy preset.
        api_response = api_instance.create_policy_preset(create_policy_preset_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PolicyPresetsApi->create_policy_preset: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_policy_preset_request** | **CreatePolicyPresetRequest**|  |

### Return type

**CreatePolicyPresetResponse**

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

# **create_policy_preset_duplicate**
> ListPolicyPresetsItem create_policy_preset_duplicate(id)

Copy a policy preset (\"<name> (copy)\", never the default; a pricing copy applies nowhere yet).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import policy_presets_api
from crossly.model.common.error import Error
from crossly.model.policy.list_policy_presets_item import ListPolicyPresetsItem
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = policy_presets_api.PolicyPresetsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Copy a policy preset (\"<name> (copy)\", never the default; a pricing copy applies nowhere yet).
        api_response = api_instance.create_policy_preset_duplicate(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PolicyPresetsApi->create_policy_preset_duplicate: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**ListPolicyPresetsItem**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **delete_policy_preset**
> DeletePolicyPresetResponse delete_policy_preset(id)

Delete a policy preset. Listings that used it switch to the default preset of its kind.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import policy_presets_api
from crossly.model.policy.delete_policy_preset_response import DeletePolicyPresetResponse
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
    api_instance = policy_presets_api.PolicyPresetsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Delete a policy preset. Listings that used it switch to the default preset of its kind.
        api_response = api_instance.delete_policy_preset(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PolicyPresetsApi->delete_policy_preset: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**DeletePolicyPresetResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_policy**
> GetPolicyResponse get_policy()

The store's shipping / return / payment policy presets by kind, with each kind's default (X-Storefront-Id, else the default store).

Pass a preset `id` as `policies.shippingPresetId` / `returnPresetId` / `paymentPresetId` on POST or PATCH /v1/listings (null = the marketplace's own default). A kind you omit uses `defaultPresetId`.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import policy_presets_api
from crossly.model.policy.get_policy_response import GetPolicyResponse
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
    api_instance = policy_presets_api.PolicyPresetsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # The store's shipping / return / payment policy presets by kind, with each kind's default (X-Storefront-Id, else the default store).
        api_response = api_instance.get_policy()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PolicyPresetsApi->get_policy: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetPolicyResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_policy_general**
> GetPolicyGeneralResponse get_policy_general()

Settings that fit no policy kind: vacation mode (schedule, scope, message, auto-actions).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import policy_presets_api
from crossly.model.common.error import Error
from crossly.model.policy.get_policy_general_response import GetPolicyGeneralResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = policy_presets_api.PolicyPresetsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Settings that fit no policy kind: vacation mode (schedule, scope, message, auto-actions).
        api_response = api_instance.get_policy_general()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PolicyPresetsApi->get_policy_general: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetPolicyGeneralResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_policy_preset**
> GetPolicyPresetResponse get_policy_preset(id)

One policy: its fields, how many listings use it, where it applies per platform account (use this policy / the marketplace's own setting / default for that marketplace) with what each marketplace receives, and its history.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import policy_presets_api
from crossly.model.common.error import Error
from crossly.model.policy.get_policy_preset_response import GetPolicyPresetResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = policy_presets_api.PolicyPresetsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # One policy: its fields, how many listings use it, where it applies per platform account (use this policy / the marketplace's own setting / default for that marketplace) with what each marketplace receives, and its history.
        api_response = api_instance.get_policy_preset(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PolicyPresetsApi->get_policy_preset: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetPolicyPresetResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_policy_preset_accounts**
> ListPolicyPresetAccountsResponse list_policy_preset_accounts()

The connected platform accounts a policy can apply to (\"Where this applies\").

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import policy_presets_api
from crossly.model.common.error import Error
from crossly.model.policy.list_policy_preset_accounts_response import ListPolicyPresetAccountsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = policy_presets_api.PolicyPresetsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # The connected platform accounts a policy can apply to (\"Where this applies\").
        api_response = api_instance.list_policy_preset_accounts()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PolicyPresetsApi->list_policy_preset_accounts: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListPolicyPresetAccountsResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_policy_presets**
> ListPolicyPresetsResponse list_policy_presets()

List the seller's return / shipping / payment / pricing policy presets (no kind = the three listing kinds). meta.migrationNotices lists defaults the policy migration demoted (kind still has no default).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import policy_presets_api
from crossly.model.policy.list_policy_presets_response import ListPolicyPresetsResponse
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
    api_instance = policy_presets_api.PolicyPresetsApi(api_client)
    kind = "return" # str |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # List the seller's return / shipping / payment / pricing policy presets (no kind = the three listing kinds). meta.migrationNotices lists defaults the policy migration demoted (kind still has no default).
        api_response = api_instance.list_policy_presets(kind=kind)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PolicyPresetsApi->list_policy_presets: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **kind** | **str**|  | [optional]

### Return type

**ListPolicyPresetsResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **update_policy_general**
> UpdatePolicyGeneralResponse update_policy_general(update_policy_general_request)

Save vacation mode: on now or scheduled, everywhere or chosen accounts, message, auto-actions.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import policy_presets_api
from crossly.model.common.error import Error
from crossly.model.policy.update_policy_general_response import UpdatePolicyGeneralResponse
from crossly.model.policy.update_policy_general_request import UpdatePolicyGeneralRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = policy_presets_api.PolicyPresetsApi(api_client)
    update_policy_general_request = UpdatePolicyGeneralRequest(
        vacation=UpdatePolicyGeneralRequestVacation(
            enabled=True,
            message="message_example",
            starts_at="starts_at_example",
            ends_at="ends_at_example",
            scope="all",
            accounts=[
                GetPolicyGeneralResponseVacationAccounts(
                    platform="platform_example",
                    account_slot=3.14,
                ),
            ],
            actions=UpdatePolicyGeneralRequestVacationActions(
                close_shop=True,
                pause_automations=True,
                auto_reply=True,
                push_to_marketplaces=True,
            ),
        ),
    ) # UpdatePolicyGeneralRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Save vacation mode: on now or scheduled, everywhere or chosen accounts, message, auto-actions.
        api_response = api_instance.update_policy_general(update_policy_general_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PolicyPresetsApi->update_policy_general: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_policy_general_request** | **UpdatePolicyGeneralRequest**|  |

### Return type

**UpdatePolicyGeneralResponse**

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

# **update_policy_preset**
> CreatePolicyPresetResponse update_policy_preset(id, update_policy_preset_request)

Update a policy preset.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import policy_presets_api
from crossly.model.policy.create_policy_preset_response import CreatePolicyPresetResponse
from crossly.model.policy.update_policy_preset_request import UpdatePolicyPresetRequest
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
    api_instance = policy_presets_api.PolicyPresetsApi(api_client)
    id = "id_example" # str | 
    update_policy_preset_request = UpdatePolicyPresetRequest(
        name="name_example",
        policy={
            "key": None,
        },
        is_default=True,
    ) # UpdatePolicyPresetRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Update a policy preset.
        api_response = api_instance.update_policy_preset(id, update_policy_preset_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PolicyPresetsApi->update_policy_preset: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_policy_preset_request** | **UpdatePolicyPresetRequest**|  |

### Return type

**CreatePolicyPresetResponse**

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

# **update_policy_preset_application**
> UpdatePolicyPresetApplicationResponse update_policy_preset_application(id, update_policy_preset_application_request)

Replace where a policy applies: per platform account, push (use this policy), marketplace (the marketplace's own setting, optionally an eBay business policy id) or off (pricing), and isDefault (default for that marketplace).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import policy_presets_api
from crossly.model.policy.update_policy_preset_application_request import UpdatePolicyPresetApplicationRequest
from crossly.model.common.error import Error
from crossly.model.policy.update_policy_preset_application_response import UpdatePolicyPresetApplicationResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = policy_presets_api.PolicyPresetsApi(api_client)
    id = "id_example" # str | 
    update_policy_preset_application_request = UpdatePolicyPresetApplicationRequest(
        applications=[
            UpdatePolicyPresetApplicationRequestApplications(
                platform="platform_example",
                mode="marketplace",
                account_slot=3.14,
                connection_id="connection_id_example",
                is_default=True,
                marketplace_policy_id="marketplace_policy_id_example",
                marketplace_policy_name="marketplace_policy_name_example",
            ),
        ],
    ) # UpdatePolicyPresetApplicationRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Replace where a policy applies: per platform account, push (use this policy), marketplace (the marketplace's own setting, optionally an eBay business policy id) or off (pricing), and isDefault (default for that marketplace).
        api_response = api_instance.update_policy_preset_application(id, update_policy_preset_application_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling PolicyPresetsApi->update_policy_preset_application: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_policy_preset_application_request** | **UpdatePolicyPresetApplicationRequest**|  |

### Return type

**UpdatePolicyPresetApplicationResponse**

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

