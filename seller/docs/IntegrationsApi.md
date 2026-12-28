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
[**create_integration_linear_issue**](IntegrationsApi.md#create_integration_linear_issue) | **POST** /v1/integrations/linear/issues | Create a Linear issue from a listing, order, inventory item, workflow or marketplace connection, in the connection&#39;s team (or &#x60;teamId&#x60;). The body links back to the record in Crossly.
[**create_integration_notion_connect_url**](IntegrationsApi.md#create_integration_notion_connect_url) | **POST** /v1/integrations/notion/connect-url | The Notion consent URL to open in a browser. Share one page in Notion&#39;s picker; Crossly makes its databases there.
[**create_integration_notion_sync**](IntegrationsApi.md#create_integration_notion_sync) | **POST** /v1/integrations/notion/sync | Sync now: queue a full sync (changed rows written, rows gone from Crossly moved to the Notion trash).
[**create_integration_quickbook_account_default**](IntegrationsApi.md#create_integration_quickbook_account_default) | **POST** /v1/integrations/quickbooks/accounts/defaults | Create the default accounts and items the company is missing (Marketplace Sales, Marketplace Fees, …) and map them.
[**create_integration_quickbook_connect_url**](IntegrationsApi.md#create_integration_quickbook_connect_url) | **POST** /v1/integrations/quickbooks/connect-url | Intuit&#39;s consent URL to open in a browser. Connecting lands on the QuickBooks settings page.
[**create_integration_quickbook_doc_repost**](IntegrationsApi.md#create_integration_quickbook_doc_repost) | **POST** /v1/integrations/quickbooks/docs/{id}/repost | Post a failed document, or one deleted or voided in QuickBooks, again (queued with the next sync).
[**create_integration_quickbook_start**](IntegrationsApi.md#create_integration_quickbook_start) | **POST** /v1/integrations/quickbooks/start | Start syncing with the current settings: posts every sale since the start date, then keeps posting daily.
[**create_integration_quickbook_sync**](IntegrationsApi.md#create_integration_quickbook_sync) | **POST** /v1/integrations/quickbooks/sync | Sync now: queue a sync (new sales and refunds assigned and posted, failed documents retried).
[**create_integration_slack_test**](IntegrationsApi.md#create_integration_slack_test) | **POST** /v1/integrations/slack/{id}/test | Post a test message to the chosen channel.
[**create_integration_supabase_connect_url**](IntegrationsApi.md#create_integration_supabase_connect_url) | **POST** /v1/integrations/supabase/connect-url | The Supabase consent URL to open in a browser. After consent the seller lands on Settings › Integrations › Supabase to pick a project.
[**create_integration_supabase_sync**](IntegrationsApi.md#create_integration_supabase_sync) | **POST** /v1/integrations/supabase/sync | Sync now: queue a full sync (every row upserted, rows gone from Crossly removed).
[**create_notification_integration**](IntegrationsApi.md#create_notification_integration) | **POST** /v1/notification-integrations | Deprecated alias: add a Slack/Discord/JSON webhook for automations. Use POST /api/v1/webhooks with kind.
[**create_notification_integration_test**](IntegrationsApi.md#create_notification_integration_test) | **POST** /v1/notification-integrations/{id}/test | Deprecated alias: send a test message to a destination. Use POST /api/v1/webhooks/{id}/test.
[**create_notify_action**](IntegrationsApi.md#create_notify_action) | **POST** /v1/notify/actions | Decide a notification action from its signed token (an offer, a reprice, a label buy, a workflow approval). Single use; the token must be your own. Errors: expired (410), already decided (409).
[**create_print_mail_credential**](IntegrationsApi.md#create_print_mail_credential) | **POST** /v1/print-mail/credentials | Save a Lob or PostGrid key (tested against the provider first), with the return address and your per-piece prices.
[**create_print_mail_credential_test**](IntegrationsApi.md#create_print_mail_credential_test) | **POST** /v1/print-mail/credentials/test | Check a Lob or PostGrid key with the provider before saving it. Saves nothing, mails nothing.
[**create_print_mail_credential_test_by_id**](IntegrationsApi.md#create_print_mail_credential_test_by_id) | **POST** /v1/print-mail/credentials/{id}/test | Re-check a saved Lob or PostGrid key; the result is one sanitized line.
[**delete_crm_integration**](IntegrationsApi.md#delete_crm_integration) | **DELETE** /v1/crm/integrations/{id} | Disconnect a CRM. Buyers stop flowing to it; its delivery log goes with it.
[**delete_design_tool**](IntegrationsApi.md#delete_design_tool) | **DELETE** /v1/design-tools/{tool} | Disconnect Figma or Canva for the store.
[**delete_discord**](IntegrationsApi.md#delete_discord) | **DELETE** /v1/discord | Disconnect your Discord account: alerts and store commands stop.
[**delete_discord_feed**](IntegrationsApi.md#delete_discord_feed) | **DELETE** /v1/discord/feeds/{id} | Turn off a store feed you set up in a Discord channel.
[**delete_email_provider**](IntegrationsApi.md#delete_email_provider) | **DELETE** /v1/email-providers/{id} | Disconnect an email sender. The next newest becomes the default.
[**delete_integration_linear**](IntegrationsApi.md#delete_integration_linear) | **DELETE** /v1/integrations/linear | Disconnect Linear from the store: the token is revoked at Linear and deleted from Crossly.
[**delete_integration_notion**](IntegrationsApi.md#delete_integration_notion) | **DELETE** /v1/integrations/notion | Disconnect Notion for this store: Crossly revokes and forgets its token and stops syncing. The databases stay in Notion.
[**delete_integration_quickbook**](IntegrationsApi.md#delete_integration_quickbook) | **DELETE** /v1/integrations/quickbooks | Disconnect QuickBooks for this store: Crossly revokes and forgets its tokens and stops posting. Posted documents stay in QuickBooks.
[**delete_integration_sentry**](IntegrationsApi.md#delete_integration_sentry) | **DELETE** /v1/integrations/sentry | Disconnect the store&#39;s Sentry integration (its tokens are deleted).
[**delete_integration_sentry_link**](IntegrationsApi.md#delete_integration_sentry_link) | **DELETE** /v1/integrations/sentry/links/{id} | Unlink one Sentry issue from its Crossly record.
[**delete_integration_slack**](IntegrationsApi.md#delete_integration_slack) | **DELETE** /v1/integrations/slack/{id} | Disconnect a Slack workspace from the store: Slack revokes the bot token and Crossly deletes it.
[**delete_integration_supabase**](IntegrationsApi.md#delete_integration_supabase) | **DELETE** /v1/integrations/supabase | Disconnect Supabase: Crossly forgets its tokens and stops syncing. The crossly tables stay in the project.
[**delete_notification_integration**](IntegrationsApi.md#delete_notification_integration) | **DELETE** /v1/notification-integrations/{id} | Deprecated alias: delete a notification destination. Use DELETE /api/v1/webhooks/{id}.
[**delete_print_mail_credential**](IntegrationsApi.md#delete_print_mail_credential) | **DELETE** /v1/print-mail/credentials/{id} | Remove a print and mail account.
[**get_design_tool**](IntegrationsApi.md#get_design_tool) | **GET** /v1/design-tools/{tool} | Whether Figma or Canva is connected for the store, and as whom. Never the token.
[**get_discord**](IntegrationsApi.md#get_discord) | **GET** /v1/discord | Your Crossly Discord app link: Discord account, whether DMs reach you, install links, alert settings and channel feeds.
[**get_integration**](IntegrationsApi.md#get_integration) | **GET** /v1/integrations | Every connected integration of the store (AI, CRM, email senders, design apps) as uniform rows.
[**get_integration_linear**](IntegrationsApi.md#get_integration_linear) | **GET** /v1/integrations/linear | The store&#39;s Linear connection: workspace, team, project, labels, event toggles and status (never a token). &#x60;configured&#x60; is false when this deployment has no Linear app.
[**get_integration_notion**](IntegrationsApi.md#get_integration_notion) | **GET** /v1/integrations/notion | The store&#39;s Notion sync: workspace, parent page, the Crossly databases, last sync, rows per database, the last error.
[**get_integration_quickbook**](IntegrationsApi.md#get_integration_quickbook) | **GET** /v1/integrations/quickbooks | The store&#39;s QuickBooks Online connection: company, settings, last sync, failed and out-of-sync documents, the last error.
[**get_integration_sentry**](IntegrationsApi.md#get_integration_sentry) | **GET** /v1/integrations/sentry | The store&#39;s Sentry integration: configured, install link, linked org and status.
[**get_integration_slack**](IntegrationsApi.md#get_integration_slack) | **GET** /v1/integrations/slack | The store&#39;s Slack workspaces: channel, event toggles and status (never a token). &#x60;configured&#x60; is false when this deployment has no Slack app.
[**get_integration_slack_channel**](IntegrationsApi.md#get_integration_slack_channel) | **GET** /v1/integrations/slack/{id}/channels | Channels the Crossly bot can see in that workspace (public, and private ones it was invited to).
[**get_integration_supabase**](IntegrationsApi.md#get_integration_supabase) | **GET** /v1/integrations/supabase | Supabase sync status: the project, the crossly schema version, last sync, row counts per table, the last error.
[**get_print_mail_estimate**](IntegrationsApi.md#get_print_mail_estimate) | **GET** /v1/print-mail/estimate | Estimate a printed lookbook send: pieces × the seller&#39;s own per-piece price, per format the account&#39;s provider prints.
[**list_crm_integration_logs**](IntegrationsApi.md#list_crm_integration_logs) | **GET** /v1/crm/integrations/{id}/logs | A CRM connection&#39;s delivery log, newest first, paged; filter by status.
[**list_crm_integrations**](IntegrationsApi.md#list_crm_integrations) | **GET** /v1/crm/integrations | The store&#39;s CRM connections: provider, name, sync settings, health. Secrets are redacted.
[**list_integration_linear_issues**](IntegrationsApi.md#list_integration_linear_issues) | **GET** /v1/integrations/linear/issues | Linear issues Crossly filed for the store (newest first): by store events and by hand. Filter by &#x60;recordType&#x60; + &#x60;recordId&#x60;, or &#x60;state&#x60;.
[**list_integration_linear_team_labels**](IntegrationsApi.md#list_integration_linear_team_labels) | **GET** /v1/integrations/linear/teams/{teamId}/labels | A Linear team&#39;s labels and the workspace&#39;s labels, for &#x60;labelIds&#x60;.
[**list_integration_linear_team_projects**](IntegrationsApi.md#list_integration_linear_team_projects) | **GET** /v1/integrations/linear/teams/{teamId}/projects | A Linear team&#39;s projects, for &#x60;projectId&#x60;.
[**list_integration_linear_teams**](IntegrationsApi.md#list_integration_linear_teams) | **GET** /v1/integrations/linear/teams | Teams in the connected Linear workspace, for &#x60;teamId&#x60;.
[**list_integration_notion_pages**](IntegrationsApi.md#list_integration_notion_pages) | **GET** /v1/integrations/notion/pages | The Notion pages shared with Crossly (id, title, url, icon), to pick the one the databases go under.
[**list_integration_quickbook_accounts**](IntegrationsApi.md#list_integration_quickbook_accounts) | **GET** /v1/integrations/quickbooks/accounts | The QuickBooks company&#39;s active accounts (id, name, type), for the account mapping.
[**list_integration_quickbook_docs**](IntegrationsApi.md#list_integration_quickbook_docs) | **GET** /v1/integrations/quickbooks/docs | Sync history: the QuickBooks documents Crossly posted or will post, newest first, with status and error. Page with &#x60;cursor&#x60;.
[**list_integration_quickbook_tax_codes**](IntegrationsApi.md#list_integration_quickbook_tax_codes) | **GET** /v1/integrations/quickbooks/tax-codes | The QuickBooks company&#39;s tax codes (companies outside the US pick the exempt one every line carries).
[**list_integration_sentry_actions**](IntegrationsApi.md#list_integration_sentry_actions) | **GET** /v1/integrations/sentry/actions | The Sentry Alert Action log: each alert event Crossly acted on and what it did.
[**list_integration_sentry_links**](IntegrationsApi.md#list_integration_sentry_links) | **GET** /v1/integrations/sentry/links | Sentry issues linked to the store&#39;s listings, orders and workflow runs.
[**list_integration_supabase_projects**](IntegrationsApi.md#list_integration_supabase_projects) | **GET** /v1/integrations/supabase/projects | The connected Supabase account&#39;s projects (ref, name, region, status), to pick one.
[**list_notification_integrations**](IntegrationsApi.md#list_notification_integrations) | **GET** /v1/notification-integrations | Deprecated (one release; use GET /api/v1/webhooks): every webhook of the seller as an old-style notification destination (provider slack/discord/webhook, plus kind), and any destination not yet copied to webhooks.
[**list_print_mail_credentials**](IntegrationsApi.md#list_print_mail_credentials) | **GET** /v1/print-mail/credentials | The store&#39;s Lob and PostGrid accounts: mode, key as last 4, return address, per-piece prices.
[**update_crm_integration**](IntegrationsApi.md#update_crm_integration) | **PATCH** /v1/crm/integrations/{id} | Rename, pause, re-key or change what a CRM receives (sources, opted-in only, field mapping). Blank secrets keep the stored ones.
[**update_design_tool**](IntegrationsApi.md#update_design_tool) | **PUT** /v1/design-tools/{tool} | Connect Figma with a personal access token, or save your own Canva Connect app (client id + secret; finish the Canva sign-in in the dashboard).
[**update_discord_alert**](IntegrationsApi.md#update_discord_alert) | **PATCH** /v1/discord/alerts | Which alerts reach you in Discord, and instant or one daily summary at an hour of your timezone.
[**update_email_provider**](IntegrationsApi.md#update_email_provider) | **PATCH** /v1/email-providers/{id} | Edit an email sender: label, from address, reply-to, default, settings. Blank secrets keep the stored ones.
[**update_integration_linear**](IntegrationsApi.md#update_integration_linear) | **PATCH** /v1/integrations/linear | Set the team issues are filed in (&#x60;teamId&#x60;, null stops automatic issues), the project and labels, and which store events file an issue (&#x60;events&#x60;).
[**update_integration_notion_page**](IntegrationsApi.md#update_integration_notion_page) | **PUT** /v1/integrations/notion/page | Sync under this Notion page: makes the Crossly Sales and Inventory databases (and Listings, when on) there now and queues the first full sync.
[**update_integration_notion_setting**](IntegrationsApi.md#update_integration_notion_setting) | **PATCH** /v1/integrations/notion/settings | Turn the optional Crossly Listings database on or off.
[**update_integration_quickbook_setting**](IntegrationsApi.md#update_integration_quickbook_setting) | **PATCH** /v1/integrations/quickbooks/settings | Change the sync settings: summary or per-order mode, start date, time zone, clearing account mode, COGS posting, the account mapping (role → QuickBooks account id) and the tax code.
[**update_integration_slack**](IntegrationsApi.md#update_integration_slack) | **PATCH** /v1/integrations/slack/{id} | Set the channel Crossly posts to (&#x60;channelId&#x60;, null to stop) and which events it posts (&#x60;notify&#x60;).
[**update_integration_supabase_project**](IntegrationsApi.md#update_integration_supabase_project) | **PUT** /v1/integrations/supabase/project | Sync into this Supabase project: creates the crossly schema there now and queues the first full sync.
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

# **create_integration_linear_issue**
> CreateIntegrationLinearIssueResponse create_integration_linear_issue()

Create a Linear issue from a listing, order, inventory item, workflow or marketplace connection, in the connection's team (or `teamId`). The body links back to the record in Crossly.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.integration.create_integration_linear_issue_request import CreateIntegrationLinearIssueRequest
from crossly.model.common.error import Error
from crossly.model.integration.create_integration_linear_issue_response import CreateIntegrationLinearIssueResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
    create_integration_linear_issue_request = CreateIntegrationLinearIssueRequest(
        record_type="connection",
        record_id="record_id_example",
        title="title_example",
        description="description_example",
        priority=3.14,
        team_id="team_id_example",
    ) # CreateIntegrationLinearIssueRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Create a Linear issue from a listing, order, inventory item, workflow or marketplace connection, in the connection's team (or `teamId`). The body links back to the record in Crossly.
        api_response = api_instance.create_integration_linear_issue(create_integration_linear_issue_request=create_integration_linear_issue_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->create_integration_linear_issue: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_integration_linear_issue_request** | **CreateIntegrationLinearIssueRequest**|  | [optional]

### Return type

**CreateIntegrationLinearIssueResponse**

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

# **create_integration_notion_connect_url**
> IntegrationResponse create_integration_notion_connect_url()

The Notion consent URL to open in a browser. Share one page in Notion's picker; Crossly makes its databases there.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.error import Error
from crossly.model.common.integration_response import IntegrationResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
        # The Notion consent URL to open in a browser. Share one page in Notion's picker; Crossly makes its databases there.
        api_response = api_instance.create_integration_notion_connect_url()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->create_integration_notion_connect_url: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**IntegrationResponse**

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

# **create_integration_notion_sync**
> IntegrationResponse2 create_integration_notion_sync()

Sync now: queue a full sync (changed rows written, rows gone from Crossly moved to the Notion trash).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.integration_response2 import IntegrationResponse2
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
        # Sync now: queue a full sync (changed rows written, rows gone from Crossly moved to the Notion trash).
        api_response = api_instance.create_integration_notion_sync()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->create_integration_notion_sync: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**IntegrationResponse2**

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

# **create_integration_quickbook_account_default**
> CreateIntegrationQuickbookStartResponse create_integration_quickbook_account_default()

Create the default accounts and items the company is missing (Marketplace Sales, Marketplace Fees, …) and map them.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.integration.create_integration_quickbook_start_response import CreateIntegrationQuickbookStartResponse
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
        # Create the default accounts and items the company is missing (Marketplace Sales, Marketplace Fees, …) and map them.
        api_response = api_instance.create_integration_quickbook_account_default()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->create_integration_quickbook_account_default: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**CreateIntegrationQuickbookStartResponse**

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

# **create_integration_quickbook_connect_url**
> IntegrationResponse create_integration_quickbook_connect_url()

Intuit's consent URL to open in a browser. Connecting lands on the QuickBooks settings page.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.error import Error
from crossly.model.common.integration_response import IntegrationResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
        # Intuit's consent URL to open in a browser. Connecting lands on the QuickBooks settings page.
        api_response = api_instance.create_integration_quickbook_connect_url()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->create_integration_quickbook_connect_url: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**IntegrationResponse**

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

# **create_integration_quickbook_doc_repost**
> CreateIntegrationQuickbookDocRepostResponse create_integration_quickbook_doc_repost(id)

Post a failed document, or one deleted or voided in QuickBooks, again (queued with the next sync).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.integration.create_integration_quickbook_doc_repost_response import CreateIntegrationQuickbookDocRepostResponse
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
        # Post a failed document, or one deleted or voided in QuickBooks, again (queued with the next sync).
        api_response = api_instance.create_integration_quickbook_doc_repost(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->create_integration_quickbook_doc_repost: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**CreateIntegrationQuickbookDocRepostResponse**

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

# **create_integration_quickbook_start**
> CreateIntegrationQuickbookStartResponse create_integration_quickbook_start()

Start syncing with the current settings: posts every sale since the start date, then keeps posting daily.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.integration.create_integration_quickbook_start_response import CreateIntegrationQuickbookStartResponse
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
        # Start syncing with the current settings: posts every sale since the start date, then keeps posting daily.
        api_response = api_instance.create_integration_quickbook_start()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->create_integration_quickbook_start: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**CreateIntegrationQuickbookStartResponse**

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

# **create_integration_quickbook_sync**
> IntegrationResponse2 create_integration_quickbook_sync()

Sync now: queue a sync (new sales and refunds assigned and posted, failed documents retried).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.integration_response2 import IntegrationResponse2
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
        # Sync now: queue a sync (new sales and refunds assigned and posted, failed documents retried).
        api_response = api_instance.create_integration_quickbook_sync()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->create_integration_quickbook_sync: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**IntegrationResponse2**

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

# **create_integration_slack_test**
> CreateIntegrationSlackTestResponse create_integration_slack_test(id)

Post a test message to the chosen channel.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.integration.create_integration_slack_test_response import CreateIntegrationSlackTestResponse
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
        # Post a test message to the chosen channel.
        api_response = api_instance.create_integration_slack_test(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->create_integration_slack_test: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**CreateIntegrationSlackTestResponse**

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

# **create_integration_supabase_connect_url**
> IntegrationResponse create_integration_supabase_connect_url()

The Supabase consent URL to open in a browser. After consent the seller lands on Settings › Integrations › Supabase to pick a project.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.error import Error
from crossly.model.common.integration_response import IntegrationResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
        # The Supabase consent URL to open in a browser. After consent the seller lands on Settings › Integrations › Supabase to pick a project.
        api_response = api_instance.create_integration_supabase_connect_url()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->create_integration_supabase_connect_url: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**IntegrationResponse**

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

# **create_integration_supabase_sync**
> IntegrationResponse2 create_integration_supabase_sync()

Sync now: queue a full sync (every row upserted, rows gone from Crossly removed).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.integration_response2 import IntegrationResponse2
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
        # Sync now: queue a full sync (every row upserted, rows gone from Crossly removed).
        api_response = api_instance.create_integration_supabase_sync()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->create_integration_supabase_sync: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**IntegrationResponse2**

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
        provider="webhook",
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
> DeleteLiveClipResponse delete_crm_integration(id)

Disconnect a CRM. Buyers stop flowing to it; its delivery log goes with it.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.error import Error
from crossly.model.live.delete_live_clip_response import DeleteLiveClipResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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

**DeleteLiveClipResponse**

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
> DeleteLiveClipResponse delete_design_tool(tool)

Disconnect Figma or Canva for the store.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.error import Error
from crossly.model.live.delete_live_clip_response import DeleteLiveClipResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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

**DeleteLiveClipResponse**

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

# **delete_discord**
> DeleteDiscordResponse delete_discord()

Disconnect your Discord account: alerts and store commands stop.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.discord.delete_discord_response import DeleteDiscordResponse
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
        # Disconnect your Discord account: alerts and store commands stop.
        api_response = api_instance.delete_discord()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->delete_discord: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**DeleteDiscordResponse**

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

# **delete_discord_feed**
> DeleteLiveClipResponse delete_discord_feed(id)

Turn off a store feed you set up in a Discord channel.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.error import Error
from crossly.model.live.delete_live_clip_response import DeleteLiveClipResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
        # Turn off a store feed you set up in a Discord channel.
        api_response = api_instance.delete_discord_feed(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->delete_discord_feed: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**DeleteLiveClipResponse**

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
> DeleteLiveClipResponse delete_email_provider(id)

Disconnect an email sender. The next newest becomes the default.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.error import Error
from crossly.model.live.delete_live_clip_response import DeleteLiveClipResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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

**DeleteLiveClipResponse**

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

# **delete_integration_linear**
> DeleteIntegrationLinearResponse delete_integration_linear()

Disconnect Linear from the store: the token is revoked at Linear and deleted from Crossly.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.error import Error
from crossly.model.integration.delete_integration_linear_response import DeleteIntegrationLinearResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
        # Disconnect Linear from the store: the token is revoked at Linear and deleted from Crossly.
        api_response = api_instance.delete_integration_linear()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->delete_integration_linear: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**DeleteIntegrationLinearResponse**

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

# **delete_integration_notion**
> IntegrationResponse3 delete_integration_notion()

Disconnect Notion for this store: Crossly revokes and forgets its token and stops syncing. The databases stay in Notion.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.integration_response3 import IntegrationResponse3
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
        # Disconnect Notion for this store: Crossly revokes and forgets its token and stops syncing. The databases stay in Notion.
        api_response = api_instance.delete_integration_notion()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->delete_integration_notion: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**IntegrationResponse3**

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

# **delete_integration_quickbook**
> IntegrationResponse3 delete_integration_quickbook()

Disconnect QuickBooks for this store: Crossly revokes and forgets its tokens and stops posting. Posted documents stay in QuickBooks.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.integration_response3 import IntegrationResponse3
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
        # Disconnect QuickBooks for this store: Crossly revokes and forgets its tokens and stops posting. Posted documents stay in QuickBooks.
        api_response = api_instance.delete_integration_quickbook()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->delete_integration_quickbook: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**IntegrationResponse3**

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

# **delete_integration_sentry**
> DeleteIntegrationSentryResponse delete_integration_sentry()

Disconnect the store's Sentry integration (its tokens are deleted).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.integration.delete_integration_sentry_response import DeleteIntegrationSentryResponse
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
        # Disconnect the store's Sentry integration (its tokens are deleted).
        api_response = api_instance.delete_integration_sentry()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->delete_integration_sentry: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**DeleteIntegrationSentryResponse**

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

# **delete_integration_sentry_link**
> SuccessResponse delete_integration_sentry_link(id)

Unlink one Sentry issue from its Crossly record.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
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
    api_instance = integrations_api.IntegrationsApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Unlink one Sentry issue from its Crossly record.
        api_response = api_instance.delete_integration_sentry_link(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->delete_integration_sentry_link: %s\n" % e)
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

# **delete_integration_slack**
> OkResponse delete_integration_slack(id)

Disconnect a Slack workspace from the store: Slack revokes the bot token and Crossly deletes it.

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
        # Disconnect a Slack workspace from the store: Slack revokes the bot token and Crossly deletes it.
        api_response = api_instance.delete_integration_slack(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->delete_integration_slack: %s\n" % e)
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

# **delete_integration_supabase**
> IntegrationResponse3 delete_integration_supabase()

Disconnect Supabase: Crossly forgets its tokens and stops syncing. The crossly tables stay in the project.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.integration_response3 import IntegrationResponse3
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
        # Disconnect Supabase: Crossly forgets its tokens and stops syncing. The crossly tables stay in the project.
        api_response = api_instance.delete_integration_supabase()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->delete_integration_supabase: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**IntegrationResponse3**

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
> DeleteLiveClipResponse delete_print_mail_credential(id)

Remove a print and mail account.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.error import Error
from crossly.model.live.delete_live_clip_response import DeleteLiveClipResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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

**DeleteLiveClipResponse**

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

# **get_discord**
> GetDiscordResponse get_discord()

Your Crossly Discord app link: Discord account, whether DMs reach you, install links, alert settings and channel feeds.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.discord.get_discord_response import GetDiscordResponse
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
        # Your Crossly Discord app link: Discord account, whether DMs reach you, install links, alert settings and channel feeds.
        api_response = api_instance.get_discord()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->get_discord: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetDiscordResponse**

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
from crossly.model.integration.get_integration_response import GetIntegrationResponse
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

# **get_integration_linear**
> GetIntegrationLinearResponse get_integration_linear()

The store's Linear connection: workspace, team, project, labels, event toggles and status (never a token). `configured` is false when this deployment has no Linear app.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.error import Error
from crossly.model.integration.get_integration_linear_response import GetIntegrationLinearResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
        # The store's Linear connection: workspace, team, project, labels, event toggles and status (never a token). `configured` is false when this deployment has no Linear app.
        api_response = api_instance.get_integration_linear()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->get_integration_linear: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetIntegrationLinearResponse**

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

# **get_integration_notion**
> IntegrationNotionResponse get_integration_notion()

The store's Notion sync: workspace, parent page, the Crossly databases, last sync, rows per database, the last error.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.error import Error
from crossly.model.common.integration_notion_response import IntegrationNotionResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
        # The store's Notion sync: workspace, parent page, the Crossly databases, last sync, rows per database, the last error.
        api_response = api_instance.get_integration_notion()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->get_integration_notion: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**IntegrationNotionResponse**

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

# **get_integration_quickbook**
> GetIntegrationQuickbookResponse get_integration_quickbook()

The store's QuickBooks Online connection: company, settings, last sync, failed and out-of-sync documents, the last error.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.error import Error
from crossly.model.integration.get_integration_quickbook_response import GetIntegrationQuickbookResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
        # The store's QuickBooks Online connection: company, settings, last sync, failed and out-of-sync documents, the last error.
        api_response = api_instance.get_integration_quickbook()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->get_integration_quickbook: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetIntegrationQuickbookResponse**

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

# **get_integration_sentry**
> GetIntegrationSentryResponse get_integration_sentry()

The store's Sentry integration: configured, install link, linked org and status.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.error import Error
from crossly.model.integration.get_integration_sentry_response import GetIntegrationSentryResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
        # The store's Sentry integration: configured, install link, linked org and status.
        api_response = api_instance.get_integration_sentry()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->get_integration_sentry: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetIntegrationSentryResponse**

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

# **get_integration_slack**
> GetIntegrationSlackResponse get_integration_slack()

The store's Slack workspaces: channel, event toggles and status (never a token). `configured` is false when this deployment has no Slack app.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.error import Error
from crossly.model.integration.get_integration_slack_response import GetIntegrationSlackResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
        # The store's Slack workspaces: channel, event toggles and status (never a token). `configured` is false when this deployment has no Slack app.
        api_response = api_instance.get_integration_slack()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->get_integration_slack: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetIntegrationSlackResponse**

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

# **get_integration_slack_channel**
> GetIntegrationSlackChannelResponse get_integration_slack_channel(id)

Channels the Crossly bot can see in that workspace (public, and private ones it was invited to).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.integration.get_integration_slack_channel_response import GetIntegrationSlackChannelResponse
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
        # Channels the Crossly bot can see in that workspace (public, and private ones it was invited to).
        api_response = api_instance.get_integration_slack_channel(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->get_integration_slack_channel: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetIntegrationSlackChannelResponse**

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

# **get_integration_supabase**
> GetIntegrationSupabaseResponse get_integration_supabase()

Supabase sync status: the project, the crossly schema version, last sync, row counts per table, the last error.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.error import Error
from crossly.model.integration.get_integration_supabase_response import GetIntegrationSupabaseResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
        # Supabase sync status: the project, the crossly schema version, last sync, row counts per table, the last error.
        api_response = api_instance.get_integration_supabase()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->get_integration_supabase: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetIntegrationSupabaseResponse**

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

# **list_integration_linear_issues**
> ListIntegrationLinearIssuesResponse list_integration_linear_issues()

Linear issues Crossly filed for the store (newest first): by store events and by hand. Filter by `recordType` + `recordId`, or `state`.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.error import Error
from crossly.model.integration.list_integration_linear_issues_response import ListIntegrationLinearIssuesResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
    record_type = "connection" # str |  (optional)
    record_id = "recordId_example" # str |  (optional)
    state = "open" # str |  (optional)
    limit = 3.14 # float |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Linear issues Crossly filed for the store (newest first): by store events and by hand. Filter by `recordType` + `recordId`, or `state`.
        api_response = api_instance.list_integration_linear_issues(record_type=record_type, record_id=record_id, state=state, limit=limit)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->list_integration_linear_issues: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **record_type** | **str**|  | [optional]
 **record_id** | **str**|  | [optional]
 **state** | **str**|  | [optional]
 **limit** | **float**|  | [optional]

### Return type

**ListIntegrationLinearIssuesResponse**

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

# **list_integration_linear_team_labels**
> ListIntegrationLinearTeamLabelsResponse list_integration_linear_team_labels(team_id)

A Linear team's labels and the workspace's labels, for `labelIds`.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.error import Error
from crossly.model.integration.list_integration_linear_team_labels_response import ListIntegrationLinearTeamLabelsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
    team_id = "teamId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # A Linear team's labels and the workspace's labels, for `labelIds`.
        api_response = api_instance.list_integration_linear_team_labels(team_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->list_integration_linear_team_labels: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **team_id** | **str**|  |

### Return type

**ListIntegrationLinearTeamLabelsResponse**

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

# **list_integration_linear_team_projects**
> ListIntegrationQuickbookTaxCodesResponse list_integration_linear_team_projects(team_id)

A Linear team's projects, for `projectId`.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.integration.list_integration_quickbook_tax_codes_response import ListIntegrationQuickbookTaxCodesResponse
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
    team_id = "teamId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # A Linear team's projects, for `projectId`.
        api_response = api_instance.list_integration_linear_team_projects(team_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->list_integration_linear_team_projects: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **team_id** | **str**|  |

### Return type

**ListIntegrationQuickbookTaxCodesResponse**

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

# **list_integration_linear_teams**
> ListIntegrationLinearTeamsResponse list_integration_linear_teams()

Teams in the connected Linear workspace, for `teamId`.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.error import Error
from crossly.model.integration.list_integration_linear_teams_response import ListIntegrationLinearTeamsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
        # Teams in the connected Linear workspace, for `teamId`.
        api_response = api_instance.list_integration_linear_teams()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->list_integration_linear_teams: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListIntegrationLinearTeamsResponse**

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

# **list_integration_notion_pages**
> ListIntegrationNotionPagesResponse list_integration_notion_pages()

The Notion pages shared with Crossly (id, title, url, icon), to pick the one the databases go under.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.error import Error
from crossly.model.integration.list_integration_notion_pages_response import ListIntegrationNotionPagesResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
        # The Notion pages shared with Crossly (id, title, url, icon), to pick the one the databases go under.
        api_response = api_instance.list_integration_notion_pages()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->list_integration_notion_pages: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListIntegrationNotionPagesResponse**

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

# **list_integration_quickbook_accounts**
> ListIntegrationQuickbookAccountsResponse list_integration_quickbook_accounts()

The QuickBooks company's active accounts (id, name, type), for the account mapping.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.error import Error
from crossly.model.integration.list_integration_quickbook_accounts_response import ListIntegrationQuickbookAccountsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
        # The QuickBooks company's active accounts (id, name, type), for the account mapping.
        api_response = api_instance.list_integration_quickbook_accounts()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->list_integration_quickbook_accounts: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListIntegrationQuickbookAccountsResponse**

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

# **list_integration_quickbook_docs**
> ListIntegrationQuickbookDocsResponse list_integration_quickbook_docs()

Sync history: the QuickBooks documents Crossly posted or will post, newest first, with status and error. Page with `cursor`.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.integration.list_integration_quickbook_docs_response import ListIntegrationQuickbookDocsResponse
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
    status = "pending" # str |  (optional)
    limit = 3.14 # float |  (optional)
    cursor = "cursor_example" # str |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Sync history: the QuickBooks documents Crossly posted or will post, newest first, with status and error. Page with `cursor`.
        api_response = api_instance.list_integration_quickbook_docs(status=status, limit=limit, cursor=cursor)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->list_integration_quickbook_docs: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **status** | **str**|  | [optional]
 **limit** | **float**|  | [optional]
 **cursor** | **str**|  | [optional]

### Return type

**ListIntegrationQuickbookDocsResponse**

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

# **list_integration_quickbook_tax_codes**
> ListIntegrationQuickbookTaxCodesResponse list_integration_quickbook_tax_codes()

The QuickBooks company's tax codes (companies outside the US pick the exempt one every line carries).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.integration.list_integration_quickbook_tax_codes_response import ListIntegrationQuickbookTaxCodesResponse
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
        # The QuickBooks company's tax codes (companies outside the US pick the exempt one every line carries).
        api_response = api_instance.list_integration_quickbook_tax_codes()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->list_integration_quickbook_tax_codes: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListIntegrationQuickbookTaxCodesResponse**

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

# **list_integration_sentry_actions**
> ListIntegrationSentryActionsResponse list_integration_sentry_actions()

The Sentry Alert Action log: each alert event Crossly acted on and what it did.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.integration.list_integration_sentry_actions_response import ListIntegrationSentryActionsResponse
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
        # The Sentry Alert Action log: each alert event Crossly acted on and what it did.
        api_response = api_instance.list_integration_sentry_actions()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->list_integration_sentry_actions: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListIntegrationSentryActionsResponse**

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

# **list_integration_sentry_links**
> ListIntegrationSentryLinksResponse list_integration_sentry_links()

Sentry issues linked to the store's listings, orders and workflow runs.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.integration.list_integration_sentry_links_response import ListIntegrationSentryLinksResponse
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
    record_type = "listing" # str |  (optional)
    record_id = "recordId_example" # str |  (optional)
    limit = 3.14 # float |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Sentry issues linked to the store's listings, orders and workflow runs.
        api_response = api_instance.list_integration_sentry_links(record_type=record_type, record_id=record_id, limit=limit)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->list_integration_sentry_links: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **record_type** | **str**|  | [optional]
 **record_id** | **str**|  | [optional]
 **limit** | **float**|  | [optional]

### Return type

**ListIntegrationSentryLinksResponse**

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

# **list_integration_supabase_projects**
> ListIntegrationSupabaseProjectsResponse list_integration_supabase_projects()

The connected Supabase account's projects (ref, name, region, status), to pick one.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.integration.list_integration_supabase_projects_response import ListIntegrationSupabaseProjectsResponse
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
        # The connected Supabase account's projects (ref, name, region, status), to pick one.
        api_response = api_instance.list_integration_supabase_projects()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->list_integration_supabase_projects: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListIntegrationSupabaseProjectsResponse**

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

# **update_discord_alert**
> UpdateDiscordAlertResponse update_discord_alert()

Which alerts reach you in Discord, and instant or one daily summary at an hour of your timezone.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.discord.update_discord_alert_response import UpdateDiscordAlertResponse
from crossly.model.discord.update_discord_alert_request import UpdateDiscordAlertRequest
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
    update_discord_alert_request = UpdateDiscordAlertRequest(
        muted=[
            UpdateDiscordAlertRequestMutedItem("message"),
        ],
        mode="daily",
        daily_hour=3.14,
    ) # UpdateDiscordAlertRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Which alerts reach you in Discord, and instant or one daily summary at an hour of your timezone.
        api_response = api_instance.update_discord_alert(update_discord_alert_request=update_discord_alert_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->update_discord_alert: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_discord_alert_request** | **UpdateDiscordAlertRequest**|  | [optional]

### Return type

**UpdateDiscordAlertResponse**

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

# **update_integration_linear**
> UpdateIntegrationLinearResponse update_integration_linear()

Set the team issues are filed in (`teamId`, null stops automatic issues), the project and labels, and which store events file an issue (`events`).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.integration.update_integration_linear_response import UpdateIntegrationLinearResponse
from crossly.model.integration.update_integration_linear_request import UpdateIntegrationLinearRequest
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
    update_integration_linear_request = UpdateIntegrationLinearRequest(
        team_id="team_id_example",
        project_id="project_id_example",
        label_ids=[
            "label_ids_example",
        ],
        events=UpdateIntegrationLinearRequestEvents(
            connection_lost=True,
            publish_failed=True,
            automation_failed=True,
            low_stock=True,
            return_requested=True,
        ),
    ) # UpdateIntegrationLinearRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Set the team issues are filed in (`teamId`, null stops automatic issues), the project and labels, and which store events file an issue (`events`).
        api_response = api_instance.update_integration_linear(update_integration_linear_request=update_integration_linear_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->update_integration_linear: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_integration_linear_request** | **UpdateIntegrationLinearRequest**|  | [optional]

### Return type

**UpdateIntegrationLinearResponse**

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

# **update_integration_notion_page**
> IntegrationNotionResponse update_integration_notion_page()

Sync under this Notion page: makes the Crossly Sales and Inventory databases (and Listings, when on) there now and queues the first full sync.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.integration.update_integration_notion_page_request import UpdateIntegrationNotionPageRequest
from crossly.model.common.error import Error
from crossly.model.common.integration_notion_response import IntegrationNotionResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
    update_integration_notion_page_request = UpdateIntegrationNotionPageRequest(
        page_id="page_id_example",
    ) # UpdateIntegrationNotionPageRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Sync under this Notion page: makes the Crossly Sales and Inventory databases (and Listings, when on) there now and queues the first full sync.
        api_response = api_instance.update_integration_notion_page(update_integration_notion_page_request=update_integration_notion_page_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->update_integration_notion_page: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_integration_notion_page_request** | **UpdateIntegrationNotionPageRequest**|  | [optional]

### Return type

**IntegrationNotionResponse**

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

# **update_integration_notion_setting**
> IntegrationNotionResponse update_integration_notion_setting()

Turn the optional Crossly Listings database on or off.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.error import Error
from crossly.model.common.integration_notion_response import IntegrationNotionResponse
from crossly.model.integration.update_integration_notion_setting_request import UpdateIntegrationNotionSettingRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
    update_integration_notion_setting_request = UpdateIntegrationNotionSettingRequest(
        listings=True,
    ) # UpdateIntegrationNotionSettingRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Turn the optional Crossly Listings database on or off.
        api_response = api_instance.update_integration_notion_setting(update_integration_notion_setting_request=update_integration_notion_setting_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->update_integration_notion_setting: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_integration_notion_setting_request** | **UpdateIntegrationNotionSettingRequest**|  | [optional]

### Return type

**IntegrationNotionResponse**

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

# **update_integration_quickbook_setting**
> GetIntegrationQuickbookResponse update_integration_quickbook_setting()

Change the sync settings: summary or per-order mode, start date, time zone, clearing account mode, COGS posting, the account mapping (role → QuickBooks account id) and the tax code.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.error import Error
from crossly.model.integration.get_integration_quickbook_response import GetIntegrationQuickbookResponse
from crossly.model.integration.update_integration_quickbook_setting_request import UpdateIntegrationQuickbookSettingRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
    update_integration_quickbook_setting_request = UpdateIntegrationQuickbookSettingRequest(
        mode="summary",
        start_date="start_date_example",
        timezone="timezone_example",
        clearing="single",
        post_cogs=True,
        accounts=UpdateIntegrationQuickbookSettingRequestAccounts(
            sales="sales_example",
            shipping_income="shipping_income_example",
            fees="fees_example",
            shipping_expense="shipping_expense_example",
            clearing="clearing_example",
            cogs="cogs_example",
            inventory_asset="inventory_asset_example",
        ),
        tax_code_id="tax_code_id_example",
    ) # UpdateIntegrationQuickbookSettingRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Change the sync settings: summary or per-order mode, start date, time zone, clearing account mode, COGS posting, the account mapping (role → QuickBooks account id) and the tax code.
        api_response = api_instance.update_integration_quickbook_setting(update_integration_quickbook_setting_request=update_integration_quickbook_setting_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->update_integration_quickbook_setting: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_integration_quickbook_setting_request** | **UpdateIntegrationQuickbookSettingRequest**|  | [optional]

### Return type

**GetIntegrationQuickbookResponse**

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

# **update_integration_slack**
> UpdateIntegrationSlackResponse update_integration_slack(id)

Set the channel Crossly posts to (`channelId`, null to stop) and which events it posts (`notify`).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.integration.update_integration_slack_response import UpdateIntegrationSlackResponse
from crossly.model.common.error import Error
from crossly.model.integration.update_integration_slack_request import UpdateIntegrationSlackRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
    update_integration_slack_request = UpdateIntegrationSlackRequest(
        channel_id="channel_id_example",
        notify={
            "key": None,
        },
    ) # UpdateIntegrationSlackRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Set the channel Crossly posts to (`channelId`, null to stop) and which events it posts (`notify`).
        api_response = api_instance.update_integration_slack(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->update_integration_slack: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Set the channel Crossly posts to (`channelId`, null to stop) and which events it posts (`notify`).
        api_response = api_instance.update_integration_slack(id, update_integration_slack_request=update_integration_slack_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->update_integration_slack: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_integration_slack_request** | **UpdateIntegrationSlackRequest**|  | [optional]

### Return type

**UpdateIntegrationSlackResponse**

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

# **update_integration_supabase_project**
> GetIntegrationSupabaseResponse update_integration_supabase_project()

Sync into this Supabase project: creates the crossly schema there now and queues the first full sync.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import integrations_api
from crossly.model.common.error import Error
from crossly.model.integration.get_integration_supabase_response import GetIntegrationSupabaseResponse
from crossly.model.integration.update_integration_supabase_project_request import UpdateIntegrationSupabaseProjectRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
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
    update_integration_supabase_project_request = UpdateIntegrationSupabaseProjectRequest(
        ref="ref_example",
    ) # UpdateIntegrationSupabaseProjectRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Sync into this Supabase project: creates the crossly schema there now and queues the first full sync.
        api_response = api_instance.update_integration_supabase_project(update_integration_supabase_project_request=update_integration_supabase_project_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling IntegrationsApi->update_integration_supabase_project: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_integration_supabase_project_request** | **UpdateIntegrationSupabaseProjectRequest**|  | [optional]

### Return type

**GetIntegrationSupabaseResponse**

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

