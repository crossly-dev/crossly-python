# crossly.IntegrationsApi

All URIs are relative to *https://crossly.net/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_crm_integration**](IntegrationsApi.md#create_crm_integration) | **POST** /v1/crm/integrations | Connect a custom webhook CRM or Mailchimp. HubSpot, Salesforce, Pipedrive and Zoho connect by signing in from the dashboard.
[**create_crm_integration_test**](IntegrationsApi.md#create_crm_integration_test) | **POST** /v1/crm/integrations/{id}/test | Send a sample buyer to the CRM and report whether it arrived, in one sanitized line.
[**create_design_tool_import**](IntegrationsApi.md#create_design_tool_import) | **POST** /v1/design-tools/import | Import Figma frames or Canva pages as images on the Crossly CDN, for the site editor, share cards, ad creatives, Branding drops or lookbooks.
[**create_email_provider**](IntegrationsApi.md#create_email_provider) | **POST** /v1/email-providers | Connect an email sender (16 providers). The key is encrypted; the event webhook URL is returned once.
[**create_email_provider_test**](IntegrationsApi.md#create_email_provider_test) | **POST** /v1/email-providers/{id}/test | Send a real test email through the sender; the result is one sanitized line.
[**create_email_provider_webhook_url**](IntegrationsApi.md#create_email_provider_webhook_url) | **POST** /v1/email-providers/{id}/webhook-url | Make a new event webhook URL for the sender (the old one stops working). It is returned once.
[**create_notification_integration**](IntegrationsApi.md#create_notification_integration) | **POST** /v1/notification-integrations | Deprecated alias: add a Slack/Discord/JSON webhook for automations. Use POST /api/v1/webhooks with kind.
[**create_notification_integration_test**](IntegrationsApi.md#create_notification_integration_test) | **POST** /v1/notification-integrations/{id}/test | Deprecated alias: send a test message to a destination. Use POST /api/v1/webhooks/{id}/test.
[**create_notify_action**](IntegrationsApi.md#create_notify_action) | **POST** /v1/notify/actions | Decide a notification action from its signed token (an offer, a reprice, a label buy, a workflow approval). Single use; the token must be your own. Errors: expired (410), already decided (409).
[**create_print_mail_credential**](IntegrationsApi.md#create_print_mail_credential) | **POST** /v1/print-mail/credentials | Save a Lob or PostGrid key (tested against the provider first), with the return address and your per-piece prices.
[**create_print_mail_credential_test**](IntegrationsApi.md#create_print_mail_credential_test) | **POST** /v1/print-mail/credentials/test | Check a Lob or PostGrid key with the provider before saving it. Saves nothing, mails nothing.
[**create_print_mail_credential_test_by_id**](IntegrationsApi.md#create_print_mail_credential_test_by_id) | **POST** /v1/print-mail/credentials/{id}/test | Re-check a saved Lob or PostGrid key; the result is one sanitized line.
[**delete_crm_integration**](IntegrationsApi.md#delete_crm_integration) | **DELETE** /v1/crm/integrations/{id} | Disconnect a CRM. Buyers stop flowing to it; its delivery log goes with it.
[**delete_design_tool**](IntegrationsApi.md#delete_design_tool) | **DELETE** /v1/design-tools/{tool} | Disconnect Figma or Canva for the store.
[**delete_email_provider**](IntegrationsApi.md#delete_email_provider) | **DELETE** /v1/email-providers/{id} | Disconnect an email sender. The next newest becomes the default.
[**delete_notification_integration**](IntegrationsApi.md#delete_notification_integration) | **DELETE** /v1/notification-integrations/{id} | Deprecated alias: delete a notification destination. Use DELETE /api/v1/webhooks/{id}.
[**delete_print_mail_credential**](IntegrationsApi.md#delete_print_mail_credential) | **DELETE** /v1/print-mail/credentials/{id} | Remove a print and mail account.
[**get_design_tool**](IntegrationsApi.md#get_design_tool) | **GET** /v1/design-tools/{tool} | Whether Figma or Canva is connected for the store, and as whom. Never the token.
[**get_integration**](IntegrationsApi.md#get_integration) | **GET** /v1/integrations | Every connected integration of the store (AI, CRM, email senders, design apps) as uniform rows.
[**get_print_mail_estimate**](IntegrationsApi.md#get_print_mail_estimate) | **GET** /v1/print-mail/estimate | Estimate a printed lookbook send: pieces × the seller&#39;s own per-piece price, per format the account&#39;s provider prints.
[**list_crm_integration_logs**](IntegrationsApi.md#list_crm_integration_logs) | **GET** /v1/crm/integrations/{id}/logs | A CRM connection&#39;s delivery log, newest first, paged; filter by status.
[**list_crm_integrations**](IntegrationsApi.md#list_crm_integrations) | **GET** /v1/crm/integrations | The store&#39;s CRM connections: provider, name, sync settings, health. Secrets are redacted.
[**list_notification_integrations**](IntegrationsApi.md#list_notification_integrations) | **GET** /v1/notification-integrations | Deprecated (one release; use GET /api/v1/webhooks): every webhook of the seller as an old-style notification destination (provider slack/discord/webhook, plus kind), and any destination not yet copied to webhooks.
[**list_print_mail_credentials**](IntegrationsApi.md#list_print_mail_credentials) | **GET** /v1/print-mail/credentials | The store&#39;s Lob and PostGrid accounts: mode, key as last 4, return address, per-piece prices.
[**update_crm_integration**](IntegrationsApi.md#update_crm_integration) | **PATCH** /v1/crm/integrations/{id} | Rename, pause, re-key or change what a CRM receives (sources, opted-in only, field mapping). Blank secrets keep the stored ones.
[**update_design_tool**](IntegrationsApi.md#update_design_tool) | **PUT** /v1/design-tools/{tool} | Connect Figma with a personal access token, or save your own Canva Connect app (client id + secret; finish the Canva sign-in in the dashboard).
[**update_email_provider**](IntegrationsApi.md#update_email_provider) | **PATCH** /v1/email-providers/{id} | Edit an email sender: label, from address, reply-to, default, settings. Blank secrets keep the stored ones.
[**update_notification_integration**](IntegrationsApi.md#update_notification_integration) | **PATCH** /v1/notification-integrations/{id} | Deprecated alias: edit a notification destination. Use PATCH /api/v1/webhooks/{id}.
[**update_print_mail_credential**](IntegrationsApi.md#update_print_mail_credential) | **PATCH** /v1/print-mail/credentials/{id} | Change a print and mail account: label, return address, per-piece prices (cents per format).


# **create_crm_integration**
> CreateCrmIntegrationResponse create_crm_integration()

Connect a custom webhook CRM or Mailchimp. HubSpot, Salesforce, Pipedrive and Zoho connect by signing in from the dashboard.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.error import Error
from crossly.model.crm.create_crm_integration_request import CreateCrmIntegrationRequest
from crossly.model.crm.create_crm_integration_response import CreateCrmIntegrationResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = integrations_api.IntegrationsApi(api_client)
    create_crm_integration_request = CreateCrmIntegrationRequest(
        provider="custom",
        name="name_example",
        enabled=True,
        config={
            "key": None,
        },
        sync=CreateCrmIntegrationRequestSync(
            sources=[
                CreateCrmIntegrationRequestSyncSourcesItem("orders"),
            ],
            marketing_consent_only=True,
            field_map={
                "key": None,
            },
        ),
    ) # CreateCrmIntegrationRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Connect a custom webhook CRM or Mailchimp. HubSpot, Salesforce, Pipedrive and Zoho connect by signing in from the dashboard.
        api_response = api_instance.create_crm_integration(create_crm_integration_request=create_crm_integration_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->create_crm_integration: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_crm_integration_request** | **CreateCrmIntegrationRequest**|  | [optional]

### Return type

**CreateCrmIntegrationResponse**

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

# **create_crm_integration_test**
> CreateCrmIntegrationTestResponse create_crm_integration_test(id)

Send a sample buyer to the CRM and report whether it arrived, in one sanitized line.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.error import Error
from crossly.model.crm.create_crm_integration_test_response import CreateCrmIntegrationTestResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = integrations_api.IntegrationsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Send a sample buyer to the CRM and report whether it arrived, in one sanitized line.
        api_response = api_instance.create_crm_integration_test(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->create_crm_integration_test: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**CreateCrmIntegrationTestResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_design_tool_import**
> CreateDesignToolImportResponse create_design_tool_import()

Import Figma frames or Canva pages as images on the Crossly CDN, for the site editor, share cards, ad creatives, Branding drops or lookbooks.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.design.create_design_tool_import_response import CreateDesignToolImportResponse
from crossly.model.common.error import Error
from crossly.model.design.create_design_tool_import_request import CreateDesignToolImportRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = integrations_api.IntegrationsApi(api_client)
    create_design_tool_import_request = CreateDesignToolImportRequest(
        file="file_example",
        node_ids=[
            "node_ids_example",
        ],
        tool="tool_example",
        use="ads",
        design="design_example",
    ) # CreateDesignToolImportRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Import Figma frames or Canva pages as images on the Crossly CDN, for the site editor, share cards, ad creatives, Branding drops or lookbooks.
        api_response = api_instance.create_design_tool_import(create_design_tool_import_request=create_design_tool_import_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->create_design_tool_import: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_design_tool_import_request** | **CreateDesignToolImportRequest**|  | [optional]

### Return type

**CreateDesignToolImportResponse**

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

# **create_email_provider**
> CreateEmailProviderResponse create_email_provider()

Connect an email sender (16 providers). The key is encrypted; the event webhook URL is returned once.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.error import Error
from crossly.model.email.create_email_provider_response import CreateEmailProviderResponse
from crossly.model.email.create_email_provider_request import CreateEmailProviderRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = integrations_api.IntegrationsApi(api_client)
    create_email_provider_request = CreateEmailProviderRequest(
        provider="provider_example",
        from_email="from_email_example",
        label="label_example",
        from_name="from_name_example",
        reply_to="reply_to_example",
        config={
            "key": None,
        },
        make_default=True,
    ) # CreateEmailProviderRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Connect an email sender (16 providers). The key is encrypted; the event webhook URL is returned once.
        api_response = api_instance.create_email_provider(create_email_provider_request=create_email_provider_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->create_email_provider: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_email_provider_request** | **CreateEmailProviderRequest**|  | [optional]

### Return type

**CreateEmailProviderResponse**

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

# **create_email_provider_test**
> CreateEmailProviderTestResponse create_email_provider_test(id)

Send a real test email through the sender; the result is one sanitized line.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.email.create_email_provider_test_request import CreateEmailProviderTestRequest
from crossly.model.common.error import Error
from crossly.model.email.create_email_provider_test_response import CreateEmailProviderTestResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = integrations_api.IntegrationsApi(api_client)
    id = "id_example" # str | 
    create_email_provider_test_request = CreateEmailProviderTestRequest(
        to="to_example",
    ) # CreateEmailProviderTestRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Send a real test email through the sender; the result is one sanitized line.
        api_response = api_instance.create_email_provider_test(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->create_email_provider_test: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Send a real test email through the sender; the result is one sanitized line.
        api_response = api_instance.create_email_provider_test(id, create_email_provider_test_request=create_email_provider_test_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->create_email_provider_test: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_email_provider_test_request** | **CreateEmailProviderTestRequest**|  | [optional]

### Return type

**CreateEmailProviderTestResponse**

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

# **create_email_provider_webhook_url**
> CreateEmailProviderWebhookUrlResponse create_email_provider_webhook_url(id)

Make a new event webhook URL for the sender (the old one stops working). It is returned once.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.email.create_email_provider_webhook_url_response import CreateEmailProviderWebhookUrlResponse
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
    api_instance = integrations_api.IntegrationsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Make a new event webhook URL for the sender (the old one stops working). It is returned once.
        api_response = api_instance.create_email_provider_webhook_url(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->create_email_provider_webhook_url: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**CreateEmailProviderWebhookUrlResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_notification_integration**
> CreateNotificationIntegrationResponse create_notification_integration(create_notification_integration_request)

Deprecated alias: add a Slack/Discord/JSON webhook for automations. Use POST /api/v1/webhooks with kind.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.notification.create_notification_integration_request import CreateNotificationIntegrationRequest
from crossly.model.common.error import Error
from crossly.model.notification.create_notification_integration_response import CreateNotificationIntegrationResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = integrations_api.IntegrationsApi(api_client)
    create_notification_integration_request = CreateNotificationIntegrationRequest(
        provider="discord",
        name="name_example",
        enabled=True,
        config={
            "key": None,
        },
    ) # CreateNotificationIntegrationRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Deprecated alias: add a Slack/Discord/JSON webhook for automations. Use POST /api/v1/webhooks with kind.
        api_response = api_instance.create_notification_integration(create_notification_integration_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->create_notification_integration: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_notification_integration_request** | **CreateNotificationIntegrationRequest**|  |

### Return type

**CreateNotificationIntegrationResponse**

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

# **create_notification_integration_test**
> CreateNotificationIntegrationTestResponse create_notification_integration_test(id)

Deprecated alias: send a test message to a destination. Use POST /api/v1/webhooks/{id}/test.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.notification.create_notification_integration_test_response import CreateNotificationIntegrationTestResponse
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
    api_instance = integrations_api.IntegrationsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Deprecated alias: send a test message to a destination. Use POST /api/v1/webhooks/{id}/test.
        api_response = api_instance.create_notification_integration_test(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->create_notification_integration_test: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**CreateNotificationIntegrationTestResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_notify_action**
> CreateNotifyActionResponse create_notify_action(token_object)

Decide a notification action from its signed token (an offer, a reprice, a label buy, a workflow approval). Single use; the token must be your own. Errors: expired (410), already decided (409).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.create_notify_action_response import CreateNotifyActionResponse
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
    api_instance = integrations_api.IntegrationsApi(api_client)
    token_object = TokenObject(
        token="token_example",
    ) # TokenObject | 

    # example passing only required values which don't have defaults set
    try:
        # Decide a notification action from its signed token (an offer, a reprice, a label buy, a workflow approval). Single use; the token must be your own. Errors: expired (410), already decided (409).
        api_response = api_instance.create_notify_action(token_object)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->create_notify_action: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **token_object** | **TokenObject**|  |

### Return type

**CreateNotifyActionResponse**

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

# **create_print_mail_credential**
> CreatePrintMailCredentialResponse create_print_mail_credential()

Save a Lob or PostGrid key (tested against the provider first), with the return address and your per-piece prices.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.error import Error
from crossly.model.print.create_print_mail_credential_response import CreatePrintMailCredentialResponse
from crossly.model.print.create_print_mail_credential_request import CreatePrintMailCredentialRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = integrations_api.IntegrationsApi(api_client)
    create_print_mail_credential_request = CreatePrintMailCredentialRequest(
        provider="lob",
        api_key="api_key_example",
        label="label_example",
        return_address={
            "key": None,
        },
        piece_price_cents={
            "key": None,
        },
    ) # CreatePrintMailCredentialRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Save a Lob or PostGrid key (tested against the provider first), with the return address and your per-piece prices.
        api_response = api_instance.create_print_mail_credential(create_print_mail_credential_request=create_print_mail_credential_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->create_print_mail_credential: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_print_mail_credential_request** | **CreatePrintMailCredentialRequest**|  | [optional]

### Return type

**CreatePrintMailCredentialResponse**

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

# **create_print_mail_credential_test**
> CreatePrintMailCredentialTestResponse create_print_mail_credential_test()

Check a Lob or PostGrid key with the provider before saving it. Saves nothing, mails nothing.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.print.create_print_mail_credential_test_request import CreatePrintMailCredentialTestRequest
from crossly.model.common.error import Error
from crossly.model.print.create_print_mail_credential_test_response import CreatePrintMailCredentialTestResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = integrations_api.IntegrationsApi(api_client)
    create_print_mail_credential_test_request = CreatePrintMailCredentialTestRequest(
        provider="lob",
        api_key="api_key_example",
    ) # CreatePrintMailCredentialTestRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Check a Lob or PostGrid key with the provider before saving it. Saves nothing, mails nothing.
        api_response = api_instance.create_print_mail_credential_test(create_print_mail_credential_test_request=create_print_mail_credential_test_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->create_print_mail_credential_test: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_print_mail_credential_test_request** | **CreatePrintMailCredentialTestRequest**|  | [optional]

### Return type

**CreatePrintMailCredentialTestResponse**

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

# **create_print_mail_credential_test_by_id**
> CreatePrintMailCredentialTestByIdResponse create_print_mail_credential_test_by_id(id)

Re-check a saved Lob or PostGrid key; the result is one sanitized line.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.print.create_print_mail_credential_test_by_id_response import CreatePrintMailCredentialTestByIdResponse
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
    api_instance = integrations_api.IntegrationsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Re-check a saved Lob or PostGrid key; the result is one sanitized line.
        api_response = api_instance.create_print_mail_credential_test_by_id(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->create_print_mail_credential_test_by_id: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**CreatePrintMailCredentialTestByIdResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **delete_crm_integration**
> UpdateGroupBuyResponse delete_crm_integration(id)

Disconnect a CRM. Buyers stop flowing to it; its delivery log goes with it.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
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
    api_instance = integrations_api.IntegrationsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Disconnect a CRM. Buyers stop flowing to it; its delivery log goes with it.
        api_response = api_instance.delete_crm_integration(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->delete_crm_integration: %s\n" % e)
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

# **delete_design_tool**
> UpdateGroupBuyResponse delete_design_tool(tool)

Disconnect Figma or Canva for the store.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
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
    api_instance = integrations_api.IntegrationsApi(api_client)
    tool = "tool_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Disconnect Figma or Canva for the store.
        api_response = api_instance.delete_design_tool(tool)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->delete_design_tool: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tool** | **str**|  |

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

# **delete_email_provider**
> UpdateGroupBuyResponse delete_email_provider(id)

Disconnect an email sender. The next newest becomes the default.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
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
    api_instance = integrations_api.IntegrationsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Disconnect an email sender. The next newest becomes the default.
        api_response = api_instance.delete_email_provider(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->delete_email_provider: %s\n" % e)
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

# **delete_notification_integration**
> OkResponse delete_notification_integration(id)

Deprecated alias: delete a notification destination. Use DELETE /api/v1/webhooks/{id}.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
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
    api_instance = integrations_api.IntegrationsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Deprecated alias: delete a notification destination. Use DELETE /api/v1/webhooks/{id}.
        api_response = api_instance.delete_notification_integration(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->delete_notification_integration: %s\n" % e)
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

# **delete_print_mail_credential**
> UpdateGroupBuyResponse delete_print_mail_credential(id)

Remove a print and mail account.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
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
    api_instance = integrations_api.IntegrationsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Remove a print and mail account.
        api_response = api_instance.delete_print_mail_credential(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->delete_print_mail_credential: %s\n" % e)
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

# **get_design_tool**
> GetDesignToolResponse get_design_tool(tool)

Whether Figma or Canva is connected for the store, and as whom. Never the token.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.error import Error
from crossly.model.design.get_design_tool_response import GetDesignToolResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = integrations_api.IntegrationsApi(api_client)
    tool = "tool_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Whether Figma or Canva is connected for the store, and as whom. Never the token.
        api_response = api_instance.get_design_tool(tool)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->get_design_tool: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tool** | **str**|  |

### Return type

**GetDesignToolResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_integration**
> GetIntegrationResponse get_integration()

Every connected integration of the store (AI, CRM, email senders, design apps) as uniform rows.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.get_integration_response import GetIntegrationResponse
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
    api_instance = integrations_api.IntegrationsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Every connected integration of the store (AI, CRM, email senders, design apps) as uniform rows.
        api_response = api_instance.get_integration()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->get_integration: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetIntegrationResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_print_mail_estimate**
> GetPrintMailEstimateResponse get_print_mail_estimate(lookbook_id, count)

Estimate a printed lookbook send: pieces × the seller's own per-piece price, per format the account's provider prints.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.error import Error
from crossly.model.print.get_print_mail_estimate_response import GetPrintMailEstimateResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = integrations_api.IntegrationsApi(api_client)
    lookbook_id = "lookbookId_example" # str | 
    count = 3.14 # float | 
    credential_id = "credentialId_example" # str |  (optional)
    format = "postcard_4x6" # str |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Estimate a printed lookbook send: pieces × the seller's own per-piece price, per format the account's provider prints.
        api_response = api_instance.get_print_mail_estimate(lookbook_id, count)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->get_print_mail_estimate: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Estimate a printed lookbook send: pieces × the seller's own per-piece price, per format the account's provider prints.
        api_response = api_instance.get_print_mail_estimate(lookbook_id, count, credential_id=credential_id, format=format)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->get_print_mail_estimate: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **lookbook_id** | **str**|  |
 **count** | **float**|  |
 **credential_id** | **str**|  | [optional]
 **format** | **str**|  | [optional]

### Return type

**GetPrintMailEstimateResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_crm_integration_logs**
> ListCrmIntegrationLogsResponse list_crm_integration_logs(id)

A CRM connection's delivery log, newest first, paged; filter by status.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.crm.list_crm_integration_logs_response import ListCrmIntegrationLogsResponse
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
    api_instance = integrations_api.IntegrationsApi(api_client)
    id = "id_example" # str | 
    page = 3.14 # float |  (optional)
    page_size = 3.14 # float |  (optional)
    status = "pending" # str |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # A CRM connection's delivery log, newest first, paged; filter by status.
        api_response = api_instance.list_crm_integration_logs(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->list_crm_integration_logs: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # A CRM connection's delivery log, newest first, paged; filter by status.
        api_response = api_instance.list_crm_integration_logs(id, page=page, page_size=page_size, status=status)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->list_crm_integration_logs: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **page** | **float**|  | [optional]
 **page_size** | **float**|  | [optional]
 **status** | **str**|  | [optional]

### Return type

**ListCrmIntegrationLogsResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_crm_integrations**
> ListCrmIntegrationsResponse list_crm_integrations()

The store's CRM connections: provider, name, sync settings, health. Secrets are redacted.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.crm.list_crm_integrations_response import ListCrmIntegrationsResponse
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
    api_instance = integrations_api.IntegrationsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # The store's CRM connections: provider, name, sync settings, health. Secrets are redacted.
        api_response = api_instance.list_crm_integrations()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->list_crm_integrations: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListCrmIntegrationsResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_notification_integrations**
> ListNotificationIntegrationsResponse list_notification_integrations()

Deprecated (one release; use GET /api/v1/webhooks): every webhook of the seller as an old-style notification destination (provider slack/discord/webhook, plus kind), and any destination not yet copied to webhooks.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.error import Error
from crossly.model.notification.list_notification_integrations_response import ListNotificationIntegrationsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = integrations_api.IntegrationsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Deprecated (one release; use GET /api/v1/webhooks): every webhook of the seller as an old-style notification destination (provider slack/discord/webhook, plus kind), and any destination not yet copied to webhooks.
        api_response = api_instance.list_notification_integrations()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->list_notification_integrations: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListNotificationIntegrationsResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_print_mail_credentials**
> ListPrintMailCredentialsResponse list_print_mail_credentials()

The store's Lob and PostGrid accounts: mode, key as last 4, return address, per-piece prices.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.error import Error
from crossly.model.print.list_print_mail_credentials_response import ListPrintMailCredentialsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = integrations_api.IntegrationsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # The store's Lob and PostGrid accounts: mode, key as last 4, return address, per-piece prices.
        api_response = api_instance.list_print_mail_credentials()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->list_print_mail_credentials: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListPrintMailCredentialsResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **update_crm_integration**
> CreateCrmIntegrationResponse update_crm_integration(id)

Rename, pause, re-key or change what a CRM receives (sources, opted-in only, field mapping). Blank secrets keep the stored ones.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.error import Error
from crossly.model.crm.create_crm_integration_response import CreateCrmIntegrationResponse
from crossly.model.crm.update_crm_integration_request import UpdateCrmIntegrationRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = integrations_api.IntegrationsApi(api_client)
    id = "id_example" # str | 
    update_crm_integration_request = UpdateCrmIntegrationRequest(
        name="name_example",
        enabled=True,
        config={
            "key": None,
        },
        sync=CreateCrmIntegrationRequestSync(
            sources=[
                CreateCrmIntegrationRequestSyncSourcesItem("orders"),
            ],
            marketing_consent_only=True,
            field_map={
                "key": None,
            },
        ),
    ) # UpdateCrmIntegrationRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Rename, pause, re-key or change what a CRM receives (sources, opted-in only, field mapping). Blank secrets keep the stored ones.
        api_response = api_instance.update_crm_integration(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->update_crm_integration: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Rename, pause, re-key or change what a CRM receives (sources, opted-in only, field mapping). Blank secrets keep the stored ones.
        api_response = api_instance.update_crm_integration(id, update_crm_integration_request=update_crm_integration_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->update_crm_integration: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_crm_integration_request** | **UpdateCrmIntegrationRequest**|  | [optional]

### Return type

**CreateCrmIntegrationResponse**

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

# **update_design_tool**
> UpdateDesignToolResponse update_design_tool(tool)

Connect Figma with a personal access token, or save your own Canva Connect app (client id + secret; finish the Canva sign-in in the dashboard).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.design.update_design_tool_response import UpdateDesignToolResponse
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
    api_instance = integrations_api.IntegrationsApi(api_client)
    tool = "tool_example" # str | 
    token_object = TokenObject(
        token="token_example",
    ) # TokenObject |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Connect Figma with a personal access token, or save your own Canva Connect app (client id + secret; finish the Canva sign-in in the dashboard).
        api_response = api_instance.update_design_tool(tool)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->update_design_tool: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Connect Figma with a personal access token, or save your own Canva Connect app (client id + secret; finish the Canva sign-in in the dashboard).
        api_response = api_instance.update_design_tool(tool, token_object=token_object)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->update_design_tool: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tool** | **str**|  |
 **token_object** | **TokenObject**|  | [optional]

### Return type

**UpdateDesignToolResponse**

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

# **update_email_provider**
> UpdateEmailProviderResponse update_email_provider(id)

Edit an email sender: label, from address, reply-to, default, settings. Blank secrets keep the stored ones.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.email.update_email_provider_request import UpdateEmailProviderRequest
from crossly.model.common.error import Error
from crossly.model.email.update_email_provider_response import UpdateEmailProviderResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = integrations_api.IntegrationsApi(api_client)
    id = "id_example" # str | 
    update_email_provider_request = UpdateEmailProviderRequest(
        provider="provider_example",
        label="label_example",
        from_email="from_email_example",
        from_name="from_name_example",
        reply_to="reply_to_example",
        config={
            "key": None,
        },
        make_default=True,
    ) # UpdateEmailProviderRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Edit an email sender: label, from address, reply-to, default, settings. Blank secrets keep the stored ones.
        api_response = api_instance.update_email_provider(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->update_email_provider: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Edit an email sender: label, from address, reply-to, default, settings. Blank secrets keep the stored ones.
        api_response = api_instance.update_email_provider(id, update_email_provider_request=update_email_provider_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->update_email_provider: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_email_provider_request** | **UpdateEmailProviderRequest**|  | [optional]

### Return type

**UpdateEmailProviderResponse**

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

# **update_notification_integration**
> OkResponse update_notification_integration(id, update_notification_integration_request)

Deprecated alias: edit a notification destination. Use PATCH /api/v1/webhooks/{id}.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.ok_response import OkResponse
from crossly.model.common.error import Error
from crossly.model.notification.update_notification_integration_request import UpdateNotificationIntegrationRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = integrations_api.IntegrationsApi(api_client)
    id = "id_example" # str | 
    update_notification_integration_request = UpdateNotificationIntegrationRequest(
        name="name_example",
        enabled=True,
        config={
            "key": None,
        },
    ) # UpdateNotificationIntegrationRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Deprecated alias: edit a notification destination. Use PATCH /api/v1/webhooks/{id}.
        api_response = api_instance.update_notification_integration(id, update_notification_integration_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->update_notification_integration: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_notification_integration_request** | **UpdateNotificationIntegrationRequest**|  |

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

# **update_print_mail_credential**
> CreatePrintMailCredentialResponse update_print_mail_credential(id)

Change a print and mail account: label, return address, per-piece prices (cents per format).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.error import Error
from crossly.model.print.create_print_mail_credential_response import CreatePrintMailCredentialResponse
from crossly.model.print.update_print_mail_credential_request import UpdatePrintMailCredentialRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = integrations_api.IntegrationsApi(api_client)
    id = "id_example" # str | 
    update_print_mail_credential_request = UpdatePrintMailCredentialRequest(
        label="label_example",
        return_address={
            "key": None,
        },
        piece_price_cents={
            "key": None,
        },
    ) # UpdatePrintMailCredentialRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Change a print and mail account: label, return address, per-piece prices (cents per format).
        api_response = api_instance.update_print_mail_credential(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->update_print_mail_credential: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Change a print and mail account: label, return address, per-piece prices (cents per format).
        api_response = api_instance.update_print_mail_credential(id, update_print_mail_credential_request=update_print_mail_credential_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->update_print_mail_credential: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_print_mail_credential_request** | **UpdatePrintMailCredentialRequest**|  | [optional]

### Return type

**CreatePrintMailCredentialResponse**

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

