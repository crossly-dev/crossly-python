# crossly.AccountsApi

All URIs are relative to *https://crossly.net/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_account**](AccountsApi.md#create_account) | **POST** /v1/accounts | Connect a new platform account (kicks off OAuth or extension handshake).
[**create_connection_cardnexus_api_key**](AccountsApi.md#create_connection_cardnexus_api_key) | **POST** /v1/connections/cardnexus/api-key | Connect CardNexus with a personal API key (validated live before it is stored).
[**create_connection_ebay_business_policy_turn_on**](AccountsApi.md#create_connection_ebay_business_policy_turn_on) | **POST** /v1/connections/{accountId}/ebay-business-policies/turn-on | Turn on eBay Business Policies for an eBay account: opts it in (eBay can take up to 24 h), then Crossly sets up shipping, return and payment policies and publishes the listings that were waiting. Already on: no change.
[**create_connection_email_check**](AccountsApi.md#create_connection_email_check) | **POST** /v1/connections/email/{id}/check | Check an email connection now: sign in to it live (IMAP login, or a working Gmail / Outlook token) and, when that works and it is not paused, scan it straight away. data.ok false carries a plain reason.
[**create_connection_email_imap**](AccountsApi.md#create_connection_email_imap) | **POST** /v1/connections/email/imap | Add an IMAP mailbox. The sign-in is verified before it is saved; most providers need an app password. watchedPlatforms picks the marketplaces it is read for (null &#x3D; all).
[**create_connection_email_imap_test**](AccountsApi.md#create_connection_email_imap_test) | **POST** /v1/connections/email/imap/test | Check IMAP credentials without saving them. A failure is a 400 with a plain reason.
[**create_connection_lightspeed_x_token**](AccountsApi.md#create_connection_lightspeed_x_token) | **POST** /v1/connections/lightspeed_x/token | Connect Lightspeed X-Series with a personal token (Setup → Personal tokens, Plus plan) and the store prefix.
[**create_connection_setting_action**](AccountsApi.md#create_connection_setting_action) | **POST** /v1/connections/{accountId}/settings/{panelId}/actions/{actionId} | Run a settings panel&#39;s action (sync_business_policies: import the eBay account&#39;s business policies as Crossly policies).
[**create_connection_store_attach**](AccountsApi.md#create_connection_store_attach) | **POST** /v1/connections/stores/attach | Let this store (X-Storefront-Id) use one of your marketplace accounts.
[**create_connection_store_copy**](AccountsApi.md#create_connection_store_copy) | **POST** /v1/connections/stores/copy | Let several of your stores use a marketplace account at once.
[**create_connection_store_detach**](AccountsApi.md#create_connection_store_detach) | **POST** /v1/connections/stores/detach | Stop this store using a marketplace account. The account stays connected for your other stores.
[**create_platform_account_connect**](AccountsApi.md#create_platform_account_connect) | **POST** /v1/platform-accounts/{platform}/connect | Revive or initiate connection for a cookie platform.
[**create_platform_account_disconnect**](AccountsApi.md#create_platform_account_disconnect) | **POST** /v1/platform-accounts/{platform}/disconnect | Disconnect every account of a platform (archives the rows and deletes their stored sessions).
[**create_platform_account_history_import**](AccountsApi.md#create_platform_account_history_import) | **POST** /v1/platform-accounts/{platform}/history-import | Set how far back to backfill order history + active listings for a platform account (or every pending account of the platform), and run it now.
[**create_platform_account_refresh_status**](AccountsApi.md#create_platform_account_refresh_status) | **POST** /v1/platform-accounts/refresh-status | Run on-demand healthchecks across cookie accounts.
[**delete_account**](AccountsApi.md#delete_account) | **DELETE** /v1/accounts/{id} | Disconnect a platform account.
[**delete_connection_by_id**](AccountsApi.md#delete_connection_by_id) | **DELETE** /v1/connections/by-id/{id} | Disconnect a specific OAuth connection by id.
[**delete_connection_email**](AccountsApi.md#delete_connection_email) | **DELETE** /v1/connections/email/{id} | Disconnect an email connection.
[**delete_connection_email_imap**](AccountsApi.md#delete_connection_email_imap) | **DELETE** /v1/connections/email/imap/{id} | Disconnect an email connection.
[**delete_connection_own_app**](AccountsApi.md#delete_connection_own_app) | **DELETE** /v1/connections/own-apps/{platform} | Remove your own developer app for a marketplace; the connections it authorized are switched off.
[**get_channel_account_history_import**](AccountsApi.md#get_channel_account_history_import) | **GET** /v1/channel-accounts/{accountId}/history-import | Get one platform account&#39;s order-history import window (how far back its past sales and active listings import): days null &#x3D; All time, 0 &#x3D; None, N &#x3D; the last N days; chosen&#x3D;false &#x3D; never chosen.
[**get_connection_ebay_business_policy**](AccountsApi.md#get_connection_ebay_business_policy) | **GET** /v1/connections/{accountId}/ebay-business-policies | Whether an eBay account uses Business Policies (off, turning_on, on), and the publishes waiting for them.
[**get_connection_email**](AccountsApi.md#get_connection_email) | **GET** /v1/connections/email/{id} | One email connection: health, last scan, the marketplaces it watches and its 7-day counts.
[**get_connection_extension_online**](AccountsApi.md#get_connection_extension_online) | **GET** /v1/connections/extension-online | Check if the browser extension is online.
[**get_connection_policy_management_option**](AccountsApi.md#get_connection_policy_management_option) | **GET** /v1/connections/policy-management/{connectionId}/options/{source} | List the live options a marketplace policy field offers (e.g. Allegro delivery methods).
[**get_connection_setting**](AccountsApi.md#get_connection_setting) | **GET** /v1/connections/{accountId}/settings/{panelId} | One of a marketplace account&#39;s settings panels: every field&#39;s saved value, else its default.
[**get_connection_store**](AccountsApi.md#get_connection_store) | **GET** /v1/connections/stores | Your stores and which marketplace accounts each may use (its default per platform, and the store each account was connected from).
[**get_oauth_init**](AccountsApi.md#get_oauth_init) | **GET** /v1/oauth/{platform}/init | Return the OAuth authorize URL for an API-track platform.
[**get_platform_limit**](AccountsApi.md#get_platform_limit) | **GET** /v1/platforms/limits | eBay free-tier + Etsy fees aggregate.
[**list_accounts**](AccountsApi.md#list_accounts) | **GET** /v1/accounts | List your connected platform accounts.
[**list_connection_email**](AccountsApi.md#list_connection_email) | **GET** /v1/connections/email | List email connections (mailboxes Crossly reads marketplace email from).
[**list_connection_email_emails**](AccountsApi.md#list_connection_email_emails) | **GET** /v1/connections/email/{id}/emails | An email connection&#39;s inbox: the marketplace emails Crossly picked up from it and what it did with each, newest first. Filter by platform, type, matched/unmatched and date; page with next_cursor.
[**list_connection_health**](AccountsApi.md#list_connection_health) | **GET** /v1/connections/health | Each marketplace account with its expiry forecast and what depends on it (automations, detection rules, listings at risk).
[**list_connection_own_apps**](AccountsApi.md#list_connection_own_apps) | **GET** /v1/connections/own-apps | List the marketplaces you can connect with your own developer app, and what you&#39;ve saved.
[**list_connection_policy_management**](AccountsApi.md#list_connection_policy_management) | **GET** /v1/connections/policy-management | List eBay and Etsy accounts with whether Crossly manages their policies.
[**list_connections**](AccountsApi.md#list_connections) | **GET** /v1/connections | List OAuth-connected API platforms, each flagged with whether this store (X-Storefront-Id) uses it.
[**list_platforms**](AccountsApi.md#list_platforms) | **GET** /v1/platforms | List marketplaces with their availability (connect, own_app, coming_soon) and capability chips.
[**update_channel_account_history_import**](AccountsApi.md#update_channel_account_history_import) | **PUT** /v1/channel-accounts/{accountId}/history-import | Set one platform account&#39;s order-history import window (how far back its past sales and active listings import). Runs the one-time backfill now when the account has not had it yet.
[**update_connection_email**](AccountsApi.md#update_connection_email) | **PATCH** /v1/connections/email/{id} | Change an email connection: label, watchedPlatforms (null &#x3D; every marketplace), isActive (false pauses it), or an IMAP server / username / password (the sign-in is verified first).
[**update_connection_email_imap**](AccountsApi.md#update_connection_email_imap) | **PATCH** /v1/connections/email/imap/{id} | Change an email connection: label, watchedPlatforms (null &#x3D; every marketplace), isActive (false pauses it), or an IMAP server / username / password (the sign-in is verified first).
[**update_connection_own_app**](AccountsApi.md#update_connection_own_app) | **PUT** /v1/connections/own-apps/{platform} | Save your own developer app for a marketplace (client id, secret and any required parameters).
[**update_connection_policy_management**](AccountsApi.md#update_connection_policy_management) | **PUT** /v1/connections/policy-management/{connectionId} | Turn Crossly policy management on or off for one eBay or Etsy account.
[**update_connection_setting**](AccountsApi.md#update_connection_setting) | **PATCH** /v1/connections/{accountId}/settings/{panelId} | Change some fields of a marketplace account&#39;s settings panel (null puts a field back to its default).
[**update_platform_preference**](AccountsApi.md#update_platform_preference) | **PATCH** /v1/platforms/{platform}/preferences | Update per-platform connection preferences.


# **create_account**
> CreateAccountResponse create_account(create_account_request)

Connect a new platform account (kicks off OAuth or extension handshake).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.account.create_account_request import CreateAccountRequest
from crossly.model.common.error import Error
from crossly.model.account.create_account_response import CreateAccountResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = accounts_api.AccountsApi(api_client)
    create_account_request = CreateAccountRequest(
        platform="platform_example",
        label="label_example",
        accept_overage=True,
    ) # CreateAccountRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Connect a new platform account (kicks off OAuth or extension handshake).
        api_response = api_instance.create_account(create_account_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->create_account: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_account_request** | **CreateAccountRequest**|  |

### Return type

**CreateAccountResponse**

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

# **create_connection_cardnexus_api_key**
> CreateConnectionCardnexusApiKeyResponse create_connection_cardnexus_api_key(update_web3_marketplace_key_request)

Connect CardNexus with a personal API key (validated live before it is stored).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.connection.create_connection_cardnexus_api_key_response import CreateConnectionCardnexusApiKeyResponse
from crossly.model.common.error import Error
from crossly.model.web3.update_web3_marketplace_key_request import UpdateWeb3MarketplaceKeyRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = accounts_api.AccountsApi(api_client)
    update_web3_marketplace_key_request = UpdateWeb3MarketplaceKeyRequest(
        api_key="api_key_example",
    ) # UpdateWeb3MarketplaceKeyRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Connect CardNexus with a personal API key (validated live before it is stored).
        api_response = api_instance.create_connection_cardnexus_api_key(update_web3_marketplace_key_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->create_connection_cardnexus_api_key: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_web3_marketplace_key_request** | **UpdateWeb3MarketplaceKeyRequest**|  |

### Return type

**CreateConnectionCardnexusApiKeyResponse**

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

# **create_connection_ebay_business_policy_turn_on**
> GetConnectionEbayBusinessPolicyResponse create_connection_ebay_business_policy_turn_on(account_id)

Turn on eBay Business Policies for an eBay account: opts it in (eBay can take up to 24 h), then Crossly sets up shipping, return and payment policies and publishes the listings that were waiting. Already on: no change.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.connection.get_connection_ebay_business_policy_response import GetConnectionEbayBusinessPolicyResponse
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
    api_instance = accounts_api.AccountsApi(api_client)
    account_id = "accountId_example" # str | The eBay OAuth connection id (GET /v1/connections).

    # example passing only required values which don't have defaults set
    try:
        # Turn on eBay Business Policies for an eBay account: opts it in (eBay can take up to 24 h), then Crossly sets up shipping, return and payment policies and publishes the listings that were waiting. Already on: no change.
        api_response = api_instance.create_connection_ebay_business_policy_turn_on(account_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->create_connection_ebay_business_policy_turn_on: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **account_id** | **str**| The eBay OAuth connection id (GET /v1/connections). |

### Return type

**GetConnectionEbayBusinessPolicyResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_connection_email_check**
> CreateConnectionEmailCheckResponse create_connection_email_check(id)

Check an email connection now: sign in to it live (IMAP login, or a working Gmail / Outlook token) and, when that works and it is not paused, scan it straight away. data.ok false carries a plain reason.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.connection.create_connection_email_check_response import CreateConnectionEmailCheckResponse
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
    api_instance = accounts_api.AccountsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Check an email connection now: sign in to it live (IMAP login, or a working Gmail / Outlook token) and, when that works and it is not paused, scan it straight away. data.ok false carries a plain reason.
        api_response = api_instance.create_connection_email_check(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->create_connection_email_check: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**CreateConnectionEmailCheckResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_connection_email_imap**
> CreateConnectionEmailImapResponse create_connection_email_imap(create_connection_email_imap_request)

Add an IMAP mailbox. The sign-in is verified before it is saved; most providers need an app password. watchedPlatforms picks the marketplaces it is read for (null = all).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.connection.create_connection_email_imap_request import CreateConnectionEmailImapRequest
from crossly.model.common.error import Error
from crossly.model.connection.create_connection_email_imap_response import CreateConnectionEmailImapResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = accounts_api.AccountsApi(api_client)
    create_connection_email_imap_request = CreateConnectionEmailImapRequest(
        host="host_example",
        port=993,
        username="username_example",
        password="password_example",
        preset="preset_example",
        label="label_example",
        watched_platforms=[
            CreateConnectionEmailImapRequestWatchedPlatformsItem("ebay"),
        ],
    ) # CreateConnectionEmailImapRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Add an IMAP mailbox. The sign-in is verified before it is saved; most providers need an app password. watchedPlatforms picks the marketplaces it is read for (null = all).
        api_response = api_instance.create_connection_email_imap(create_connection_email_imap_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->create_connection_email_imap: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_connection_email_imap_request** | **CreateConnectionEmailImapRequest**|  |

### Return type

**CreateConnectionEmailImapResponse**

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

# **create_connection_email_imap_test**
> CreateConnectionEmailImapTestResponse create_connection_email_imap_test(create_connection_email_imap_test_request)

Check IMAP credentials without saving them. A failure is a 400 with a plain reason.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.common.error import Error
from crossly.model.connection.create_connection_email_imap_test_response import CreateConnectionEmailImapTestResponse
from crossly.model.connection.create_connection_email_imap_test_request import CreateConnectionEmailImapTestRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = accounts_api.AccountsApi(api_client)
    create_connection_email_imap_test_request = CreateConnectionEmailImapTestRequest(
        host="host_example",
        port=993,
        username="username_example",
        password="password_example",
    ) # CreateConnectionEmailImapTestRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Check IMAP credentials without saving them. A failure is a 400 with a plain reason.
        api_response = api_instance.create_connection_email_imap_test(create_connection_email_imap_test_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->create_connection_email_imap_test: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_connection_email_imap_test_request** | **CreateConnectionEmailImapTestRequest**|  |

### Return type

**CreateConnectionEmailImapTestResponse**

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

# **create_connection_lightspeed_x_token**
> CreateConnectionLightspeedXTokenResponse create_connection_lightspeed_x_token(create_connection_lightspeed_x_token_request)

Connect Lightspeed X-Series with a personal token (Setup → Personal tokens, Plus plan) and the store prefix.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.connection.create_connection_lightspeed_x_token_response import CreateConnectionLightspeedXTokenResponse
from crossly.model.connection.create_connection_lightspeed_x_token_request import CreateConnectionLightspeedXTokenRequest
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
    api_instance = accounts_api.AccountsApi(api_client)
    create_connection_lightspeed_x_token_request = CreateConnectionLightspeedXTokenRequest(
        domain_prefix="domain_prefix_example",
        access_token="access_token_example",
    ) # CreateConnectionLightspeedXTokenRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Connect Lightspeed X-Series with a personal token (Setup → Personal tokens, Plus plan) and the store prefix.
        api_response = api_instance.create_connection_lightspeed_x_token(create_connection_lightspeed_x_token_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->create_connection_lightspeed_x_token: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_connection_lightspeed_x_token_request** | **CreateConnectionLightspeedXTokenRequest**|  |

### Return type

**CreateConnectionLightspeedXTokenResponse**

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

# **create_connection_setting_action**
> CreateConnectionSettingActionResponse create_connection_setting_action(account_id, panel_id, )

Run a settings panel's action (sync_business_policies: import the eBay account's business policies as Crossly policies).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.common.error import Error
from crossly.model.connection.create_connection_setting_action_response import CreateConnectionSettingActionResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = accounts_api.AccountsApi(api_client)
    account_id = "accountId_example" # str | A marketplace account id (browser-session account or OAuth / key connection).
    panel_id = "offer_defaults" # str | The settings panel; which ones an account has depends on its marketplace.

    # example passing only required values which don't have defaults set
    try:
        # Run a settings panel's action (sync_business_policies: import the eBay account's business policies as Crossly policies).
        api_response = api_instance.create_connection_setting_action(account_id, panel_id, )
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->create_connection_setting_action: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **account_id** | **str**| A marketplace account id (browser-session account or OAuth / key connection). |
 **panel_id** | **str**| The settings panel; which ones an account has depends on its marketplace. |
 **action_id** | **str**|  | defaults to "sync_business_policies"

### Return type

**CreateConnectionSettingActionResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_connection_store_attach**
> CreateConnectionStoreAttachResponse create_connection_store_attach()

Let this store (X-Storefront-Id) use one of your marketplace accounts.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.common.error import Error
from crossly.model.connection.create_connection_store_attach_response import CreateConnectionStoreAttachResponse
from crossly.model.connection.create_connection_store_attach_request import CreateConnectionStoreAttachRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = accounts_api.AccountsApi(api_client)
    create_connection_store_attach_request = CreateConnectionStoreAttachRequest(
        kind="cookie",
        connection_id="connection_id_example",
        storefront_id="storefront_id_example",
    ) # CreateConnectionStoreAttachRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Let this store (X-Storefront-Id) use one of your marketplace accounts.
        api_response = api_instance.create_connection_store_attach(create_connection_store_attach_request=create_connection_store_attach_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->create_connection_store_attach: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_connection_store_attach_request** | **CreateConnectionStoreAttachRequest**|  | [optional]

### Return type

**CreateConnectionStoreAttachResponse**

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

# **create_connection_store_copy**
> CreateConnectionStoreCopyResponse create_connection_store_copy()

Let several of your stores use a marketplace account at once.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.common.error import Error
from crossly.model.connection.create_connection_store_copy_request import CreateConnectionStoreCopyRequest
from crossly.model.connection.create_connection_store_copy_response import CreateConnectionStoreCopyResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = accounts_api.AccountsApi(api_client)
    create_connection_store_copy_request = CreateConnectionStoreCopyRequest(
        kind="cookie",
        connection_id="connection_id_example",
        storefront_ids=[
            "storefront_ids_example",
        ],
    ) # CreateConnectionStoreCopyRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Let several of your stores use a marketplace account at once.
        api_response = api_instance.create_connection_store_copy(create_connection_store_copy_request=create_connection_store_copy_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->create_connection_store_copy: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_connection_store_copy_request** | **CreateConnectionStoreCopyRequest**|  | [optional]

### Return type

**CreateConnectionStoreCopyResponse**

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

# **create_connection_store_detach**
> CreateConnectionStoreDetachResponse create_connection_store_detach()

Stop this store using a marketplace account. The account stays connected for your other stores.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.connection.create_connection_store_detach_response import CreateConnectionStoreDetachResponse
from crossly.model.common.error import Error
from crossly.model.connection.create_connection_store_attach_request import CreateConnectionStoreAttachRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = accounts_api.AccountsApi(api_client)
    create_connection_store_attach_request = CreateConnectionStoreAttachRequest(
        kind="cookie",
        connection_id="connection_id_example",
        storefront_id="storefront_id_example",
    ) # CreateConnectionStoreAttachRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Stop this store using a marketplace account. The account stays connected for your other stores.
        api_response = api_instance.create_connection_store_detach(create_connection_store_attach_request=create_connection_store_attach_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->create_connection_store_detach: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_connection_store_attach_request** | **CreateConnectionStoreAttachRequest**|  | [optional]

### Return type

**CreateConnectionStoreDetachResponse**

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

# **create_platform_account_connect**
> CreatePlatformAccountConnectResponse create_platform_account_connect(platform)

Revive or initiate connection for a cookie platform.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.platform.create_platform_account_connect_request import CreatePlatformAccountConnectRequest
from crossly.model.common.error import Error
from crossly.model.platform.create_platform_account_connect_response import CreatePlatformAccountConnectResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = accounts_api.AccountsApi(api_client)
    platform = "platform_example" # str | 
    create_platform_account_connect_request = CreatePlatformAccountConnectRequest(
        account_id="account_id_example",
    ) # CreatePlatformAccountConnectRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Revive or initiate connection for a cookie platform.
        api_response = api_instance.create_platform_account_connect(platform)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->create_platform_account_connect: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Revive or initiate connection for a cookie platform.
        api_response = api_instance.create_platform_account_connect(platform, create_platform_account_connect_request=create_platform_account_connect_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->create_platform_account_connect: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **platform** | **str**|  |
 **create_platform_account_connect_request** | **CreatePlatformAccountConnectRequest**|  | [optional]

### Return type

**CreatePlatformAccountConnectResponse**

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

# **create_platform_account_disconnect**
> CreatePlatformAccountDisconnectResponse create_platform_account_disconnect(platform)

Disconnect every account of a platform (archives the rows and deletes their stored sessions).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.platform.create_platform_account_disconnect_response import CreatePlatformAccountDisconnectResponse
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
    api_instance = accounts_api.AccountsApi(api_client)
    platform = "platform_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Disconnect every account of a platform (archives the rows and deletes their stored sessions).
        api_response = api_instance.create_platform_account_disconnect(platform)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->create_platform_account_disconnect: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **platform** | **str**|  |

### Return type

**CreatePlatformAccountDisconnectResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_platform_account_history_import**
> CreatePlatformAccountHistoryImportResponse create_platform_account_history_import(platform, create_platform_account_history_import_request)

Set how far back to backfill order history + active listings for a platform account (or every pending account of the platform), and run it now.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.common.error import Error
from crossly.model.platform.create_platform_account_history_import_request import CreatePlatformAccountHistoryImportRequest
from crossly.model.platform.create_platform_account_history_import_response import CreatePlatformAccountHistoryImportResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = accounts_api.AccountsApi(api_client)
    platform = "platform_example" # str | 
    create_platform_account_history_import_request = CreatePlatformAccountHistoryImportRequest(
        days=1,
        account_id="account_id_example",
    ) # CreatePlatformAccountHistoryImportRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Set how far back to backfill order history + active listings for a platform account (or every pending account of the platform), and run it now.
        api_response = api_instance.create_platform_account_history_import(platform, create_platform_account_history_import_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->create_platform_account_history_import: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **platform** | **str**|  |
 **create_platform_account_history_import_request** | **CreatePlatformAccountHistoryImportRequest**|  |

### Return type

**CreatePlatformAccountHistoryImportResponse**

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

# **create_platform_account_refresh_status**
> CreatePlatformAccountRefreshStatusResponse create_platform_account_refresh_status()

Run on-demand healthchecks across cookie accounts.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.common.error import Error
from crossly.model.platform.create_platform_account_refresh_status_response import CreatePlatformAccountRefreshStatusResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = accounts_api.AccountsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Run on-demand healthchecks across cookie accounts.
        api_response = api_instance.create_platform_account_refresh_status()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->create_platform_account_refresh_status: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**CreatePlatformAccountRefreshStatusResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **delete_account**
> OkResponse delete_account(id)

Disconnect a platform account.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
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
    api_instance = accounts_api.AccountsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Disconnect a platform account.
        api_response = api_instance.delete_account(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->delete_account: %s\n" % e)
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

# **delete_connection_by_id**
> SuccessResponse delete_connection_by_id(id)

Disconnect a specific OAuth connection by id.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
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
    api_instance = accounts_api.AccountsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Disconnect a specific OAuth connection by id.
        api_response = api_instance.delete_connection_by_id(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->delete_connection_by_id: %s\n" % e)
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

# **delete_connection_email**
> DeleteConnectionEmailResponse delete_connection_email(id)

Disconnect an email connection.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.common.error import Error
from crossly.model.connection.delete_connection_email_response import DeleteConnectionEmailResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = accounts_api.AccountsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Disconnect an email connection.
        api_response = api_instance.delete_connection_email(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->delete_connection_email: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**DeleteConnectionEmailResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **delete_connection_email_imap**
> DeleteConnectionEmailResponse delete_connection_email_imap(id)

Disconnect an email connection.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.common.error import Error
from crossly.model.connection.delete_connection_email_response import DeleteConnectionEmailResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = accounts_api.AccountsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Disconnect an email connection.
        api_response = api_instance.delete_connection_email_imap(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->delete_connection_email_imap: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**DeleteConnectionEmailResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **delete_connection_own_app**
> DeleteConnectionOwnAppResponse delete_connection_own_app(platform)

Remove your own developer app for a marketplace; the connections it authorized are switched off.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.connection.delete_connection_own_app_response import DeleteConnectionOwnAppResponse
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
    api_instance = accounts_api.AccountsApi(api_client)
    platform = "platform_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Remove your own developer app for a marketplace; the connections it authorized are switched off.
        api_response = api_instance.delete_connection_own_app(platform)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->delete_connection_own_app: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **platform** | **str**|  |

### Return type

**DeleteConnectionOwnAppResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_channel_account_history_import**
> GetChannelAccountHistoryImportResponse get_channel_account_history_import(account_id)

Get one platform account's order-history import window (how far back its past sales and active listings import): days null = All time, 0 = None, N = the last N days; chosen=false = never chosen.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.channel.get_channel_account_history_import_response import GetChannelAccountHistoryImportResponse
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
    api_instance = accounts_api.AccountsApi(api_client)
    account_id = "accountId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Get one platform account's order-history import window (how far back its past sales and active listings import): days null = All time, 0 = None, N = the last N days; chosen=false = never chosen.
        api_response = api_instance.get_channel_account_history_import(account_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->get_channel_account_history_import: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **account_id** | **str**|  |

### Return type

**GetChannelAccountHistoryImportResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_connection_ebay_business_policy**
> GetConnectionEbayBusinessPolicyResponse get_connection_ebay_business_policy(account_id)

Whether an eBay account uses Business Policies (off, turning_on, on), and the publishes waiting for them.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.connection.get_connection_ebay_business_policy_response import GetConnectionEbayBusinessPolicyResponse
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
    api_instance = accounts_api.AccountsApi(api_client)
    account_id = "accountId_example" # str | The eBay OAuth connection id (GET /v1/connections).

    # example passing only required values which don't have defaults set
    try:
        # Whether an eBay account uses Business Policies (off, turning_on, on), and the publishes waiting for them.
        api_response = api_instance.get_connection_ebay_business_policy(account_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->get_connection_ebay_business_policy: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **account_id** | **str**| The eBay OAuth connection id (GET /v1/connections). |

### Return type

**GetConnectionEbayBusinessPolicyResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_connection_email**
> GetConnectionEmailResponse get_connection_email(id)

One email connection: health, last scan, the marketplaces it watches and its 7-day counts.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.connection.get_connection_email_response import GetConnectionEmailResponse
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
    api_instance = accounts_api.AccountsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # One email connection: health, last scan, the marketplaces it watches and its 7-day counts.
        api_response = api_instance.get_connection_email(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->get_connection_email: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetConnectionEmailResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_connection_extension_online**
> GetConnectionExtensionOnlineResponse get_connection_extension_online()

Check if the browser extension is online.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.connection.get_connection_extension_online_response import GetConnectionExtensionOnlineResponse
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
    api_instance = accounts_api.AccountsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Check if the browser extension is online.
        api_response = api_instance.get_connection_extension_online()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->get_connection_extension_online: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetConnectionExtensionOnlineResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_connection_policy_management_option**
> GetConnectionPolicyManagementOptionResponse get_connection_policy_management_option(connection_id, source)

List the live options a marketplace policy field offers (e.g. Allegro delivery methods).

For one of your managed connections, the choices a preset's `platformFields` picker offers, from the marketplace (`source` is the field's `optionsSource`, e.g. `delivery-methods`). An unknown connection or source is a 404.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.connection.get_connection_policy_management_option_response import GetConnectionPolicyManagementOptionResponse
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
    api_instance = accounts_api.AccountsApi(api_client)
    connection_id = "connectionId_example" # str | 
    source = "source_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # List the live options a marketplace policy field offers (e.g. Allegro delivery methods).
        api_response = api_instance.get_connection_policy_management_option(connection_id, source)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->get_connection_policy_management_option: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **connection_id** | **str**|  |
 **source** | **str**|  |

### Return type

**GetConnectionPolicyManagementOptionResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_connection_setting**
> GetConnectionSettingResponse get_connection_setting(account_id, panel_id)

One of a marketplace account's settings panels: every field's saved value, else its default.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.common.error import Error
from crossly.model.connection.get_connection_setting_response import GetConnectionSettingResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = accounts_api.AccountsApi(api_client)
    account_id = "accountId_example" # str | A marketplace account id (browser-session account or OAuth / key connection).
    panel_id = "offer_defaults" # str | The settings panel; which ones an account has depends on its marketplace.

    # example passing only required values which don't have defaults set
    try:
        # One of a marketplace account's settings panels: every field's saved value, else its default.
        api_response = api_instance.get_connection_setting(account_id, panel_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->get_connection_setting: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **account_id** | **str**| A marketplace account id (browser-session account or OAuth / key connection). |
 **panel_id** | **str**| The settings panel; which ones an account has depends on its marketplace. |

### Return type

**GetConnectionSettingResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_connection_store**
> GetConnectionStoreResponse get_connection_store()

Your stores and which marketplace accounts each may use (its default per platform, and the store each account was connected from).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.common.error import Error
from crossly.model.connection.get_connection_store_response import GetConnectionStoreResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = accounts_api.AccountsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your stores and which marketplace accounts each may use (its default per platform, and the store each account was connected from).
        api_response = api_instance.get_connection_store()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->get_connection_store: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetConnectionStoreResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_oauth_init**
> GetOauthInitResponse get_oauth_init(platform)

Return the OAuth authorize URL for an API-track platform.

Most platforms return `{ url }` (Shopify, Etsy, Amazon and the other marketplaces Atlas Connections connects: the URL Atlas returns for this seller). Bonanza adds `{ oneShot: true }`. WooCommerce requires `?siteUrl=...`. Walmart (and CardNexus before its approval link) returns `{ status: \"own_credentials\", connectWith, docsUrl, message }`: connect with your own keys. An own_app marketplace (GET /api/v1/platforms) needs your app saved first (PUT /api/v1/connections/own-apps/:platform), else 400 own_app_required.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.common.error import Error
from crossly.model.common.get_oauth_init_response import GetOauthInitResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = accounts_api.AccountsApi(api_client)
    platform = "platform_example" # str | 
    shop = "shop_example" # str |  (optional)
    region = "region_example" # str |  (optional)
    site_url = "siteUrl_example" # str |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Return the OAuth authorize URL for an API-track platform.
        api_response = api_instance.get_oauth_init(platform)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->get_oauth_init: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Return the OAuth authorize URL for an API-track platform.
        api_response = api_instance.get_oauth_init(platform, shop=shop, region=region, site_url=site_url)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->get_oauth_init: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **platform** | **str**|  |
 **shop** | **str**|  | [optional]
 **region** | **str**|  | [optional]
 **site_url** | **str**|  | [optional]

### Return type

**GetOauthInitResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_platform_limit**
> GetPlatformLimitResponse get_platform_limit()

eBay free-tier + Etsy fees aggregate.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.common.error import Error
from crossly.model.platform.get_platform_limit_response import GetPlatformLimitResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = accounts_api.AccountsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # eBay free-tier + Etsy fees aggregate.
        api_response = api_instance.get_platform_limit()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->get_platform_limit: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetPlatformLimitResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_accounts**
> ListAccountsResponse list_accounts()

List your connected platform accounts.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.account.list_accounts_response import ListAccountsResponse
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
    api_instance = accounts_api.AccountsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # List your connected platform accounts.
        api_response = api_instance.list_accounts()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->list_accounts: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListAccountsResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_connection_email**
> ListConnectionEmailResponse list_connection_email()

List email connections (mailboxes Crossly reads marketplace email from).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.common.error import Error
from crossly.model.connection.list_connection_email_response import ListConnectionEmailResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = accounts_api.AccountsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # List email connections (mailboxes Crossly reads marketplace email from).
        api_response = api_instance.list_connection_email()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->list_connection_email: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListConnectionEmailResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_connection_email_emails**
> ListConnectionEmailEmailsResponse list_connection_email_emails(id)

An email connection's inbox: the marketplace emails Crossly picked up from it and what it did with each, newest first. Filter by platform, type, matched/unmatched and date; page with next_cursor.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.connection.list_connection_email_emails_response import ListConnectionEmailEmailsResponse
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
    api_instance = accounts_api.AccountsApi(api_client)
    id = "id_example" # str | 
    q = "q_example" # str |  (optional)
    platform = "platform_example" # str |  (optional)
    type = "sale" # str |  (optional)
    match = "matched" # str |  (optional)
    _from = dateutil_parser('1970-01-01').date() # date |  (optional)
    to = dateutil_parser('1970-01-01').date() # date |  (optional)
    cursor = "cursor_example" # str |  (optional)
    limit = 25 # int |  (optional) if omitted the server will use the default value of 25

    # example passing only required values which don't have defaults set
    try:
        # An email connection's inbox: the marketplace emails Crossly picked up from it and what it did with each, newest first. Filter by platform, type, matched/unmatched and date; page with next_cursor.
        api_response = api_instance.list_connection_email_emails(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->list_connection_email_emails: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # An email connection's inbox: the marketplace emails Crossly picked up from it and what it did with each, newest first. Filter by platform, type, matched/unmatched and date; page with next_cursor.
        api_response = api_instance.list_connection_email_emails(id, q=q, platform=platform, type=type, match=match, _from=_from, to=to, cursor=cursor, limit=limit)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->list_connection_email_emails: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **q** | **str**|  | [optional]
 **platform** | **str**|  | [optional]
 **type** | **str**|  | [optional]
 **match** | **str**|  | [optional]
 **_from** | **date**|  | [optional]
 **to** | **date**|  | [optional]
 **cursor** | **str**|  | [optional]
 **limit** | **int**|  | [optional] if omitted the server will use the default value of 25

### Return type

**ListConnectionEmailEmailsResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_connection_health**
> ListConnectionHealthResponse list_connection_health()

Each marketplace account with its expiry forecast and what depends on it (automations, detection rules, listings at risk).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.common.error import Error
from crossly.model.connection.list_connection_health_response import ListConnectionHealthResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = accounts_api.AccountsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Each marketplace account with its expiry forecast and what depends on it (automations, detection rules, listings at risk).
        api_response = api_instance.list_connection_health()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->list_connection_health: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListConnectionHealthResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_connection_own_apps**
> ListConnectionOwnAppsResponse list_connection_own_apps()

List the marketplaces you can connect with your own developer app, and what you've saved.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.common.error import Error
from crossly.model.connection.list_connection_own_apps_response import ListConnectionOwnAppsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = accounts_api.AccountsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # List the marketplaces you can connect with your own developer app, and what you've saved.
        api_response = api_instance.list_connection_own_apps()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->list_connection_own_apps: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListConnectionOwnAppsResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_connection_policy_management**
> ListConnectionPolicyManagementResponse list_connection_policy_management()

List eBay and Etsy accounts with whether Crossly manages their policies.

One row per connected eBay or Etsy account: `eligible` (eBay only on EBAY_US), `managed` (Crossly keeps its policies / shipping profiles in step with your default presets) and sync `notes`.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.connection.list_connection_policy_management_response import ListConnectionPolicyManagementResponse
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
    api_instance = accounts_api.AccountsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # List eBay and Etsy accounts with whether Crossly manages their policies.
        api_response = api_instance.list_connection_policy_management()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->list_connection_policy_management: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListConnectionPolicyManagementResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_connections**
> ListConnectionsResponse list_connections()

List OAuth-connected API platforms, each flagged with whether this store (X-Storefront-Id) uses it.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.common.error import Error
from crossly.model.connection.list_connections_response import ListConnectionsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = accounts_api.AccountsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # List OAuth-connected API platforms, each flagged with whether this store (X-Storefront-Id) uses it.
        api_response = api_instance.list_connections()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->list_connections: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListConnectionsResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_platforms**
> ListPlatformsResponse list_platforms()

List marketplaces with their availability (connect, own_app, coming_soon) and capability chips.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.common.error import Error
from crossly.model.platform.list_platforms_response import ListPlatformsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = accounts_api.AccountsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # List marketplaces with their availability (connect, own_app, coming_soon) and capability chips.
        api_response = api_instance.list_platforms()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->list_platforms: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListPlatformsResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **update_channel_account_history_import**
> UpdateChannelAccountHistoryImportResponse update_channel_account_history_import(account_id, update_channel_account_history_import_request)

Set one platform account's order-history import window (how far back its past sales and active listings import). Runs the one-time backfill now when the account has not had it yet.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.channel.update_channel_account_history_import_request import UpdateChannelAccountHistoryImportRequest
from crossly.model.common.error import Error
from crossly.model.channel.update_channel_account_history_import_response import UpdateChannelAccountHistoryImportResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = accounts_api.AccountsApi(api_client)
    account_id = "accountId_example" # str | 
    update_channel_account_history_import_request = UpdateChannelAccountHistoryImportRequest(
        days=1,
    ) # UpdateChannelAccountHistoryImportRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Set one platform account's order-history import window (how far back its past sales and active listings import). Runs the one-time backfill now when the account has not had it yet.
        api_response = api_instance.update_channel_account_history_import(account_id, update_channel_account_history_import_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->update_channel_account_history_import: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **account_id** | **str**|  |
 **update_channel_account_history_import_request** | **UpdateChannelAccountHistoryImportRequest**|  |

### Return type

**UpdateChannelAccountHistoryImportResponse**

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

# **update_connection_email**
> UpdateConnectionEmailResponse update_connection_email(id, update_connection_email_imap_request)

Change an email connection: label, watchedPlatforms (null = every marketplace), isActive (false pauses it), or an IMAP server / username / password (the sign-in is verified first).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.connection.update_connection_email_response import UpdateConnectionEmailResponse
from crossly.model.common.error import Error
from crossly.model.connection.update_connection_email_imap_request import UpdateConnectionEmailImapRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = accounts_api.AccountsApi(api_client)
    id = "id_example" # str | 
    update_connection_email_imap_request = UpdateConnectionEmailImapRequest(
        label="label_example",
        watched_platforms=[
            UpdateConnectionEmailImapRequestWatchedPlatformsItem("ebay"),
        ],
        is_active=True,
        host="host_example",
        port=1,
        username="username_example",
        password="password_example",
        imap_preset="imap_preset_example",
    ) # UpdateConnectionEmailImapRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Change an email connection: label, watchedPlatforms (null = every marketplace), isActive (false pauses it), or an IMAP server / username / password (the sign-in is verified first).
        api_response = api_instance.update_connection_email(id, update_connection_email_imap_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->update_connection_email: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_connection_email_imap_request** | **UpdateConnectionEmailImapRequest**|  |

### Return type

**UpdateConnectionEmailResponse**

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

# **update_connection_email_imap**
> UpdateConnectionEmailResponse update_connection_email_imap(id, update_connection_email_imap_request)

Change an email connection: label, watchedPlatforms (null = every marketplace), isActive (false pauses it), or an IMAP server / username / password (the sign-in is verified first).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.connection.update_connection_email_response import UpdateConnectionEmailResponse
from crossly.model.common.error import Error
from crossly.model.connection.update_connection_email_imap_request import UpdateConnectionEmailImapRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = accounts_api.AccountsApi(api_client)
    id = "id_example" # str | 
    update_connection_email_imap_request = UpdateConnectionEmailImapRequest(
        label="label_example",
        watched_platforms=[
            UpdateConnectionEmailImapRequestWatchedPlatformsItem("ebay"),
        ],
        is_active=True,
        host="host_example",
        port=1,
        username="username_example",
        password="password_example",
        imap_preset="imap_preset_example",
    ) # UpdateConnectionEmailImapRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Change an email connection: label, watchedPlatforms (null = every marketplace), isActive (false pauses it), or an IMAP server / username / password (the sign-in is verified first).
        api_response = api_instance.update_connection_email_imap(id, update_connection_email_imap_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->update_connection_email_imap: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_connection_email_imap_request** | **UpdateConnectionEmailImapRequest**|  |

### Return type

**UpdateConnectionEmailResponse**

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

# **update_connection_own_app**
> UpdateConnectionOwnAppResponse update_connection_own_app(platform, update_connection_own_app_request)

Save your own developer app for a marketplace (client id, secret and any required parameters).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.connection.update_connection_own_app_response import UpdateConnectionOwnAppResponse
from crossly.model.common.error import Error
from crossly.model.connection.update_connection_own_app_request import UpdateConnectionOwnAppRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = accounts_api.AccountsApi(api_client)
    platform = "platform_example" # str | 
    update_connection_own_app_request = UpdateConnectionOwnAppRequest(
        client_id="client_id_example",
        client_secret="client_secret_example",
        params={
            "key": "key_example",
        },
        secret_params={
            "key": "key_example",
        },
    ) # UpdateConnectionOwnAppRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Save your own developer app for a marketplace (client id, secret and any required parameters).
        api_response = api_instance.update_connection_own_app(platform, update_connection_own_app_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->update_connection_own_app: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **platform** | **str**|  |
 **update_connection_own_app_request** | **UpdateConnectionOwnAppRequest**|  |

### Return type

**UpdateConnectionOwnAppResponse**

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

# **update_connection_policy_management**
> ListConnectionPolicyManagementItem update_connection_policy_management(connection_id, update_connection_policy_management_request)

Turn Crossly policy management on or off for one eBay or Etsy account.

Body `{ managed: boolean }`. On: Crossly may overwrite that account's own policies with your default presets and queues a sync now (409 for an ineligible account, e.g. non-US eBay). Off: Crossly stops touching them. A connection that is not yours (or not eBay/Etsy) is a 404.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.connection.list_connection_policy_management_item import ListConnectionPolicyManagementItem
from crossly.model.common.error import Error
from crossly.model.connection.update_connection_policy_management_request import UpdateConnectionPolicyManagementRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = accounts_api.AccountsApi(api_client)
    connection_id = "connectionId_example" # str | 
    update_connection_policy_management_request = UpdateConnectionPolicyManagementRequest(
        managed=True,
    ) # UpdateConnectionPolicyManagementRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Turn Crossly policy management on or off for one eBay or Etsy account.
        api_response = api_instance.update_connection_policy_management(connection_id, update_connection_policy_management_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->update_connection_policy_management: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **connection_id** | **str**|  |
 **update_connection_policy_management_request** | **UpdateConnectionPolicyManagementRequest**|  |

### Return type

**ListConnectionPolicyManagementItem**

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

# **update_connection_setting**
> GetConnectionSettingResponse update_connection_setting(account_id, panel_id, request_body)

Change some fields of a marketplace account's settings panel (null puts a field back to its default).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.common.error import Error
from crossly.model.connection.get_connection_setting_response import GetConnectionSettingResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = accounts_api.AccountsApi(api_client)
    account_id = "accountId_example" # str | A marketplace account id (browser-session account or OAuth / key connection).
    panel_id = "offer_defaults" # str | The settings panel; which ones an account has depends on its marketplace.
    request_body = {} # {str: (bool, date, datetime, dict, float, int, list, str, none_type)} | 

    # example passing only required values which don't have defaults set
    try:
        # Change some fields of a marketplace account's settings panel (null puts a field back to its default).
        api_response = api_instance.update_connection_setting(account_id, panel_id, request_body)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->update_connection_setting: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **account_id** | **str**| A marketplace account id (browser-session account or OAuth / key connection). |
 **panel_id** | **str**| The settings panel; which ones an account has depends on its marketplace. |
 **request_body** | **{str: (bool, date, datetime, dict, float, int, list, str, none_type)}**|  |

### Return type

**GetConnectionSettingResponse**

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

# **update_platform_preference**
> UpdatePlatformPreferenceResponse update_platform_preference(platform, update_platform_preference_request)

Update per-platform connection preferences.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import accounts_api
from crossly.model.platform.update_platform_preference_response import UpdatePlatformPreferenceResponse
from crossly.model.platform.update_platform_preference_request import UpdatePlatformPreferenceRequest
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
    api_instance = accounts_api.AccountsApi(api_client)
    platform = "platform_example" # str | 
    update_platform_preference_request = UpdatePlatformPreferenceRequest(
        free_listing_tier=3.14,
        respect_free_quota=True,
    ) # UpdatePlatformPreferenceRequest | 
    connection_id = "connection_id_example" # str |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Update per-platform connection preferences.
        api_response = api_instance.update_platform_preference(platform, update_platform_preference_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->update_platform_preference: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Update per-platform connection preferences.
        api_response = api_instance.update_platform_preference(platform, update_platform_preference_request, connection_id=connection_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AccountsApi->update_platform_preference: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **platform** | **str**|  |
 **update_platform_preference_request** | **UpdatePlatformPreferenceRequest**|  |
 **connection_id** | **str**|  | [optional]

### Return type

**UpdatePlatformPreferenceResponse**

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

