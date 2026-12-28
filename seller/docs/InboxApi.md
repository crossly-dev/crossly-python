# crossly.InboxApi

All URIs are relative to *https://crossly.net/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_inbox_ai_suggest**](InboxApi.md#create_inbox_ai_suggest) | **POST** /v1/inbox/ai-suggest | AI reply suggestion for a conversation.
[**create_inbox_canned_response**](InboxApi.md#create_inbox_canned_response) | **POST** /v1/inbox/canned-responses | Create a canned response (added to the end of the list).
[**create_inbox_conversation_block**](InboxApi.md#create_inbox_conversation_block) | **POST** /v1/inbox/conversations/{id}/block | Hide a conversation and, on a Crossly thread, block its buyer from messaging or buying from this seller again. &#x60;blocked: false&#x60; means a marketplace thread (eBay, Poshmark…): it is hidden, but only the marketplace can block its own member.
[**create_inbox_conversation_bulk**](InboxApi.md#create_inbox_conversation_bulk) | **POST** /v1/inbox/conversations/bulk | Bulk mark read / mark unread / soft-delete / assign / unassign / snooze / unsnooze conversations.
[**create_inbox_conversation_bulk_ai_respond**](InboxApi.md#create_inbox_conversation_bulk_ai_respond) | **POST** /v1/inbox/conversations/bulk-ai-respond | AI reply suggestion for multiple conversations — draft or send.
[**create_inbox_conversation_offer_action**](InboxApi.md#create_inbox_conversation_offer_action) | **POST** /v1/inbox/conversations/{id}/offer-action | Accept / counter / decline an active offer on a conversation.
[**create_inbox_conversation_report**](InboxApi.md#create_inbox_conversation_report) | **POST** /v1/inbox/conversations/{id}/report | Report a conversation&#39;s buyer (or one of their messages, &#x60;messageId&#x60;) to Crossly&#39;s trust team. Any platform&#39;s thread can be reported; on a Crossly thread the buyer is the reported member, on a marketplace thread the trust team reads the thread. Nothing is sent to the buyer.
[**create_inbox_message_triage**](InboxApi.md#create_inbox_message_triage) | **POST** /v1/inbox/messages/{id}/triage | Manually re-triage a buyer message.
[**create_inbox_offer**](InboxApi.md#create_inbox_offer) | **POST** /v1/inbox/{id}/offer | Accept, counter, or decline an offer on a conversation.
[**create_inbox_reply**](InboxApi.md#create_inbox_reply) | **POST** /v1/inbox/{id}/reply | Send a reply to a conversation thread.
[**create_inbox_send_offer**](InboxApi.md#create_inbox_send_offer) | **POST** /v1/inbox/{id}/send-offer | Make the buyer an offer inside a conversation (seller → buyer). Only where the conversation&#39;s canSendOffer is true (Grailed today). &#x60;amount&#x60; is in the listing&#39;s currency, above 0 and below the listing price (whole dollars on Grailed). The offer is in the thread at once as a message with offerAmount + offerStatus, deliveryStatus &#39;sending&#39; until the platform confirms.
[**create_video_request_answer**](InboxApi.md#create_video_request_answer) | **POST** /v1/video-requests/{id}/answer | Answer a video request with a clip you uploaded (POST /v1/video-requests/upload-url, then PUT the file to uploadUrl). The buyer is notified and the clip shows on the listing.
[**create_video_request_decline**](InboxApi.md#create_video_request_decline) | **POST** /v1/video-requests/{id}/decline | Decline a video request, with an optional note to the buyer.
[**create_video_request_upload_url**](InboxApi.md#create_video_request_upload_url) | **POST** /v1/video-requests/upload-url | A presigned upload for a video answer: PUT the file to uploadUrl with the same Content-Type and exact Content-Length, then answer with publicUrl.
[**delete_inbox_canned_response**](InboxApi.md#delete_inbox_canned_response) | **DELETE** /v1/inbox/canned-responses/{id} | Delete a canned response.
[**get_inbox**](InboxApi.md#get_inbox) | **GET** /v1/inbox/{id} | Get one conversation with its messages and the item it is about (itemTitle, itemThumbnail, itemPrice, itemCurrency, itemUrl on the platform, listingId in Crossly, crosslyListingSlug, canSendOffer). An offer made in the thread is a message with offerAmount + offerStatus.
[**get_inbox_assignee**](InboxApi.md#get_inbox_assignee) | **GET** /v1/inbox/assignees | Who a conversation can be assigned to: the account owner and every active teammate.
[**get_inbox_canned_response**](InboxApi.md#get_inbox_canned_response) | **GET** /v1/inbox/canned-responses | List canned responses in the seller&#39;s order.
[**get_inbox_conversation_message**](InboxApi.md#get_inbox_conversation_message) | **GET** /v1/inbox/conversations/{id}/messages | Paginated messages for a conversation.
[**get_inbox_conversation_unread_count**](InboxApi.md#get_inbox_conversation_unread_count) | **GET** /v1/inbox/conversations/unread-count | Unread conversation count (threads only; /v1/inbox/counts adds offers).
[**get_inbox_count**](InboxApi.md#get_inbox_count) | **GET** /v1/inbox/counts | Inbox badges: unread and needs-reply, split into conversations and offers.
[**get_inbox_setting**](InboxApi.md#get_inbox_setting) | **GET** /v1/inbox/settings | Inbox settings: the needs-reply SLA thresholds (warnHours, breachHours) and the auto-assign rules.
[**list_inbox**](InboxApi.md#list_inbox) | **GET** /v1/inbox | List conversations. &#x60;filter&#x60; narrows to the rows GET /v1/inbox/counts counts; &#x60;assignee&#x60; (me | none | a user id) and &#x60;snoozed&#x60; to the team-triage views. Each row carries assigneeUserId, snoozedUntil and firstUnansweredAt (the needs-reply clock).
[**list_video_requests**](InboxApi.md#list_video_requests) | **GET** /v1/video-requests | Buyers asking for a video of your items. status: open (default), answered, declined or all.
[**update_inbox_canned_response**](InboxApi.md#update_inbox_canned_response) | **PUT** /v1/inbox/canned-responses/{id} | Update a canned response.
[**update_inbox_canned_response_order**](InboxApi.md#update_inbox_canned_response_order) | **PUT** /v1/inbox/canned-responses/order | Reorder canned responses.
[**update_inbox_conversation**](InboxApi.md#update_inbox_conversation) | **PATCH** /v1/inbox/conversations/{id} | Mark read / change status / close a conversation; assign it (assigneeUserId: the owner or an active teammate, null &#x3D; unassign) or snooze it (snoozedUntil ISO, null &#x3D; bring it back).
[**update_inbox_setting**](InboxApi.md#update_inbox_setting) | **PUT** /v1/inbox/settings | Save the inbox settings: slaWarnHours / slaBreachHours (1-720, red at or after amber) and autoAssignRules (each names a platform and/or a label and an assigneeUserId on the team). Fields left out keep their value.


# **create_inbox_ai_suggest**
> CreateInboxAiSuggestResponse create_inbox_ai_suggest(create_inbox_ai_suggest_request)

AI reply suggestion for a conversation.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import inbox_api
from crossly.model.inbox.create_inbox_ai_suggest_request import CreateInboxAiSuggestRequest
from crossly.model.common.error import Error
from crossly.model.inbox.create_inbox_ai_suggest_response import CreateInboxAiSuggestResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = inbox_api.InboxApi(api_client)
    create_inbox_ai_suggest_request = CreateInboxAiSuggestRequest(
        conversation_id="conversation_id_example",
    ) # CreateInboxAiSuggestRequest | 

    # example passing only required values which don't have defaults set
    try:
        # AI reply suggestion for a conversation.
        api_response = api_instance.create_inbox_ai_suggest(create_inbox_ai_suggest_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling InboxApi->create_inbox_ai_suggest: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_inbox_ai_suggest_request** | **CreateInboxAiSuggestRequest**|  |

### Return type

**CreateInboxAiSuggestResponse**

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

# **create_inbox_canned_response**
> CreateInboxCannedResponseResponse create_inbox_canned_response(create_inbox_canned_response_request)

Create a canned response (added to the end of the list).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import inbox_api
from crossly.model.inbox.create_inbox_canned_response_response import CreateInboxCannedResponseResponse
from crossly.model.common.error import Error
from crossly.model.inbox.create_inbox_canned_response_request import CreateInboxCannedResponseRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = inbox_api.InboxApi(api_client)
    create_inbox_canned_response_request = CreateInboxCannedResponseRequest(
        name="name_example",
        body="body_example",
    ) # CreateInboxCannedResponseRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Create a canned response (added to the end of the list).
        api_response = api_instance.create_inbox_canned_response(create_inbox_canned_response_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling InboxApi->create_inbox_canned_response: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_inbox_canned_response_request** | **CreateInboxCannedResponseRequest**|  |

### Return type

**CreateInboxCannedResponseResponse**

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

# **create_inbox_conversation_block**
> CreateInboxConversationBlockResponse create_inbox_conversation_block(id)

Hide a conversation and, on a Crossly thread, block its buyer from messaging or buying from this seller again. `blocked: false` means a marketplace thread (eBay, Poshmark…): it is hidden, but only the marketplace can block its own member.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import inbox_api
from crossly.model.inbox.create_inbox_conversation_block_response import CreateInboxConversationBlockResponse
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
    api_instance = inbox_api.InboxApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Hide a conversation and, on a Crossly thread, block its buyer from messaging or buying from this seller again. `blocked: false` means a marketplace thread (eBay, Poshmark…): it is hidden, but only the marketplace can block its own member.
        api_response = api_instance.create_inbox_conversation_block(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling InboxApi->create_inbox_conversation_block: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**CreateInboxConversationBlockResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Default Response |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_inbox_conversation_bulk**
> CreateInboxConversationBulkResponse create_inbox_conversation_bulk(create_inbox_conversation_bulk_request)

Bulk mark read / mark unread / soft-delete / assign / unassign / snooze / unsnooze conversations.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import inbox_api
from crossly.model.inbox.create_inbox_conversation_bulk_response import CreateInboxConversationBulkResponse
from crossly.model.inbox.create_inbox_conversation_bulk_request import CreateInboxConversationBulkRequest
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
    api_instance = inbox_api.InboxApi(api_client)
    create_inbox_conversation_bulk_request = CreateInboxConversationBulkRequest(
        conversation_ids=[
            "conversation_ids_example",
        ],
        action="delete",
        assignee_user_id="assignee_user_id_example",
        snoozed_until="snoozed_until_example",
    ) # CreateInboxConversationBulkRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Bulk mark read / mark unread / soft-delete / assign / unassign / snooze / unsnooze conversations.
        api_response = api_instance.create_inbox_conversation_bulk(create_inbox_conversation_bulk_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling InboxApi->create_inbox_conversation_bulk: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_inbox_conversation_bulk_request** | **CreateInboxConversationBulkRequest**|  |

### Return type

**CreateInboxConversationBulkResponse**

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

# **create_inbox_conversation_bulk_ai_respond**
> CreateInboxConversationBulkAiRespondResponse create_inbox_conversation_bulk_ai_respond(create_inbox_conversation_bulk_ai_respond_request)

AI reply suggestion for multiple conversations — draft or send.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import inbox_api
from crossly.model.inbox.create_inbox_conversation_bulk_ai_respond_response import CreateInboxConversationBulkAiRespondResponse
from crossly.model.common.error import Error
from crossly.model.inbox.create_inbox_conversation_bulk_ai_respond_request import CreateInboxConversationBulkAiRespondRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = inbox_api.InboxApi(api_client)
    create_inbox_conversation_bulk_ai_respond_request = CreateInboxConversationBulkAiRespondRequest(
        conversation_ids=[
            "conversation_ids_example",
        ],
        mode="draft",
    ) # CreateInboxConversationBulkAiRespondRequest | 

    # example passing only required values which don't have defaults set
    try:
        # AI reply suggestion for multiple conversations — draft or send.
        api_response = api_instance.create_inbox_conversation_bulk_ai_respond(create_inbox_conversation_bulk_ai_respond_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling InboxApi->create_inbox_conversation_bulk_ai_respond: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_inbox_conversation_bulk_ai_respond_request** | **CreateInboxConversationBulkAiRespondRequest**|  |

### Return type

**CreateInboxConversationBulkAiRespondResponse**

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

# **create_inbox_conversation_offer_action**
> UpdateInboxConversationResponse create_inbox_conversation_offer_action(id, create_inbox_conversation_offer_action_request)

Accept / counter / decline an active offer on a conversation.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import inbox_api
from crossly.model.inbox.create_inbox_conversation_offer_action_request import CreateInboxConversationOfferActionRequest
from crossly.model.common.error import Error
from crossly.model.inbox.update_inbox_conversation_response import UpdateInboxConversationResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = inbox_api.InboxApi(api_client)
    id = "id_example" # str | 
    create_inbox_conversation_offer_action_request = CreateInboxConversationOfferActionRequest(
        action="accept",
        counter_amount=None,
    ) # CreateInboxConversationOfferActionRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Accept / counter / decline an active offer on a conversation.
        api_response = api_instance.create_inbox_conversation_offer_action(id, create_inbox_conversation_offer_action_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling InboxApi->create_inbox_conversation_offer_action: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_inbox_conversation_offer_action_request** | **CreateInboxConversationOfferActionRequest**|  |

### Return type

**UpdateInboxConversationResponse**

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

# **create_inbox_conversation_report**
> CreateInboxConversationReportResponse create_inbox_conversation_report(id, create_inbox_conversation_report_request)

Report a conversation's buyer (or one of their messages, `messageId`) to Crossly's trust team. Any platform's thread can be reported; on a Crossly thread the buyer is the reported member, on a marketplace thread the trust team reads the thread. Nothing is sent to the buyer.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import inbox_api
from crossly.model.inbox.create_inbox_conversation_report_response import CreateInboxConversationReportResponse
from crossly.model.common.error import Error
from crossly.model.inbox.create_inbox_conversation_report_request import CreateInboxConversationReportRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = inbox_api.InboxApi(api_client)
    id = "id_example" # str | 
    create_inbox_conversation_report_request = CreateInboxConversationReportRequest(
        reason="spam",
        details="details_example",
        message_id="message_id_example",
    ) # CreateInboxConversationReportRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Report a conversation's buyer (or one of their messages, `messageId`) to Crossly's trust team. Any platform's thread can be reported; on a Crossly thread the buyer is the reported member, on a marketplace thread the trust team reads the thread. Nothing is sent to the buyer.
        api_response = api_instance.create_inbox_conversation_report(id, create_inbox_conversation_report_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling InboxApi->create_inbox_conversation_report: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_inbox_conversation_report_request** | **CreateInboxConversationReportRequest**|  |

### Return type

**CreateInboxConversationReportResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Default Response |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_inbox_message_triage**
> CreateInboxMessageTriageResponse create_inbox_message_triage(id)

Manually re-triage a buyer message.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import inbox_api
from crossly.model.inbox.create_inbox_message_triage_response import CreateInboxMessageTriageResponse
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
    api_instance = inbox_api.InboxApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Manually re-triage a buyer message.
        api_response = api_instance.create_inbox_message_triage(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling InboxApi->create_inbox_message_triage: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**CreateInboxMessageTriageResponse**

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

# **create_inbox_offer**
> CreateInboxOfferResponse create_inbox_offer(id, create_inbox_offer_request)

Accept, counter, or decline an offer on a conversation.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import inbox_api
from crossly.model.inbox.create_inbox_offer_request import CreateInboxOfferRequest
from crossly.model.inbox.create_inbox_offer_response import CreateInboxOfferResponse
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
    api_instance = inbox_api.InboxApi(api_client)
    id = "id_example" # str | 
    create_inbox_offer_request = CreateInboxOfferRequest(
        action="accept",
        counter_amount=3.14,
    ) # CreateInboxOfferRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Accept, counter, or decline an offer on a conversation.
        api_response = api_instance.create_inbox_offer(id, create_inbox_offer_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling InboxApi->create_inbox_offer: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_inbox_offer_request** | **CreateInboxOfferRequest**|  |

### Return type

**CreateInboxOfferResponse**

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

# **create_inbox_reply**
> CreateInboxReplyResponse create_inbox_reply(id, body_request)

Send a reply to a conversation thread.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import inbox_api
from crossly.model.common.error import Error
from crossly.model.inbox.create_inbox_reply_response import CreateInboxReplyResponse
from crossly.model.common.body_request import BodyRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = inbox_api.InboxApi(api_client)
    id = "id_example" # str | 
    body_request = BodyRequest(
        body="body_example",
    ) # BodyRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Send a reply to a conversation thread.
        api_response = api_instance.create_inbox_reply(id, body_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling InboxApi->create_inbox_reply: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **body_request** | **BodyRequest**|  |

### Return type

**CreateInboxReplyResponse**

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

# **create_inbox_send_offer**
> CreateInboxSendOfferResponse create_inbox_send_offer(id, create_inbox_send_offer_request)

Make the buyer an offer inside a conversation (seller → buyer). Only where the conversation's canSendOffer is true (Grailed today). `amount` is in the listing's currency, above 0 and below the listing price (whole dollars on Grailed). The offer is in the thread at once as a message with offerAmount + offerStatus, deliveryStatus 'sending' until the platform confirms.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import inbox_api
from crossly.model.inbox.create_inbox_send_offer_response import CreateInboxSendOfferResponse
from crossly.model.common.error import Error
from crossly.model.inbox.create_inbox_send_offer_request import CreateInboxSendOfferRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = inbox_api.InboxApi(api_client)
    id = "id_example" # str | 
    create_inbox_send_offer_request = CreateInboxSendOfferRequest(
        amount=0,
        note="note_example",
    ) # CreateInboxSendOfferRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Make the buyer an offer inside a conversation (seller → buyer). Only where the conversation's canSendOffer is true (Grailed today). `amount` is in the listing's currency, above 0 and below the listing price (whole dollars on Grailed). The offer is in the thread at once as a message with offerAmount + offerStatus, deliveryStatus 'sending' until the platform confirms.
        api_response = api_instance.create_inbox_send_offer(id, create_inbox_send_offer_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling InboxApi->create_inbox_send_offer: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_inbox_send_offer_request** | **CreateInboxSendOfferRequest**|  |

### Return type

**CreateInboxSendOfferResponse**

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

# **create_video_request_answer**
> CreateVideoRequestAnswerResponse create_video_request_answer(id, create_video_request_answer_request)

Answer a video request with a clip you uploaded (POST /v1/video-requests/upload-url, then PUT the file to uploadUrl). The buyer is notified and the clip shows on the listing.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import inbox_api
from crossly.model.video.create_video_request_answer_request import CreateVideoRequestAnswerRequest
from crossly.model.common.error import Error
from crossly.model.video.create_video_request_answer_response import CreateVideoRequestAnswerResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = inbox_api.InboxApi(api_client)
    id = "id_example" # str | 
    create_video_request_answer_request = CreateVideoRequestAnswerRequest(
        video_url="video_url_example",
        note="note_example",
    ) # CreateVideoRequestAnswerRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Answer a video request with a clip you uploaded (POST /v1/video-requests/upload-url, then PUT the file to uploadUrl). The buyer is notified and the clip shows on the listing.
        api_response = api_instance.create_video_request_answer(id, create_video_request_answer_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling InboxApi->create_video_request_answer: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_video_request_answer_request** | **CreateVideoRequestAnswerRequest**|  |

### Return type

**CreateVideoRequestAnswerResponse**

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

# **create_video_request_decline**
> CreateVideoRequestAnswerResponse create_video_request_decline(id)

Decline a video request, with an optional note to the buyer.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import inbox_api
from crossly.model.video.create_video_request_decline_request import CreateVideoRequestDeclineRequest
from crossly.model.common.error import Error
from crossly.model.video.create_video_request_answer_response import CreateVideoRequestAnswerResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = inbox_api.InboxApi(api_client)
    id = "id_example" # str | 
    create_video_request_decline_request = CreateVideoRequestDeclineRequest(
        note="note_example",
    ) # CreateVideoRequestDeclineRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Decline a video request, with an optional note to the buyer.
        api_response = api_instance.create_video_request_decline(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling InboxApi->create_video_request_decline: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Decline a video request, with an optional note to the buyer.
        api_response = api_instance.create_video_request_decline(id, create_video_request_decline_request=create_video_request_decline_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling InboxApi->create_video_request_decline: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_video_request_decline_request** | **CreateVideoRequestDeclineRequest**|  | [optional]

### Return type

**CreateVideoRequestAnswerResponse**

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

# **create_video_request_upload_url**
> CreateVideoRequestUploadUrlResponse create_video_request_upload_url(create_funding_invoice_file_request)

A presigned upload for a video answer: PUT the file to uploadUrl with the same Content-Type and exact Content-Length, then answer with publicUrl.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import inbox_api
from crossly.model.video.create_video_request_upload_url_response import CreateVideoRequestUploadUrlResponse
from crossly.model.common.error import Error
from crossly.model.funding.create_funding_invoice_file_request import CreateFundingInvoiceFileRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = inbox_api.InboxApi(api_client)
    create_funding_invoice_file_request = CreateFundingInvoiceFileRequest(
        file_name="file_name_example",
        content_type="content_type_example",
        content_length=3.14,
    ) # CreateFundingInvoiceFileRequest | 

    # example passing only required values which don't have defaults set
    try:
        # A presigned upload for a video answer: PUT the file to uploadUrl with the same Content-Type and exact Content-Length, then answer with publicUrl.
        api_response = api_instance.create_video_request_upload_url(create_funding_invoice_file_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling InboxApi->create_video_request_upload_url: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_funding_invoice_file_request** | **CreateFundingInvoiceFileRequest**|  |

### Return type

**CreateVideoRequestUploadUrlResponse**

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

# **delete_inbox_canned_response**
> delete_inbox_canned_response(id)

Delete a canned response.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import inbox_api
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
    api_instance = inbox_api.InboxApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Delete a canned response.
        api_instance.delete_inbox_canned_response(id)
    except crossly.ApiException as e:
        print("Exception when calling InboxApi->delete_inbox_canned_response: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

void (empty response body)

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**204** | No Content — the request succeeded and there is no body. |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_inbox**
> GetInboxResponse get_inbox(id)

Get one conversation with its messages and the item it is about (itemTitle, itemThumbnail, itemPrice, itemCurrency, itemUrl on the platform, listingId in Crossly, crosslyListingSlug, canSendOffer). An offer made in the thread is a message with offerAmount + offerStatus.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import inbox_api
from crossly.model.common.error import Error
from crossly.model.inbox.get_inbox_response import GetInboxResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = inbox_api.InboxApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Get one conversation with its messages and the item it is about (itemTitle, itemThumbnail, itemPrice, itemCurrency, itemUrl on the platform, listingId in Crossly, crosslyListingSlug, canSendOffer). An offer made in the thread is a message with offerAmount + offerStatus.
        api_response = api_instance.get_inbox(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling InboxApi->get_inbox: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetInboxResponse**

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

# **get_inbox_assignee**
> GetInboxAssigneeResponse get_inbox_assignee()

Who a conversation can be assigned to: the account owner and every active teammate.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import inbox_api
from crossly.model.common.error import Error
from crossly.model.inbox.get_inbox_assignee_response import GetInboxAssigneeResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = inbox_api.InboxApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Who a conversation can be assigned to: the account owner and every active teammate.
        api_response = api_instance.get_inbox_assignee()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling InboxApi->get_inbox_assignee: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetInboxAssigneeResponse**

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

# **get_inbox_canned_response**
> GetInboxCannedResponseResponse get_inbox_canned_response()

List canned responses in the seller's order.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import inbox_api
from crossly.model.common.error import Error
from crossly.model.inbox.get_inbox_canned_response_response import GetInboxCannedResponseResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = inbox_api.InboxApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # List canned responses in the seller's order.
        api_response = api_instance.get_inbox_canned_response()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling InboxApi->get_inbox_canned_response: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetInboxCannedResponseResponse**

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

# **get_inbox_conversation_message**
> GetInboxConversationMessageResponse get_inbox_conversation_message(id)

Paginated messages for a conversation.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import inbox_api
from crossly.model.common.error import Error
from crossly.model.inbox.get_inbox_conversation_message_response import GetInboxConversationMessageResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = inbox_api.InboxApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Paginated messages for a conversation.
        api_response = api_instance.get_inbox_conversation_message(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling InboxApi->get_inbox_conversation_message: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetInboxConversationMessageResponse**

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

# **get_inbox_conversation_unread_count**
> CreateWeb3LaunchArtResponse get_inbox_conversation_unread_count()

Unread conversation count (threads only; /v1/inbox/counts adds offers).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import inbox_api
from crossly.model.common.error import Error
from crossly.model.web3.create_web3_launch_art_response import CreateWeb3LaunchArtResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = inbox_api.InboxApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Unread conversation count (threads only; /v1/inbox/counts adds offers).
        api_response = api_instance.get_inbox_conversation_unread_count()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling InboxApi->get_inbox_conversation_unread_count: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**CreateWeb3LaunchArtResponse**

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

# **get_inbox_count**
> GetInboxCountResponse get_inbox_count()

Inbox badges: unread and needs-reply, split into conversations and offers.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import inbox_api
from crossly.model.common.error import Error
from crossly.model.inbox.get_inbox_count_response import GetInboxCountResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = inbox_api.InboxApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Inbox badges: unread and needs-reply, split into conversations and offers.
        api_response = api_instance.get_inbox_count()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling InboxApi->get_inbox_count: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetInboxCountResponse**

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

# **get_inbox_setting**
> GetInboxSettingResponse get_inbox_setting()

Inbox settings: the needs-reply SLA thresholds (warnHours, breachHours) and the auto-assign rules.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import inbox_api
from crossly.model.inbox.get_inbox_setting_response import GetInboxSettingResponse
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
    api_instance = inbox_api.InboxApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Inbox settings: the needs-reply SLA thresholds (warnHours, breachHours) and the auto-assign rules.
        api_response = api_instance.get_inbox_setting()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling InboxApi->get_inbox_setting: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetInboxSettingResponse**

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

# **list_inbox**
> ListInboxResponse list_inbox()

List conversations. `filter` narrows to the rows GET /v1/inbox/counts counts; `assignee` (me | none | a user id) and `snoozed` to the team-triage views. Each row carries assigneeUserId, snoozedUntil and firstUnansweredAt (the needs-reply clock).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import inbox_api
from crossly.model.inbox.list_inbox_response import ListInboxResponse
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
    api_instance = inbox_api.InboxApi(api_client)
    page = 1 # int |  (optional) if omitted the server will use the default value of 1
    limit = 25 # int |  (optional) if omitted the server will use the default value of 25
    filter = "unread" # str | unread | needs_reply (services/inbox/attention.ts). Omit for all. (optional)
    assignee = "assignee_example" # str | me (the caller) | none (unassigned) | a user id. (optional)
    snoozed = True # bool | true = only threads snoozed until later. Otherwise snoozed threads are left out until they wake. (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # List conversations. `filter` narrows to the rows GET /v1/inbox/counts counts; `assignee` (me | none | a user id) and `snoozed` to the team-triage views. Each row carries assigneeUserId, snoozedUntil and firstUnansweredAt (the needs-reply clock).
        api_response = api_instance.list_inbox(page=page, limit=limit, filter=filter, assignee=assignee, snoozed=snoozed)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling InboxApi->list_inbox: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **page** | **int**|  | [optional] if omitted the server will use the default value of 1
 **limit** | **int**|  | [optional] if omitted the server will use the default value of 25
 **filter** | **str**| unread | needs_reply (services/inbox/attention.ts). Omit for all. | [optional]
 **assignee** | **str**| me (the caller) | none (unassigned) | a user id. | [optional]
 **snoozed** | **bool**| true &#x3D; only threads snoozed until later. Otherwise snoozed threads are left out until they wake. | [optional]

### Return type

**ListInboxResponse**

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

# **list_video_requests**
> ListVideoRequestsResponse list_video_requests()

Buyers asking for a video of your items. status: open (default), answered, declined or all.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import inbox_api
from crossly.model.common.error import Error
from crossly.model.video.list_video_requests_response import ListVideoRequestsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = inbox_api.InboxApi(api_client)
    status = "all" # str |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Buyers asking for a video of your items. status: open (default), answered, declined or all.
        api_response = api_instance.list_video_requests(status=status)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling InboxApi->list_video_requests: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **status** | **str**|  | [optional]

### Return type

**ListVideoRequestsResponse**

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

# **update_inbox_canned_response**
> CreateInboxCannedResponseResponse update_inbox_canned_response(id, update_inbox_canned_response_request)

Update a canned response.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import inbox_api
from crossly.model.inbox.create_inbox_canned_response_response import CreateInboxCannedResponseResponse
from crossly.model.common.error import Error
from crossly.model.inbox.update_inbox_canned_response_request import UpdateInboxCannedResponseRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = inbox_api.InboxApi(api_client)
    id = "id_example" # str | 
    update_inbox_canned_response_request = UpdateInboxCannedResponseRequest(
        name="name_example",
        body="body_example",
    ) # UpdateInboxCannedResponseRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Update a canned response.
        api_response = api_instance.update_inbox_canned_response(id, update_inbox_canned_response_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling InboxApi->update_inbox_canned_response: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_inbox_canned_response_request** | **UpdateInboxCannedResponseRequest**|  |

### Return type

**CreateInboxCannedResponseResponse**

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

# **update_inbox_canned_response_order**
> GetInboxCannedResponseResponse update_inbox_canned_response_order(update_inbox_canned_response_order_request)

Reorder canned responses.

Pass EVERY canned response id in the new order (first = top of the picker). A list with an unknown, missing or repeated id is refused with a validation error and nothing changes.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import inbox_api
from crossly.model.common.error import Error
from crossly.model.inbox.update_inbox_canned_response_order_request import UpdateInboxCannedResponseOrderRequest
from crossly.model.inbox.get_inbox_canned_response_response import GetInboxCannedResponseResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = inbox_api.InboxApi(api_client)
    update_inbox_canned_response_order_request = UpdateInboxCannedResponseOrderRequest(
        ids=[
            "ids_example",
        ],
    ) # UpdateInboxCannedResponseOrderRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Reorder canned responses.
        api_response = api_instance.update_inbox_canned_response_order(update_inbox_canned_response_order_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling InboxApi->update_inbox_canned_response_order: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_inbox_canned_response_order_request** | **UpdateInboxCannedResponseOrderRequest**|  |

### Return type

**GetInboxCannedResponseResponse**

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

# **update_inbox_conversation**
> UpdateInboxConversationResponse update_inbox_conversation(id, update_inbox_conversation_request)

Mark read / change status / close a conversation; assign it (assigneeUserId: the owner or an active teammate, null = unassign) or snooze it (snoozedUntil ISO, null = bring it back).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import inbox_api
from crossly.model.common.error import Error
from crossly.model.inbox.update_inbox_conversation_request import UpdateInboxConversationRequest
from crossly.model.inbox.update_inbox_conversation_response import UpdateInboxConversationResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = inbox_api.InboxApi(api_client)
    id = "id_example" # str | 
    update_inbox_conversation_request = UpdateInboxConversationRequest(
        is_read=True,
        status="open",
        assignee_user_id="assignee_user_id_example",
        snoozed_until="snoozed_until_example",
    ) # UpdateInboxConversationRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Mark read / change status / close a conversation; assign it (assigneeUserId: the owner or an active teammate, null = unassign) or snooze it (snoozedUntil ISO, null = bring it back).
        api_response = api_instance.update_inbox_conversation(id, update_inbox_conversation_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling InboxApi->update_inbox_conversation: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_inbox_conversation_request** | **UpdateInboxConversationRequest**|  |

### Return type

**UpdateInboxConversationResponse**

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

# **update_inbox_setting**
> GetInboxSettingResponse update_inbox_setting(update_inbox_setting_request)

Save the inbox settings: slaWarnHours / slaBreachHours (1-720, red at or after amber) and autoAssignRules (each names a platform and/or a label and an assigneeUserId on the team). Fields left out keep their value.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import inbox_api
from crossly.model.inbox.get_inbox_setting_response import GetInboxSettingResponse
from crossly.model.common.error import Error
from crossly.model.inbox.update_inbox_setting_request import UpdateInboxSettingRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = inbox_api.InboxApi(api_client)
    update_inbox_setting_request = UpdateInboxSettingRequest(
        sla_warn_hours=3.14,
        sla_breach_hours=3.14,
        auto_assign_rules=[
            UpdateInboxSettingRequestAutoAssignRules(
                assignee_user_id="assignee_user_id_example",
                id="id_example",
                platform="platform_example",
                label="label_example",
            ),
        ],
    ) # UpdateInboxSettingRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Save the inbox settings: slaWarnHours / slaBreachHours (1-720, red at or after amber) and autoAssignRules (each names a platform and/or a label and an assigneeUserId on the team). Fields left out keep their value.
        api_response = api_instance.update_inbox_setting(update_inbox_setting_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling InboxApi->update_inbox_setting: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_inbox_setting_request** | **UpdateInboxSettingRequest**|  |

### Return type

**GetInboxSettingResponse**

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

