# crossly.AutomationApi

All URIs are relative to *https://crossly.net/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_automation_pause**](AutomationApi.md#create_automation_pause) | **POST** /v1/automation/pause | Pause every automation of the store.
[**create_automation_resume**](AutomationApi.md#create_automation_resume) | **POST** /v1/automation/resume | Resume the store&#39;s automations.
[**create_automation_rule**](AutomationApi.md#create_automation_rule) | **POST** /v1/automation/rules | Create an automation rule.
[**create_automation_rule_import**](AutomationApi.md#create_automation_rule_import) | **POST** /v1/automation/rules/import | Import one or more rules from recipe JSON (single or bundle).
[**create_automation_rule_run_now**](AutomationApi.md#create_automation_rule_run_now) | **POST** /v1/automation/rules/{id}/run-now | Fire an automation rule immediately.
[**create_automation_rule_toggle**](AutomationApi.md#create_automation_rule_toggle) | **POST** /v1/automation/rules/{id}/toggle | Flip an automation rule between active and inactive.
[**create_automation_rule_validate_recipe**](AutomationApi.md#create_automation_rule_validate_recipe) | **POST** /v1/automation/rules/validate-recipe | Dry-run validate one or more recipes against the live catalog.
[**create_automation_sharing_schedule**](AutomationApi.md#create_automation_sharing_schedule) | **POST** /v1/automation/sharing-schedules | Create a sharing schedule for one marketplace: action (share | bump), source (closet | party with partyIds), order, pace, perRunCap, dailyCap, window { start, end }, days (0 &#x3D; Sunday), roundsPerDay, timezone, filters, followBack, returnShare. Unsent settings default; it starts on unless enabled is false.
[**create_automation_sharing_schedule_run**](AutomationApi.md#create_automation_sharing_schedule_run) | **POST** /v1/automation/sharing-schedules/{id}/run | Share now: run one round of the schedule right away (the store&#39;s automation guardrails still apply).
[**create_reprice_event_approve**](AutomationApi.md#create_reprice_event_approve) | **POST** /v1/reprice-events/{id}/approve | Apply a pending reprice proposal: the recorded price goes to the recorded platform listing. Proposals older than three days expire instead.
[**create_reprice_event_skip**](AutomationApi.md#create_reprice_event_skip) | **POST** /v1/reprice-events/{id}/skip | Skip a pending reprice proposal; the price stays as it is.
[**create_repricing_assignment**](AutomationApi.md#create_repricing_assignment) | **POST** /v1/repricing/assignments | Reprice a listing set, a saved listings view or a category with one strategy. The floor is never breached (breakEvenFloor raises it to cover cost); approvalMode \&quot;ask\&quot; records each change for approval instead of applying it.
[**delete_automation_rule**](AutomationApi.md#delete_automation_rule) | **DELETE** /v1/automation/rules/{id} | Delete an automation rule.
[**delete_automation_sharing_schedule**](AutomationApi.md#delete_automation_sharing_schedule) | **DELETE** /v1/automation/sharing-schedules/{id} | Remove a sharing schedule. Its workflow is archived; its runs stay readable.
[**delete_repricing_assignment**](AutomationApi.md#delete_repricing_assignment) | **DELETE** /v1/repricing/assignments/{id} | Stop a repricing assignment. Its past decisions stay in /v1/reprice-events.
[**get_automation_activity**](AutomationApi.md#get_automation_activity) | **GET** /v1/automation/activity | What your sharing and engagement bots did, what runs next, and today&#39;s cap usage.
[**get_automation_activity_outcome**](AutomationApi.md#get_automation_activity_outcome) | **GET** /v1/automation/activity/outcomes | What sharing and relisting earned: likes, offers and sales in the 72 hours after.
[**get_automation_auto_print**](AutomationApi.md#get_automation_auto_print) | **GET** /v1/automation/auto-print | Whether labels print automatically: enabled, workflowId, lastPrintedAt, printedToday.
[**get_automation_catalog**](AutomationApi.md#get_automation_catalog) | **GET** /v1/automation/catalog | Supported triggerType / actionType / conditionType values for automation rules.
[**get_automation_guardrail**](AutomationApi.md#get_automation_guardrail) | **GET** /v1/automation/guardrails | Get the store&#39;s automation guardrails.
[**get_automation_guardrail_usage**](AutomationApi.md#get_automation_guardrail_usage) | **GET** /v1/automation/guardrails/usage | Get today&#39;s automation usage against the daily limits.
[**get_automation_rule**](AutomationApi.md#get_automation_rule) | **GET** /v1/automation/rules/{id} | Get a single automation rule.
[**get_automation_rule_export**](AutomationApi.md#get_automation_rule_export) | **GET** /v1/automation/rules/export | Export the user&#39;s full rule library as a portable recipe bundle.
[**get_automation_rule_export_by_id**](AutomationApi.md#get_automation_rule_export_by_id) | **GET** /v1/automation/rules/{id}/export | Export a single automation rule as a portable recipe.
[**get_automation_sharing_schedule**](AutomationApi.md#get_automation_sharing_schedule) | **GET** /v1/automation/sharing-schedules/{id} | One sharing schedule.
[**get_repricing_strategy**](AutomationApi.md#get_repricing_strategy) | **GET** /v1/repricing/strategies | The repricing strategies with the settings each takes, the settings every strategy takes, how often an assignment can check, and the approval modes.
[**list_automation_activity_events**](AutomationApi.md#list_automation_activity_events) | **GET** /v1/automation/activity/events | The activity tracker: every share, relist, bump, offer and follow your automations made.
[**list_automation_rules**](AutomationApi.md#list_automation_rules) | **GET** /v1/automation/rules | List automation rules.
[**list_automation_runs**](AutomationApi.md#list_automation_runs) | **GET** /v1/automation/runs | Per-fire history for automation rules and workflow chain runs.
[**list_automation_sharing_schedule_options**](AutomationApi.md#list_automation_sharing_schedule_options) | **GET** /v1/automation/sharing-schedules/options | Every marketplace a sharing schedule can run on, with what it supports: share and/or bump, parties, follow-back and return shares.
[**list_automation_sharing_schedules**](AutomationApi.md#list_automation_sharing_schedules) | **GET** /v1/automation/sharing-schedules | Sharing schedules: per marketplace, what is shared or bumped, in which order and pace, in which active window, how many rounds a day, with on/off, the last and the next run.
[**list_reprice_events**](AutomationApi.md#list_reprice_events) | **GET** /v1/reprice-events | Reprice decisions, newest first: applied, held at a floor, or pending approval (pending&#x3D;true for only those waiting).
[**list_repricing_assignments**](AutomationApi.md#list_repricing_assignments) | **GET** /v1/repricing/assignments | Repricing assignments: which listings are repriced with which strategy, floor and approval mode, with the last price moved, the next check and how many changes wait for approval.
[**update_automation_auto_print**](AutomationApi.md#update_automation_auto_print) | **PUT** /v1/automation/auto-print | Turn auto-print labels on or off. On creates the one \&quot;Auto-print labels\&quot; workflow (or re-enables it); it never buys a label; labels print once per parcel and only while your print agent is online. Pause and quiet hours apply.
[**update_automation_guardrail**](AutomationApi.md#update_automation_guardrail) | **PUT** /v1/automation/guardrails | Update the store&#39;s automation guardrails.
[**update_automation_rule**](AutomationApi.md#update_automation_rule) | **PUT** /v1/automation/rules/{id} | Update an automation rule (full replace).
[**update_automation_sharing_schedule**](AutomationApi.md#update_automation_sharing_schedule) | **PATCH** /v1/automation/sharing-schedules/{id} | Change a sharing schedule (any setting; the marketplace is fixed), or pause / resume it with enabled.
[**update_repricing_assignment**](AutomationApi.md#update_repricing_assignment) | **PATCH** /v1/repricing/assignments/{id} | Change a repricing assignment (any field; a new strategy starts from the params sent with it), or pause / resume it with enabled.


# **create_automation_pause**
> AutomationResponse create_automation_pause()

Pause every automation of the store.

Runs still start and queue, but every step that shares, follows, relists, sends offers or changes prices skips with \"Paused\". `until` (ISO time) lifts the pause by itself; without it the pause holds until resumed.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import automation_api
from crossly.model.common.automation_response import AutomationResponse
from crossly.model.common.error import Error
from crossly.model.automation.create_automation_pause_request import CreateAutomationPauseRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = automation_api.AutomationApi(api_client)
    create_automation_pause_request = CreateAutomationPauseRequest(
        until="until_example",
    ) # CreateAutomationPauseRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Pause every automation of the store.
        api_response = api_instance.create_automation_pause(create_automation_pause_request=create_automation_pause_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AutomationApi->create_automation_pause: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_automation_pause_request** | **CreateAutomationPauseRequest**|  | [optional]

### Return type

**AutomationResponse**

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

# **create_automation_resume**
> AutomationResponse create_automation_resume()

Resume the store's automations.

Lifts the pause.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import automation_api
from crossly.model.common.automation_response import AutomationResponse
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
    api_instance = automation_api.AutomationApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Resume the store's automations.
        api_response = api_instance.create_automation_resume()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AutomationApi->create_automation_resume: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**AutomationResponse**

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

# **create_automation_rule**
> ListAutomationRulesItem create_automation_rule()

Create an automation rule.

Deprecated: automation rules are workflows now. Use /v1/workflows.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import automation_api
from crossly.model.automation.list_automation_rules_item import ListAutomationRulesItem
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
    api_instance = automation_api.AutomationApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Create an automation rule.
        api_response = api_instance.create_automation_rule()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AutomationApi->create_automation_rule: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListAutomationRulesItem**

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

# **create_automation_rule_import**
> CreateAutomationRuleImportResponse create_automation_rule_import(create_automation_rule_import_request)

Import one or more rules from recipe JSON (single or bundle).

Deprecated: automation rules are workflows now. Use /v1/workflows.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import automation_api
from crossly.model.common.error import Error
from crossly.model.automation.create_automation_rule_import_response import CreateAutomationRuleImportResponse
from crossly.model.automation.create_automation_rule_import_request import CreateAutomationRuleImportRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = automation_api.AutomationApi(api_client)
    create_automation_rule_import_request = CreateAutomationRuleImportRequest(
        schema_version=3.14,
        name="name_example",
        trigger=CreateAutomationRuleImportRequestOneOfTrigger(
            type="type_example",
            config={
                "key": None,
            },
        ),
        action=CreateAutomationRuleImportRequestOneOfTrigger(
            type="type_example",
            config={
                "key": None,
            },
        ),
        schema="schema_example",
        description="description_example",
        condition=CreateAutomationRuleImportRequestOneOfTrigger(
            type="type_example",
            config={
                "key": None,
            },
        ),
        platforms=[
            "platforms_example",
        ],
        metadata=CreateAutomationRuleImportRequestOneOfMetadata(
            author="author_example",
            source_url="source_url_example",
            tags=[
                "tags_example",
            ],
        ),
        recipes=[
            CreateAutomationRuleImportRequestOneOf1Recipes(
                schema_version=3.14,
                name="name_example",
                trigger={
                    "key": None,
                },
                action={
                    "key": None,
                },
                schema="schema_example",
                description="description_example",
                condition={
                    "key": None,
                },
                platforms=[
                    "platforms_example",
                ],
                metadata={
                    "key": None,
                },
            ),
        ],
        exported_at="exported_at_example",
    ) # CreateAutomationRuleImportRequest | 
    activate = False # bool |  (optional) if omitted the server will use the default value of False

    # example passing only required values which don't have defaults set
    try:
        # Import one or more rules from recipe JSON (single or bundle).
        api_response = api_instance.create_automation_rule_import(create_automation_rule_import_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AutomationApi->create_automation_rule_import: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Import one or more rules from recipe JSON (single or bundle).
        api_response = api_instance.create_automation_rule_import(create_automation_rule_import_request, activate=activate)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AutomationApi->create_automation_rule_import: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_automation_rule_import_request** | **CreateAutomationRuleImportRequest**|  |
 **activate** | **bool**|  | [optional] if omitted the server will use the default value of False

### Return type

**CreateAutomationRuleImportResponse**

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

# **create_automation_rule_run_now**
> CreateAutomationRuleRunNowResponse create_automation_rule_run_now(id)

Fire an automation rule immediately.

Deprecated: automation rules are workflows now. Use /v1/workflows.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import automation_api
from crossly.model.automation.create_automation_rule_run_now_response import CreateAutomationRuleRunNowResponse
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
    api_instance = automation_api.AutomationApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Fire an automation rule immediately.
        api_response = api_instance.create_automation_rule_run_now(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AutomationApi->create_automation_rule_run_now: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**CreateAutomationRuleRunNowResponse**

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

# **create_automation_rule_toggle**
> GetAutomationRuleResponse create_automation_rule_toggle(id)

Flip an automation rule between active and inactive.

Deprecated: automation rules are workflows now. Use /v1/workflows.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import automation_api
from crossly.model.common.error import Error
from crossly.model.automation.get_automation_rule_response import GetAutomationRuleResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = automation_api.AutomationApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Flip an automation rule between active and inactive.
        api_response = api_instance.create_automation_rule_toggle(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AutomationApi->create_automation_rule_toggle: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetAutomationRuleResponse**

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

# **create_automation_rule_validate_recipe**
> CreateAutomationRuleValidateRecipeResponse create_automation_rule_validate_recipe(create_automation_rule_validate_recipe_request)

Dry-run validate one or more recipes against the live catalog.

Deprecated: automation rules are workflows now. Use /v1/workflows.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import automation_api
from crossly.model.automation.create_automation_rule_validate_recipe_response import CreateAutomationRuleValidateRecipeResponse
from crossly.model.common.error import Error
from crossly.model.automation.create_automation_rule_validate_recipe_request import CreateAutomationRuleValidateRecipeRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = automation_api.AutomationApi(api_client)
    create_automation_rule_validate_recipe_request = CreateAutomationRuleValidateRecipeRequest(
        schema_version=3.14,
        name="name_example",
        trigger=CreateAutomationRuleImportRequestOneOfTrigger(
            type="type_example",
            config={
                "key": None,
            },
        ),
        action=CreateAutomationRuleImportRequestOneOfTrigger(
            type="type_example",
            config={
                "key": None,
            },
        ),
        schema="schema_example",
        description="description_example",
        condition=CreateAutomationRuleImportRequestOneOfTrigger(
            type="type_example",
            config={
                "key": None,
            },
        ),
        platforms=[
            "platforms_example",
        ],
        metadata=CreateAutomationRuleImportRequestOneOfMetadata(
            author="author_example",
            source_url="source_url_example",
            tags=[
                "tags_example",
            ],
        ),
        recipes=[
            CreateAutomationRuleImportRequestOneOf1Recipes(
                schema_version=3.14,
                name="name_example",
                trigger={
                    "key": None,
                },
                action={
                    "key": None,
                },
                schema="schema_example",
                description="description_example",
                condition={
                    "key": None,
                },
                platforms=[
                    "platforms_example",
                ],
                metadata={
                    "key": None,
                },
            ),
        ],
        exported_at="exported_at_example",
    ) # CreateAutomationRuleValidateRecipeRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Dry-run validate one or more recipes against the live catalog.
        api_response = api_instance.create_automation_rule_validate_recipe(create_automation_rule_validate_recipe_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AutomationApi->create_automation_rule_validate_recipe: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_automation_rule_validate_recipe_request** | **CreateAutomationRuleValidateRecipeRequest**|  |

### Return type

**CreateAutomationRuleValidateRecipeResponse**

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

# **create_automation_sharing_schedule**
> AutomationSharingScheduleResponse create_automation_sharing_schedule()

Create a sharing schedule for one marketplace: action (share | bump), source (closet | party with partyIds), order, pace, perRunCap, dailyCap, window { start, end }, days (0 = Sunday), roundsPerDay, timezone, filters, followBack, returnShare. Unsent settings default; it starts on unless enabled is false.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import automation_api
from crossly.model.common.error import Error
from crossly.model.common.automation_sharing_schedule_response import AutomationSharingScheduleResponse
from crossly.model.automation.create_automation_sharing_schedule_request import CreateAutomationSharingScheduleRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = automation_api.AutomationApi(api_client)
    create_automation_sharing_schedule_request = CreateAutomationSharingScheduleRequest(
        platform="platform_example",
        action="share",
        source="party",
        party_ids=[
            "party_ids_example",
        ],
        order="top_down",
        pace="gentle",
        per_run_cap=3.14,
        daily_cap=3.14,
        window=StartEnd(
            start="start_example",
            end="end_example",
        ),
        days=[
            3.14,
        ],
        rounds_per_day=3.14,
        timezone="timezone_example",
        filters=ListAutomationSharingSchedulesItemConfigFilters(
            price_min_cents=3.14,
            price_max_cents=3.14,
            min_age_days=3.14,
            max_age_days=3.14,
            category="category_example",
        ),
        follow_back=True,
        return_share=True,
        name="name_example",
        enabled=True,
    ) # CreateAutomationSharingScheduleRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Create a sharing schedule for one marketplace: action (share | bump), source (closet | party with partyIds), order, pace, perRunCap, dailyCap, window { start, end }, days (0 = Sunday), roundsPerDay, timezone, filters, followBack, returnShare. Unsent settings default; it starts on unless enabled is false.
        api_response = api_instance.create_automation_sharing_schedule(create_automation_sharing_schedule_request=create_automation_sharing_schedule_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AutomationApi->create_automation_sharing_schedule: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_automation_sharing_schedule_request** | **CreateAutomationSharingScheduleRequest**|  | [optional]

### Return type

**AutomationSharingScheduleResponse**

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

# **create_automation_sharing_schedule_run**
> CreateAutomationSharingScheduleRunResponse create_automation_sharing_schedule_run(id)

Share now: run one round of the schedule right away (the store's automation guardrails still apply).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import automation_api
from crossly.model.common.error import Error
from crossly.model.automation.create_automation_sharing_schedule_run_response import CreateAutomationSharingScheduleRunResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = automation_api.AutomationApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Share now: run one round of the schedule right away (the store's automation guardrails still apply).
        api_response = api_instance.create_automation_sharing_schedule_run(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AutomationApi->create_automation_sharing_schedule_run: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**CreateAutomationSharingScheduleRunResponse**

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

# **create_reprice_event_approve**
> CreateRepriceEventSkipResponse create_reprice_event_approve(id)

Apply a pending reprice proposal: the recorded price goes to the recorded platform listing. Proposals older than three days expire instead.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import automation_api
from crossly.model.common.create_reprice_event_skip_response import CreateRepriceEventSkipResponse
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
    api_instance = automation_api.AutomationApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Apply a pending reprice proposal: the recorded price goes to the recorded platform listing. Proposals older than three days expire instead.
        api_response = api_instance.create_reprice_event_approve(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AutomationApi->create_reprice_event_approve: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**CreateRepriceEventSkipResponse**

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

# **create_reprice_event_skip**
> CreateRepriceEventSkipResponse create_reprice_event_skip(id)

Skip a pending reprice proposal; the price stays as it is.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import automation_api
from crossly.model.common.create_reprice_event_skip_response import CreateRepriceEventSkipResponse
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
    api_instance = automation_api.AutomationApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Skip a pending reprice proposal; the price stays as it is.
        api_response = api_instance.create_reprice_event_skip(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AutomationApi->create_reprice_event_skip: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**CreateRepriceEventSkipResponse**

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

# **create_repricing_assignment**
> CreateRepricingAssignmentResponse create_repricing_assignment()

Reprice a listing set, a saved listings view or a category with one strategy. The floor is never breached (breakEvenFloor raises it to cover cost); approvalMode \"ask\" records each change for approval instead of applying it.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import automation_api
from crossly.model.repricing.create_repricing_assignment_response import CreateRepricingAssignmentResponse
from crossly.model.repricing.create_repricing_assignment_request import CreateRepricingAssignmentRequest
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
    api_instance = automation_api.AutomationApi(api_client)
    create_repricing_assignment_request = CreateRepricingAssignmentRequest(
        scope=CreateRepricingAssignmentRequestScope(
            kind="kind_example",
            listing_ids=[
                "listing_ids_example",
            ],
            category="category_example",
            saved_view_id="saved_view_id_example",
        ),
        strategy="undercut_lowest",
        name="name_example",
        params={
            "key": None,
        },
        floor_cents=3.14,
        break_even_floor=True,
        approval_mode="auto",
        check_every_hours=3.14,
        enabled=True,
    ) # CreateRepricingAssignmentRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Reprice a listing set, a saved listings view or a category with one strategy. The floor is never breached (breakEvenFloor raises it to cover cost); approvalMode \"ask\" records each change for approval instead of applying it.
        api_response = api_instance.create_repricing_assignment(create_repricing_assignment_request=create_repricing_assignment_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AutomationApi->create_repricing_assignment: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_repricing_assignment_request** | **CreateRepricingAssignmentRequest**|  | [optional]

### Return type

**CreateRepricingAssignmentResponse**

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

# **delete_automation_rule**
> OkResponse delete_automation_rule(id)

Delete an automation rule.

Deprecated: automation rules are workflows now. Use /v1/workflows.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import automation_api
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
    api_instance = automation_api.AutomationApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Delete an automation rule.
        api_response = api_instance.delete_automation_rule(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AutomationApi->delete_automation_rule: %s\n" % e)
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

# **delete_automation_sharing_schedule**
> DeleteStoryResponse delete_automation_sharing_schedule(id)

Remove a sharing schedule. Its workflow is archived; its runs stay readable.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import automation_api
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
    api_instance = automation_api.AutomationApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Remove a sharing schedule. Its workflow is archived; its runs stay readable.
        api_response = api_instance.delete_automation_sharing_schedule(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AutomationApi->delete_automation_sharing_schedule: %s\n" % e)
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

# **delete_repricing_assignment**
> DeleteStoryResponse delete_repricing_assignment(id)

Stop a repricing assignment. Its past decisions stay in /v1/reprice-events.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import automation_api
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
    api_instance = automation_api.AutomationApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Stop a repricing assignment. Its past decisions stay in /v1/reprice-events.
        api_response = api_instance.delete_repricing_assignment(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AutomationApi->delete_repricing_assignment: %s\n" % e)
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

# **get_automation_activity**
> GetAutomationActivityResponse get_automation_activity()

What your sharing and engagement bots did, what runs next, and today's cap usage.

`summary`: per marketplace, how many closet / community / party shares, relists, bumps, offers sent, follows and unfollows went out in the range (`counts`), with `failed` and `skipped`. `next`: the next scheduled fires of the workflows that take those actions. `caps`: today's counters against the daily limits (`used` / `cap`). `summary.partial` is true when the range held more steps than one read covers.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import automation_api
from crossly.model.common.error import Error
from crossly.model.automation.get_automation_activity_response import GetAutomationActivityResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = automation_api.AutomationApi(api_client)
    range = "24h" # str | The window: last 24 hours, 7 days or 30 days. (optional) if omitted the server will use the default value of "24h"

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # What your sharing and engagement bots did, what runs next, and today's cap usage.
        api_response = api_instance.get_automation_activity(range=range)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AutomationApi->get_automation_activity: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **range** | **str**| The window: last 24 hours, 7 days or 30 days. | [optional] if omitted the server will use the default value of "24h"

### Return type

**GetAutomationActivityResponse**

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

# **get_automation_activity_outcome**
> GetAutomationActivityOutcomeResponse get_automation_activity_outcome()

What sharing and relisting earned: likes, offers and sales in the 72 hours after.

`treated`: listings shared, relisted or bumped in the range, with likes, offers and sales `per` action in the 72 hours after it (`byKind` splits share / relist / bump). `untreated`: listings live somewhere with none of those in the range, `per` listing per 72 hours. `lift` = treated ÷ untreated (null when there is nothing to compare).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import automation_api
from crossly.model.automation.get_automation_activity_outcome_response import GetAutomationActivityOutcomeResponse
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
    api_instance = automation_api.AutomationApi(api_client)
    range = "24h" # str | The window: last 24 hours, 7 days or 30 days. (optional) if omitted the server will use the default value of "24h"

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # What sharing and relisting earned: likes, offers and sales in the 72 hours after.
        api_response = api_instance.get_automation_activity_outcome(range=range)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AutomationApi->get_automation_activity_outcome: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **range** | **str**| The window: last 24 hours, 7 days or 30 days. | [optional] if omitted the server will use the default value of "24h"

### Return type

**GetAutomationActivityOutcomeResponse**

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

# **get_automation_auto_print**
> GetAutomationAutoPrintResponse get_automation_auto_print()

Whether labels print automatically: enabled, workflowId, lastPrintedAt, printedToday.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import automation_api
from crossly.model.common.error import Error
from crossly.model.automation.get_automation_auto_print_response import GetAutomationAutoPrintResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = automation_api.AutomationApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Whether labels print automatically: enabled, workflowId, lastPrintedAt, printedToday.
        api_response = api_instance.get_automation_auto_print()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AutomationApi->get_automation_auto_print: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetAutomationAutoPrintResponse**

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

# **get_automation_catalog**
> GetAutomationCatalogResponse get_automation_catalog()

Supported triggerType / actionType / conditionType values for automation rules.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import automation_api
from crossly.model.common.error import Error
from crossly.model.automation.get_automation_catalog_response import GetAutomationCatalogResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = automation_api.AutomationApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Supported triggerType / actionType / conditionType values for automation rules.
        api_response = api_instance.get_automation_catalog()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AutomationApi->get_automation_catalog: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetAutomationCatalogResponse**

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

# **get_automation_guardrail**
> AutomationResponse get_automation_guardrail()

Get the store's automation guardrails.

`paused` / `pausedUntil` (and `pausedNow`, whether the pause is in force), `quietHours` ({ start, end, tz, days }), `platformCaps` (the seller's own daily limits; missing = recommended), `limits` (every daily limit in force with its recommended value), and price safety: `maxSingleDropBps`, `maxDropPer30dBps`, `protectedTags`, `minMarginBps` (basis points; null = off). `timezone` is the zone days and quiet hours are counted in.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import automation_api
from crossly.model.common.automation_response import AutomationResponse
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
    api_instance = automation_api.AutomationApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Get the store's automation guardrails.
        api_response = api_instance.get_automation_guardrail()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AutomationApi->get_automation_guardrail: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**AutomationResponse**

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

# **get_automation_guardrail_usage**
> GetAutomationGuardrailUsageResponse get_automation_guardrail_usage()

Get today's automation usage against the daily limits.

One row per marketplace and action (`shares`, `follows`, `relists`, `offers`, `price_changes`, `likes`) with `used` today, the `cap` in force and the `recommended` value. `day` is the local day in `timezone`; counters reset at local midnight.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import automation_api
from crossly.model.common.error import Error
from crossly.model.automation.get_automation_guardrail_usage_response import GetAutomationGuardrailUsageResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = automation_api.AutomationApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Get today's automation usage against the daily limits.
        api_response = api_instance.get_automation_guardrail_usage()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AutomationApi->get_automation_guardrail_usage: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetAutomationGuardrailUsageResponse**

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

# **get_automation_rule**
> GetAutomationRuleResponse get_automation_rule(id)

Get a single automation rule.

Deprecated: automation rules are workflows now. Use /v1/workflows.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import automation_api
from crossly.model.common.error import Error
from crossly.model.automation.get_automation_rule_response import GetAutomationRuleResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = automation_api.AutomationApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Get a single automation rule.
        api_response = api_instance.get_automation_rule(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AutomationApi->get_automation_rule: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetAutomationRuleResponse**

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

# **get_automation_rule_export**
> GetAutomationRuleExportResponse get_automation_rule_export()

Export the user's full rule library as a portable recipe bundle.

Deprecated: automation rules are workflows now. Use /v1/workflows.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import automation_api
from crossly.model.common.error import Error
from crossly.model.automation.get_automation_rule_export_response import GetAutomationRuleExportResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = automation_api.AutomationApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Export the user's full rule library as a portable recipe bundle.
        api_response = api_instance.get_automation_rule_export()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AutomationApi->get_automation_rule_export: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetAutomationRuleExportResponse**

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

# **get_automation_rule_export_by_id**
> GetAutomationRuleExportByIdResponse get_automation_rule_export_by_id(id)

Export a single automation rule as a portable recipe.

Deprecated: automation rules are workflows now. Use /v1/workflows.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import automation_api
from crossly.model.common.error import Error
from crossly.model.automation.get_automation_rule_export_by_id_response import GetAutomationRuleExportByIdResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = automation_api.AutomationApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Export a single automation rule as a portable recipe.
        api_response = api_instance.get_automation_rule_export_by_id(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AutomationApi->get_automation_rule_export_by_id: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetAutomationRuleExportByIdResponse**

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

# **get_automation_sharing_schedule**
> AutomationSharingScheduleResponse get_automation_sharing_schedule(id)

One sharing schedule.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import automation_api
from crossly.model.common.error import Error
from crossly.model.common.automation_sharing_schedule_response import AutomationSharingScheduleResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = automation_api.AutomationApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # One sharing schedule.
        api_response = api_instance.get_automation_sharing_schedule(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AutomationApi->get_automation_sharing_schedule: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**AutomationSharingScheduleResponse**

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

# **get_repricing_strategy**
> GetRepricingStrategyResponse get_repricing_strategy()

The repricing strategies with the settings each takes, the settings every strategy takes, how often an assignment can check, and the approval modes.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import automation_api
from crossly.model.repricing.get_repricing_strategy_response import GetRepricingStrategyResponse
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
    api_instance = automation_api.AutomationApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # The repricing strategies with the settings each takes, the settings every strategy takes, how often an assignment can check, and the approval modes.
        api_response = api_instance.get_repricing_strategy()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AutomationApi->get_repricing_strategy: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetRepricingStrategyResponse**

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

# **list_automation_activity_events**
> ListAutomationActivityEventsResponse list_automation_activity_events()

The activity tracker: every share, relist, bump, offer and follow your automations made.

Newest first. Each row: `at`, `platform`, `action`, `status` (done | failed | skipped), the `listingId` and `listingTitle` (or the follow `target`), `reason` + `reasonLabel` when skipped (excluded by filter, daily cap reached, likers got an offer recently…), `error` when failed, and the workflow and run.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import automation_api
from crossly.model.common.error import Error
from crossly.model.automation.list_automation_activity_events_response import ListAutomationActivityEventsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = automation_api.AutomationApi(api_client)
    range = "24h" # str | The window: last 24 hours, 7 days or 30 days. (optional) if omitted the server will use the default value of "24h"
    view = "shares" # str | Only one family of actions. (optional)
    action = "self_share" # str |  (optional)
    platform = "platform_example" # str | A marketplace id, e.g. poshmark. (optional)
    status = "done" # str |  (optional)
    workflow_id = "workflowId_example" # str |  (optional)
    page = 1 # int |  (optional) if omitted the server will use the default value of 1
    limit = 25 # int |  (optional) if omitted the server will use the default value of 25

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # The activity tracker: every share, relist, bump, offer and follow your automations made.
        api_response = api_instance.list_automation_activity_events(range=range, view=view, action=action, platform=platform, status=status, workflow_id=workflow_id, page=page, limit=limit)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AutomationApi->list_automation_activity_events: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **range** | **str**| The window: last 24 hours, 7 days or 30 days. | [optional] if omitted the server will use the default value of "24h"
 **view** | **str**| Only one family of actions. | [optional]
 **action** | **str**|  | [optional]
 **platform** | **str**| A marketplace id, e.g. poshmark. | [optional]
 **status** | **str**|  | [optional]
 **workflow_id** | **str**|  | [optional]
 **page** | **int**|  | [optional] if omitted the server will use the default value of 1
 **limit** | **int**|  | [optional] if omitted the server will use the default value of 25

### Return type

**ListAutomationActivityEventsResponse**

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

# **list_automation_rules**
> ListAutomationRulesResponse list_automation_rules()

List automation rules.

Deprecated: automation rules are workflows now. Use /v1/workflows.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import automation_api
from crossly.model.common.error import Error
from crossly.model.automation.list_automation_rules_response import ListAutomationRulesResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = automation_api.AutomationApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # List automation rules.
        api_response = api_instance.list_automation_rules()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AutomationApi->list_automation_rules: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListAutomationRulesResponse**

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

# **list_automation_runs**
> ListAutomationRunsResponse list_automation_runs()

Per-fire history for automation rules and workflow chain runs.

Deprecated: use /v1/workflow-runs.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import automation_api
from crossly.model.automation.list_automation_runs_response import ListAutomationRunsResponse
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
    api_instance = automation_api.AutomationApi(api_client)
    rule_id = "ruleId_example" # str |  (optional)
    chain_id = "chainId_example" # str |  (optional)
    limit = 100 # int |  (optional) if omitted the server will use the default value of 100

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Per-fire history for automation rules and workflow chain runs.
        api_response = api_instance.list_automation_runs(rule_id=rule_id, chain_id=chain_id, limit=limit)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AutomationApi->list_automation_runs: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **rule_id** | **str**|  | [optional]
 **chain_id** | **str**|  | [optional]
 **limit** | **int**|  | [optional] if omitted the server will use the default value of 100

### Return type

**ListAutomationRunsResponse**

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

# **list_automation_sharing_schedule_options**
> ListAutomationSharingScheduleOptionsResponse list_automation_sharing_schedule_options()

Every marketplace a sharing schedule can run on, with what it supports: share and/or bump, parties, follow-back and return shares.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import automation_api
from crossly.model.automation.list_automation_sharing_schedule_options_response import ListAutomationSharingScheduleOptionsResponse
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
    api_instance = automation_api.AutomationApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Every marketplace a sharing schedule can run on, with what it supports: share and/or bump, parties, follow-back and return shares.
        api_response = api_instance.list_automation_sharing_schedule_options()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AutomationApi->list_automation_sharing_schedule_options: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListAutomationSharingScheduleOptionsResponse**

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

# **list_automation_sharing_schedules**
> ListAutomationSharingSchedulesResponse list_automation_sharing_schedules()

Sharing schedules: per marketplace, what is shared or bumped, in which order and pace, in which active window, how many rounds a day, with on/off, the last and the next run.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import automation_api
from crossly.model.common.error import Error
from crossly.model.automation.list_automation_sharing_schedules_response import ListAutomationSharingSchedulesResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = automation_api.AutomationApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Sharing schedules: per marketplace, what is shared or bumped, in which order and pace, in which active window, how many rounds a day, with on/off, the last and the next run.
        api_response = api_instance.list_automation_sharing_schedules()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AutomationApi->list_automation_sharing_schedules: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListAutomationSharingSchedulesResponse**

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

# **list_reprice_events**
> ListRepriceEventsResponse list_reprice_events()

Reprice decisions, newest first: applied, held at a floor, or pending approval (pending=true for only those waiting).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import automation_api
from crossly.model.common.list_reprice_events_response import ListRepriceEventsResponse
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
    api_instance = automation_api.AutomationApi(api_client)
    pending = "true" # str |  (optional)
    listing_id = "listingId_example" # str |  (optional)
    limit = 3.14 # float |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Reprice decisions, newest first: applied, held at a floor, or pending approval (pending=true for only those waiting).
        api_response = api_instance.list_reprice_events(pending=pending, listing_id=listing_id, limit=limit)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AutomationApi->list_reprice_events: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **pending** | **str**|  | [optional]
 **listing_id** | **str**|  | [optional]
 **limit** | **float**|  | [optional]

### Return type

**ListRepriceEventsResponse**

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

# **list_repricing_assignments**
> ListRepricingAssignmentsResponse list_repricing_assignments()

Repricing assignments: which listings are repriced with which strategy, floor and approval mode, with the last price moved, the next check and how many changes wait for approval.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import automation_api
from crossly.model.common.error import Error
from crossly.model.repricing.list_repricing_assignments_response import ListRepricingAssignmentsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = automation_api.AutomationApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Repricing assignments: which listings are repriced with which strategy, floor and approval mode, with the last price moved, the next check and how many changes wait for approval.
        api_response = api_instance.list_repricing_assignments()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AutomationApi->list_repricing_assignments: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListRepricingAssignmentsResponse**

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

# **update_automation_auto_print**
> GetAutomationAutoPrintResponse update_automation_auto_print()

Turn auto-print labels on or off. On creates the one \"Auto-print labels\" workflow (or re-enables it); it never buys a label; labels print once per parcel and only while your print agent is online. Pause and quiet hours apply.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import automation_api
from crossly.model.common.error import Error
from crossly.model.common.enabled_request import EnabledRequest
from crossly.model.automation.get_automation_auto_print_response import GetAutomationAutoPrintResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = automation_api.AutomationApi(api_client)
    enabled_request = EnabledRequest(
        enabled=True,
    ) # EnabledRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Turn auto-print labels on or off. On creates the one \"Auto-print labels\" workflow (or re-enables it); it never buys a label; labels print once per parcel and only while your print agent is online. Pause and quiet hours apply.
        api_response = api_instance.update_automation_auto_print(enabled_request=enabled_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AutomationApi->update_automation_auto_print: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **enabled_request** | **EnabledRequest**|  | [optional]

### Return type

**GetAutomationAutoPrintResponse**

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

# **update_automation_guardrail**
> AutomationResponse update_automation_guardrail()

Update the store's automation guardrails.

Only the fields sent change. `platformCaps` replaces the seller's own daily limits (`{ poshmark: { shares: 6000 } }`; a missing action uses the recommended limit, max 100000). `quietHours` is `{ start: \"HH:MM\", end: \"HH:MM\", tz?, days? }` (days 0 = Sunday) or null. Price safety is in basis points (2500 = 25%), null = off. Returns the guardrails.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import automation_api
from crossly.model.common.automation_response import AutomationResponse
from crossly.model.common.error import Error
from crossly.model.automation.update_automation_guardrail_request import UpdateAutomationGuardrailRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = automation_api.AutomationApi(api_client)
    update_automation_guardrail_request = UpdateAutomationGuardrailRequest(
        paused=True,
        paused_until="paused_until_example",
        quiet_hours=AutomationResponseDataQuietHours(
            start="start_example",
            end="end_example",
            tz="tz_example",
            days=[
                3.14,
            ],
        ),
        platform_caps={
            "key": None,
        },
        max_single_drop_bps=3.14,
        max_drop_per30d_bps=3.14,
        protected_tags=[
            "protected_tags_example",
        ],
        min_margin_bps=3.14,
    ) # UpdateAutomationGuardrailRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Update the store's automation guardrails.
        api_response = api_instance.update_automation_guardrail(update_automation_guardrail_request=update_automation_guardrail_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AutomationApi->update_automation_guardrail: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_automation_guardrail_request** | **UpdateAutomationGuardrailRequest**|  | [optional]

### Return type

**AutomationResponse**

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

# **update_automation_rule**
> GetAutomationRuleResponse update_automation_rule(id)

Update an automation rule (full replace).

Deprecated: automation rules are workflows now. Use /v1/workflows.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import automation_api
from crossly.model.common.error import Error
from crossly.model.automation.get_automation_rule_response import GetAutomationRuleResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = automation_api.AutomationApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Update an automation rule (full replace).
        api_response = api_instance.update_automation_rule(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AutomationApi->update_automation_rule: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetAutomationRuleResponse**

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

# **update_automation_sharing_schedule**
> AutomationSharingScheduleResponse update_automation_sharing_schedule(id)

Change a sharing schedule (any setting; the marketplace is fixed), or pause / resume it with enabled.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import automation_api
from crossly.model.common.error import Error
from crossly.model.common.automation_sharing_schedule_response import AutomationSharingScheduleResponse
from crossly.model.automation.update_automation_sharing_schedule_request import UpdateAutomationSharingScheduleRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = automation_api.AutomationApi(api_client)
    id = "id_example" # str | 
    update_automation_sharing_schedule_request = UpdateAutomationSharingScheduleRequest(
        action="share",
        source="party",
        party_ids=[
            "party_ids_example",
        ],
        order="top_down",
        pace="gentle",
        per_run_cap=3.14,
        daily_cap=3.14,
        window=StartEnd(
            start="start_example",
            end="end_example",
        ),
        days=[
            3.14,
        ],
        rounds_per_day=3.14,
        timezone="timezone_example",
        filters=ListAutomationSharingSchedulesItemConfigFilters(
            price_min_cents=3.14,
            price_max_cents=3.14,
            min_age_days=3.14,
            max_age_days=3.14,
            category="category_example",
        ),
        follow_back=True,
        return_share=True,
        name="name_example",
        enabled=True,
    ) # UpdateAutomationSharingScheduleRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Change a sharing schedule (any setting; the marketplace is fixed), or pause / resume it with enabled.
        api_response = api_instance.update_automation_sharing_schedule(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AutomationApi->update_automation_sharing_schedule: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Change a sharing schedule (any setting; the marketplace is fixed), or pause / resume it with enabled.
        api_response = api_instance.update_automation_sharing_schedule(id, update_automation_sharing_schedule_request=update_automation_sharing_schedule_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AutomationApi->update_automation_sharing_schedule: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_automation_sharing_schedule_request** | **UpdateAutomationSharingScheduleRequest**|  | [optional]

### Return type

**AutomationSharingScheduleResponse**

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

# **update_repricing_assignment**
> CreateRepricingAssignmentResponse update_repricing_assignment(id)

Change a repricing assignment (any field; a new strategy starts from the params sent with it), or pause / resume it with enabled.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import automation_api
from crossly.model.repricing.create_repricing_assignment_response import CreateRepricingAssignmentResponse
from crossly.model.common.error import Error
from crossly.model.repricing.update_repricing_assignment_request import UpdateRepricingAssignmentRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = automation_api.AutomationApi(api_client)
    id = "id_example" # str | 
    update_repricing_assignment_request = UpdateRepricingAssignmentRequest(
        name="name_example",
        scope=UpdateRepricingAssignmentRequestScope(
            kind="kind_example",
            listing_ids=[
                "listing_ids_example",
            ],
            category="category_example",
            saved_view_id="saved_view_id_example",
        ),
        strategy="undercut_lowest",
        params={
            "key": None,
        },
        floor_cents=3.14,
        break_even_floor=True,
        approval_mode="auto",
        check_every_hours=3.14,
        enabled=True,
    ) # UpdateRepricingAssignmentRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Change a repricing assignment (any field; a new strategy starts from the params sent with it), or pause / resume it with enabled.
        api_response = api_instance.update_repricing_assignment(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AutomationApi->update_repricing_assignment: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Change a repricing assignment (any field; a new strategy starts from the params sent with it), or pause / resume it with enabled.
        api_response = api_instance.update_repricing_assignment(id, update_repricing_assignment_request=update_repricing_assignment_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling AutomationApi->update_repricing_assignment: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_repricing_assignment_request** | **UpdateRepricingAssignmentRequest**|  | [optional]

### Return type

**CreateRepricingAssignmentResponse**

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

