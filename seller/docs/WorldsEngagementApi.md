# crossly.WorldsEngagementApi

All URIs are relative to *https://crossly.net/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_world_experience_experience_event**](WorldsEngagementApi.md#create_world_experience_experience_event) | **POST** /v1/worlds/experiences/{experienceId}/experience-events | Schedule an Experience Event shown on the game&#39;s card: title, description, start/end (5 min–14 days, ≤ 180 days ahead), thumbnail, place. With liveEventId it follows that live-ops event&#39;s schedule.
[**create_world_experience_experience_event_cancel**](WorldsEngagementApi.md#create_world_experience_experience_event_cancel) | **POST** /v1/worlds/experiences/{experienceId}/experience-events/{eventId}/cancel | Cancel an event (it disappears from the game&#39;s card; no reminder goes out).
[**create_world_experience_experience_event_rsvp**](WorldsEngagementApi.md#create_world_experience_experience_event_rsvp) | **POST** /v1/worlds/experiences/{experienceId}/experience-events/{eventId}/rsvp | RSVP (going: true) or take it back. remind: true also turns the experience&#39;s notifications on, so the 15-minute reminder can reach you.
[**create_world_experience_notification**](WorldsEngagementApi.md#create_world_experience_notification) | **POST** /v1/worlds/experiences/{experienceId}/notifications | Send an approved template to one player (sub) or up to 100 (subs). Only players who turned notifications on, 13+, not banned, at most 2 a day per player and outside their quiet hours receive it; every other send is logged as suppressed with its reason.
[**create_world_experience_notification_template_retire**](WorldsEngagementApi.md#create_world_experience_notification_template_retire) | **POST** /v1/worlds/experiences/{experienceId}/notification-templates/{key}/retire | Retire a template: sends by its key stop.
[**get_world_experience_notification_opt_in**](WorldsEngagementApi.md#get_world_experience_notification_opt_in) | **GET** /v1/worlds/experiences/{experienceId}/notifications/opt-in | Whether you turned this experience&#39;s notifications on.
[**get_world_experience_notification_report**](WorldsEngagementApi.md#get_world_experience_notification_report) | **GET** /v1/worlds/experiences/{experienceId}/notifications/report | Sends over the last N days (default 7, max 90): delivered, suppressed by reason, per template, and how many players turned notifications on.
[**list_world_experience_event_upcoming**](WorldsEngagementApi.md#list_world_experience_event_upcoming) | **GET** /v1/worlds/experience-events/upcoming | Events across public experiences in the next 7 days (and live now), soonest first — the Carnival Plaza&#39;s \&quot;Coming up\&quot; board.
[**list_world_experience_experience_event_upcoming**](WorldsEngagementApi.md#list_world_experience_experience_event_upcoming) | **GET** /v1/worlds/experiences/{experienceId}/experience-events/upcoming | An experience&#39;s upcoming and live events as players see them, with whether you are going.
[**list_world_experience_experience_events**](WorldsEngagementApi.md#list_world_experience_experience_events) | **GET** /v1/worlds/experiences/{experienceId}/experience-events | Your scheduled Experience Events (upcoming, live and the last 30 days) with RSVP counts.
[**list_world_experience_notification_templates**](WorldsEngagementApi.md#list_world_experience_notification_templates) | **GET** /v1/worlds/experiences/{experienceId}/notification-templates | Notification templates: key, title and body with {placeholders}, review status (approved ones can be sent).
[**list_world_me_experience_events**](WorldsEngagementApi.md#list_world_me_experience_events) | **GET** /v1/worlds/me/experience-events | Events you are going to that have not ended.
[**list_world_me_notification_opt_ins**](WorldsEngagementApi.md#list_world_me_notification_opt_ins) | **GET** /v1/worlds/me/notification-opt-ins | Every experience whose notifications you turned on.
[**update_world_experience_experience_event**](WorldsEngagementApi.md#update_world_experience_experience_event) | **PATCH** /v1/worlds/experiences/{experienceId}/experience-events/{eventId} | Change an event. A started event keeps its start; a new start time earns RSVPs a new reminder.
[**update_world_experience_notification_opt_in**](WorldsEngagementApi.md#update_world_experience_notification_opt_in) | **PUT** /v1/worlds/experiences/{experienceId}/notifications/opt-in | Turn this experience&#39;s notifications on or off for you. timeZone (IANA) keeps them out of your night.
[**update_world_experience_notification_template**](WorldsEngagementApi.md#update_world_experience_notification_template) | **PUT** /v1/worlds/experiences/{experienceId}/notification-templates/{key} | Create or reword a template. Clean words with no link are approved at once; anything the text filter flags, or any link, waits for Crossly review (24 h). Rewording re-reviews.


# **create_world_experience_experience_event**
> WorldExperienceExperienceEventResponse create_world_experience_experience_event(experience_id)

Schedule an Experience Event shown on the game's card: title, description, start/end (5 min–14 days, ≤ 180 days ahead), thumbnail, place. With liveEventId it follows that live-ops event's schedule.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_engagement_api
from crossly.model.common.error import Error
from crossly.model.world.create_world_experience_experience_event_request import CreateWorldExperienceExperienceEventRequest
from crossly.model.common.world_experience_experience_event_response import WorldExperienceExperienceEventResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_engagement_api.WorldsEngagementApi(api_client)
    experience_id = "experienceId_example" # str | 
    create_world_experience_experience_event_request = CreateWorldExperienceExperienceEventRequest(
        title="title_example",
        description="description_example",
        starts_at="starts_at_example",
        ends_at="ends_at_example",
        thumbnail_url="thumbnail_url_example",
        place_id="place_id_example",
        live_event_id="live_event_id_example",
    ) # CreateWorldExperienceExperienceEventRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Schedule an Experience Event shown on the game's card: title, description, start/end (5 min–14 days, ≤ 180 days ahead), thumbnail, place. With liveEventId it follows that live-ops event's schedule.
        api_response = api_instance.create_world_experience_experience_event(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsEngagementApi->create_world_experience_experience_event: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Schedule an Experience Event shown on the game's card: title, description, start/end (5 min–14 days, ≤ 180 days ahead), thumbnail, place. With liveEventId it follows that live-ops event's schedule.
        api_response = api_instance.create_world_experience_experience_event(experience_id, create_world_experience_experience_event_request=create_world_experience_experience_event_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsEngagementApi->create_world_experience_experience_event: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **create_world_experience_experience_event_request** | **CreateWorldExperienceExperienceEventRequest**|  | [optional]

### Return type

**WorldExperienceExperienceEventResponse**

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

# **create_world_experience_experience_event_cancel**
> WorldExperienceExperienceEventResponse create_world_experience_experience_event_cancel(experience_id, event_id)

Cancel an event (it disappears from the game's card; no reminder goes out).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_engagement_api
from crossly.model.common.error import Error
from crossly.model.common.world_experience_experience_event_response import WorldExperienceExperienceEventResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_engagement_api.WorldsEngagementApi(api_client)
    experience_id = "experienceId_example" # str | 
    event_id = "eventId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Cancel an event (it disappears from the game's card; no reminder goes out).
        api_response = api_instance.create_world_experience_experience_event_cancel(experience_id, event_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsEngagementApi->create_world_experience_experience_event_cancel: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **event_id** | **str**|  |

### Return type

**WorldExperienceExperienceEventResponse**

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

# **create_world_experience_experience_event_rsvp**
> WorldExperienceExperienceEventResponse create_world_experience_experience_event_rsvp(experience_id, event_id)

RSVP (going: true) or take it back. remind: true also turns the experience's notifications on, so the 15-minute reminder can reach you.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_engagement_api
from crossly.model.common.error import Error
from crossly.model.world.create_world_experience_experience_event_rsvp_request import CreateWorldExperienceExperienceEventRsvpRequest
from crossly.model.common.world_experience_experience_event_response import WorldExperienceExperienceEventResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_engagement_api.WorldsEngagementApi(api_client)
    experience_id = "experienceId_example" # str | 
    event_id = "eventId_example" # str | 
    create_world_experience_experience_event_rsvp_request = CreateWorldExperienceExperienceEventRsvpRequest(
        going=True,
        remind=True,
        time_zone="time_zone_example",
    ) # CreateWorldExperienceExperienceEventRsvpRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # RSVP (going: true) or take it back. remind: true also turns the experience's notifications on, so the 15-minute reminder can reach you.
        api_response = api_instance.create_world_experience_experience_event_rsvp(experience_id, event_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsEngagementApi->create_world_experience_experience_event_rsvp: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # RSVP (going: true) or take it back. remind: true also turns the experience's notifications on, so the 15-minute reminder can reach you.
        api_response = api_instance.create_world_experience_experience_event_rsvp(experience_id, event_id, create_world_experience_experience_event_rsvp_request=create_world_experience_experience_event_rsvp_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsEngagementApi->create_world_experience_experience_event_rsvp: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **event_id** | **str**|  |
 **create_world_experience_experience_event_rsvp_request** | **CreateWorldExperienceExperienceEventRsvpRequest**|  | [optional]

### Return type

**WorldExperienceExperienceEventResponse**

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

# **create_world_experience_notification**
> CreateWorldExperienceNotificationResponse create_world_experience_notification(experience_id)

Send an approved template to one player (sub) or up to 100 (subs). Only players who turned notifications on, 13+, not banned, at most 2 a day per player and outside their quiet hours receive it; every other send is logged as suppressed with its reason.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_engagement_api
from crossly.model.world.create_world_experience_notification_request import CreateWorldExperienceNotificationRequest
from crossly.model.common.error import Error
from crossly.model.world.create_world_experience_notification_response import CreateWorldExperienceNotificationResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_engagement_api.WorldsEngagementApi(api_client)
    experience_id = "experienceId_example" # str | 
    create_world_experience_notification_request = CreateWorldExperienceNotificationRequest(
        template_key="template_key_example",
        sub="sub_example",
        subs=[
            "subs_example",
        ],
        vars={
            "key": None,
        },
    ) # CreateWorldExperienceNotificationRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Send an approved template to one player (sub) or up to 100 (subs). Only players who turned notifications on, 13+, not banned, at most 2 a day per player and outside their quiet hours receive it; every other send is logged as suppressed with its reason.
        api_response = api_instance.create_world_experience_notification(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsEngagementApi->create_world_experience_notification: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Send an approved template to one player (sub) or up to 100 (subs). Only players who turned notifications on, 13+, not banned, at most 2 a day per player and outside their quiet hours receive it; every other send is logged as suppressed with its reason.
        api_response = api_instance.create_world_experience_notification(experience_id, create_world_experience_notification_request=create_world_experience_notification_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsEngagementApi->create_world_experience_notification: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **create_world_experience_notification_request** | **CreateWorldExperienceNotificationRequest**|  | [optional]

### Return type

**CreateWorldExperienceNotificationResponse**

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

# **create_world_experience_notification_template_retire**
> UpdateWorldExperienceNotificationTemplateResponse create_world_experience_notification_template_retire(experience_id, key)

Retire a template: sends by its key stop.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_engagement_api
from crossly.model.common.error import Error
from crossly.model.world.update_world_experience_notification_template_response import UpdateWorldExperienceNotificationTemplateResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_engagement_api.WorldsEngagementApi(api_client)
    experience_id = "experienceId_example" # str | 
    key = "key_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Retire a template: sends by its key stop.
        api_response = api_instance.create_world_experience_notification_template_retire(experience_id, key)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsEngagementApi->create_world_experience_notification_template_retire: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **key** | **str**|  |

### Return type

**UpdateWorldExperienceNotificationTemplateResponse**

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

# **get_world_experience_notification_opt_in**
> GetWorldExperienceNotificationOptInResponse get_world_experience_notification_opt_in(experience_id)

Whether you turned this experience's notifications on.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_engagement_api
from crossly.model.world.get_world_experience_notification_opt_in_response import GetWorldExperienceNotificationOptInResponse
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
    api_instance = worlds_engagement_api.WorldsEngagementApi(api_client)
    experience_id = "experienceId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Whether you turned this experience's notifications on.
        api_response = api_instance.get_world_experience_notification_opt_in(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsEngagementApi->get_world_experience_notification_opt_in: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |

### Return type

**GetWorldExperienceNotificationOptInResponse**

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

# **get_world_experience_notification_report**
> GetWorldExperienceNotificationReportResponse get_world_experience_notification_report(experience_id)

Sends over the last N days (default 7, max 90): delivered, suppressed by reason, per template, and how many players turned notifications on.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_engagement_api
from crossly.model.common.error import Error
from crossly.model.world.get_world_experience_notification_report_response import GetWorldExperienceNotificationReportResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_engagement_api.WorldsEngagementApi(api_client)
    experience_id = "experienceId_example" # str | 
    days = 3.14 # float |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Sends over the last N days (default 7, max 90): delivered, suppressed by reason, per template, and how many players turned notifications on.
        api_response = api_instance.get_world_experience_notification_report(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsEngagementApi->get_world_experience_notification_report: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Sends over the last N days (default 7, max 90): delivered, suppressed by reason, per template, and how many players turned notifications on.
        api_response = api_instance.get_world_experience_notification_report(experience_id, days=days)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsEngagementApi->get_world_experience_notification_report: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **days** | **float**|  | [optional]

### Return type

**GetWorldExperienceNotificationReportResponse**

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

# **list_world_experience_event_upcoming**
> ListWorldExperienceEventUpcomingResponse list_world_experience_event_upcoming()

Events across public experiences in the next 7 days (and live now), soonest first — the Carnival Plaza's \"Coming up\" board.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_engagement_api
from crossly.model.common.error import Error
from crossly.model.world.list_world_experience_event_upcoming_response import ListWorldExperienceEventUpcomingResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_engagement_api.WorldsEngagementApi(api_client)
    limit = 3.14 # float |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Events across public experiences in the next 7 days (and live now), soonest first — the Carnival Plaza's \"Coming up\" board.
        api_response = api_instance.list_world_experience_event_upcoming(limit=limit)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsEngagementApi->list_world_experience_event_upcoming: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **limit** | **float**|  | [optional]

### Return type

**ListWorldExperienceEventUpcomingResponse**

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

# **list_world_experience_experience_event_upcoming**
> ListWorldExperienceExperienceEventsResponse list_world_experience_experience_event_upcoming(experience_id)

An experience's upcoming and live events as players see them, with whether you are going.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_engagement_api
from crossly.model.common.error import Error
from crossly.model.world.list_world_experience_experience_events_response import ListWorldExperienceExperienceEventsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_engagement_api.WorldsEngagementApi(api_client)
    experience_id = "experienceId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # An experience's upcoming and live events as players see them, with whether you are going.
        api_response = api_instance.list_world_experience_experience_event_upcoming(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsEngagementApi->list_world_experience_experience_event_upcoming: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |

### Return type

**ListWorldExperienceExperienceEventsResponse**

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

# **list_world_experience_experience_events**
> ListWorldExperienceExperienceEventsResponse list_world_experience_experience_events(experience_id)

Your scheduled Experience Events (upcoming, live and the last 30 days) with RSVP counts.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_engagement_api
from crossly.model.common.error import Error
from crossly.model.world.list_world_experience_experience_events_response import ListWorldExperienceExperienceEventsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_engagement_api.WorldsEngagementApi(api_client)
    experience_id = "experienceId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Your scheduled Experience Events (upcoming, live and the last 30 days) with RSVP counts.
        api_response = api_instance.list_world_experience_experience_events(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsEngagementApi->list_world_experience_experience_events: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |

### Return type

**ListWorldExperienceExperienceEventsResponse**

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

# **list_world_experience_notification_templates**
> ListWorldExperienceNotificationTemplatesResponse list_world_experience_notification_templates(experience_id)

Notification templates: key, title and body with {placeholders}, review status (approved ones can be sent).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_engagement_api
from crossly.model.world.list_world_experience_notification_templates_response import ListWorldExperienceNotificationTemplatesResponse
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
    api_instance = worlds_engagement_api.WorldsEngagementApi(api_client)
    experience_id = "experienceId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Notification templates: key, title and body with {placeholders}, review status (approved ones can be sent).
        api_response = api_instance.list_world_experience_notification_templates(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsEngagementApi->list_world_experience_notification_templates: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |

### Return type

**ListWorldExperienceNotificationTemplatesResponse**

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

# **list_world_me_experience_events**
> ListWorldMeExperienceEventsResponse list_world_me_experience_events()

Events you are going to that have not ended.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_engagement_api
from crossly.model.common.error import Error
from crossly.model.world.list_world_me_experience_events_response import ListWorldMeExperienceEventsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_engagement_api.WorldsEngagementApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Events you are going to that have not ended.
        api_response = api_instance.list_world_me_experience_events()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsEngagementApi->list_world_me_experience_events: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListWorldMeExperienceEventsResponse**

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

# **list_world_me_notification_opt_ins**
> ListWorldMeNotificationOptInsResponse list_world_me_notification_opt_ins()

Every experience whose notifications you turned on.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_engagement_api
from crossly.model.common.error import Error
from crossly.model.world.list_world_me_notification_opt_ins_response import ListWorldMeNotificationOptInsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_engagement_api.WorldsEngagementApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Every experience whose notifications you turned on.
        api_response = api_instance.list_world_me_notification_opt_ins()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsEngagementApi->list_world_me_notification_opt_ins: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListWorldMeNotificationOptInsResponse**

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

# **update_world_experience_experience_event**
> WorldExperienceExperienceEventResponse update_world_experience_experience_event(experience_id, event_id)

Change an event. A started event keeps its start; a new start time earns RSVPs a new reminder.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_engagement_api
from crossly.model.world.update_world_experience_experience_event_request import UpdateWorldExperienceExperienceEventRequest
from crossly.model.common.error import Error
from crossly.model.common.world_experience_experience_event_response import WorldExperienceExperienceEventResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_engagement_api.WorldsEngagementApi(api_client)
    experience_id = "experienceId_example" # str | 
    event_id = "eventId_example" # str | 
    update_world_experience_experience_event_request = UpdateWorldExperienceExperienceEventRequest(
        title="title_example",
        description="description_example",
        starts_at="starts_at_example",
        ends_at="ends_at_example",
        thumbnail_url="thumbnail_url_example",
        place_id="place_id_example",
        live_event_id="live_event_id_example",
    ) # UpdateWorldExperienceExperienceEventRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Change an event. A started event keeps its start; a new start time earns RSVPs a new reminder.
        api_response = api_instance.update_world_experience_experience_event(experience_id, event_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsEngagementApi->update_world_experience_experience_event: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Change an event. A started event keeps its start; a new start time earns RSVPs a new reminder.
        api_response = api_instance.update_world_experience_experience_event(experience_id, event_id, update_world_experience_experience_event_request=update_world_experience_experience_event_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsEngagementApi->update_world_experience_experience_event: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **event_id** | **str**|  |
 **update_world_experience_experience_event_request** | **UpdateWorldExperienceExperienceEventRequest**|  | [optional]

### Return type

**WorldExperienceExperienceEventResponse**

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

# **update_world_experience_notification_opt_in**
> GetWorldExperienceNotificationOptInResponse update_world_experience_notification_opt_in(experience_id)

Turn this experience's notifications on or off for you. timeZone (IANA) keeps them out of your night.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_engagement_api
from crossly.model.world.get_world_experience_notification_opt_in_response import GetWorldExperienceNotificationOptInResponse
from crossly.model.world.update_world_experience_notification_opt_in_request import UpdateWorldExperienceNotificationOptInRequest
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
    api_instance = worlds_engagement_api.WorldsEngagementApi(api_client)
    experience_id = "experienceId_example" # str | 
    update_world_experience_notification_opt_in_request = UpdateWorldExperienceNotificationOptInRequest(
        opted_in=True,
        source="settings",
        time_zone="time_zone_example",
    ) # UpdateWorldExperienceNotificationOptInRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Turn this experience's notifications on or off for you. timeZone (IANA) keeps them out of your night.
        api_response = api_instance.update_world_experience_notification_opt_in(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsEngagementApi->update_world_experience_notification_opt_in: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Turn this experience's notifications on or off for you. timeZone (IANA) keeps them out of your night.
        api_response = api_instance.update_world_experience_notification_opt_in(experience_id, update_world_experience_notification_opt_in_request=update_world_experience_notification_opt_in_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsEngagementApi->update_world_experience_notification_opt_in: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **update_world_experience_notification_opt_in_request** | **UpdateWorldExperienceNotificationOptInRequest**|  | [optional]

### Return type

**GetWorldExperienceNotificationOptInResponse**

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

# **update_world_experience_notification_template**
> UpdateWorldExperienceNotificationTemplateResponse update_world_experience_notification_template(experience_id, key)

Create or reword a template. Clean words with no link are approved at once; anything the text filter flags, or any link, waits for Crossly review (24 h). Rewording re-reviews.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_engagement_api
from crossly.model.group.create_group_buy_message_request import CreateGroupBuyMessageRequest
from crossly.model.common.error import Error
from crossly.model.world.update_world_experience_notification_template_response import UpdateWorldExperienceNotificationTemplateResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_engagement_api.WorldsEngagementApi(api_client)
    experience_id = "experienceId_example" # str | 
    key = "key_example" # str | 
    create_group_buy_message_request = CreateGroupBuyMessageRequest(
        title="title_example",
        body="body_example",
    ) # CreateGroupBuyMessageRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Create or reword a template. Clean words with no link are approved at once; anything the text filter flags, or any link, waits for Crossly review (24 h). Rewording re-reviews.
        api_response = api_instance.update_world_experience_notification_template(experience_id, key)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsEngagementApi->update_world_experience_notification_template: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Create or reword a template. Clean words with no link are approved at once; anything the text filter flags, or any link, waits for Crossly review (24 h). Rewording re-reviews.
        api_response = api_instance.update_world_experience_notification_template(experience_id, key, create_group_buy_message_request=create_group_buy_message_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsEngagementApi->update_world_experience_notification_template: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **key** | **str**|  |
 **create_group_buy_message_request** | **CreateGroupBuyMessageRequest**|  | [optional]

### Return type

**UpdateWorldExperienceNotificationTemplateResponse**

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

