# crossly.TeamApi

All URIs are relative to *https://crossly.net/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_team_accept**](TeamApi.md#create_team_accept) | **POST** /v1/team/accept | Accept a team invitation by the raw token from its link.
[**create_team_invite**](TeamApi.md#create_team_invite) | **POST** /v1/team/invites | Invite someone to one or more stores, each with its permissions; returns the one-time accept URL.
[**create_team_invite2**](TeamApi.md#create_team_invite2) | **POST** /v1/team/invite | Issue a team invitation; returns the one-time accept URL (nothing is emailed).
[**create_team_leave**](TeamApi.md#create_team_leave) | **POST** /v1/team/leave | Leave every team this user is currently a member of.
[**create_team_member_store**](TeamApi.md#create_team_member_store) | **POST** /v1/team/members/{id}/stores | Add a team member to a store with its permissions.
[**create_team_revoke**](TeamApi.md#create_team_revoke) | **POST** /v1/team/revoke | Revoke a pending invite OR an active team member.
[**create_team_role**](TeamApi.md#create_team_role) | **POST** /v1/team/roles | Save a custom team role: a name and the store permissions it holds.
[**delete_team_member_store**](TeamApi.md#delete_team_member_store) | **DELETE** /v1/team/members/{id}/stores/{store} | Remove a team member from one store (their other stores stay).
[**delete_team_role**](TeamApi.md#delete_team_role) | **DELETE** /v1/team/roles/{id} | Delete a saved team role; grants following it keep what they hold, as custom grants.
[**get_assignee**](TeamApi.md#get_assignee) | **GET** /v1/assignees | The teammates work can be assigned to (active seats; isMe marks yours).
[**get_team**](TeamApi.md#get_team) | **GET** /v1/team | List pending team invitations + active members.
[**get_team_alert_routing**](TeamApi.md#get_team_alert_routing) | **GET** /v1/team/alert-routing | Who gets each alert group of a store: the owner, routed teammates, and the teammates&#39; channels.
[**get_team_member**](TeamApi.md#get_team_member) | **GET** /v1/team/members/{id} | One team member: added, last active and the stores they staff.
[**get_team_member_governance**](TeamApi.md#get_team_member_governance) | **GET** /v1/team/members/{id}/governance | A teammate&#39;s access window (end date) and working hours.
[**get_team_member_store**](TeamApi.md#get_team_member_store) | **GET** /v1/team/members/{id}/stores/{store} | A member&#39;s permissions and limits in one store (&#x60;all&#x60; &#x3D; all current and future stores).
[**get_team_role**](TeamApi.md#get_team_role) | **GET** /v1/team/roles/{id} | One saved team role with the store grants following it.
[**get_team_security**](TeamApi.md#get_team_security) | **GET** /v1/team/security | The team&#39;s two-step sign-in rule, with which teammates have a second factor.
[**list_team_invites**](TeamApi.md#list_team_invites) | **GET** /v1/team/invites | List team invitations with the stores each adds the person to.
[**list_team_members**](TeamApi.md#list_team_members) | **GET** /v1/team/members | List team members with the stores each staffs (search, store, preset, permission, status, last active).
[**list_team_roles**](TeamApi.md#list_team_roles) | **GET** /v1/team/roles | List the saved custom team roles, each with how many store grants follow it.
[**list_team_stores**](TeamApi.md#list_team_stores) | **GET** /v1/team/stores | The stores whose team you may see, invite to and manage.
[**update_team**](TeamApi.md#update_team) | **PATCH** /v1/team/{memberId} | Update a team member&#39;s scopes (owner only).
[**update_team_alert_routing**](TeamApi.md#update_team_alert_routing) | **PATCH** /v1/team/alert-routing | Set who gets one alert group&#39;s alerts in a store (teammates, the owner, channels).
[**update_team_member_governance**](TeamApi.md#update_team_member_governance) | **PATCH** /v1/team/members/{id}/governance | Set or clear a teammate&#39;s access window (end date) and working hours.
[**update_team_member_store**](TeamApi.md#update_team_member_store) | **PUT** /v1/team/members/{id}/stores/{store} | Set a member&#39;s permissions and limits in one store.
[**update_team_role**](TeamApi.md#update_team_role) | **PATCH** /v1/team/roles/{id} | Change a saved team role; a permission change reaches every store grant following it.
[**update_team_security**](TeamApi.md#update_team_security) | **PATCH** /v1/team/security | Require (or stop requiring) two-step sign-in of every teammate.


# **create_team_accept**
> CreateTeamAcceptResponse create_team_accept(token_object)

Accept a team invitation by the raw token from its link.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import team_api
from crossly.model.team.create_team_accept_response import CreateTeamAcceptResponse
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
    api_instance = team_api.TeamApi(api_client)
    token_object = TokenObject(
        token="token_example",
    ) # TokenObject | 

    # example passing only required values which don't have defaults set
    try:
        # Accept a team invitation by the raw token from its link.
        api_response = api_instance.create_team_accept(token_object)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling TeamApi->create_team_accept: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **token_object** | **TokenObject**|  |

### Return type

**CreateTeamAcceptResponse**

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

# **create_team_invite**
> CreateTeamInviteResponse create_team_invite(create_team_invite_request)

Invite someone to one or more stores, each with its permissions; returns the one-time accept URL.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import team_api
from crossly.model.team.create_team_invite_response import CreateTeamInviteResponse
from crossly.model.common.error import Error
from crossly.model.team.create_team_invite_request import CreateTeamInviteRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = team_api.TeamApi(api_client)
    create_team_invite_request = CreateTeamInviteRequest(
        invitee_email="invitee_email_example",
        stores=[
            CreateTeamMemberStoreRequest(
                store="store_example",
                permissions=[
                    "permissions_example",
                ],
                limits=TeamMemberStoreResponseDataAccessLimits(
                    refund_cap_cents=3.14,
                    discount_cap_pct=3.14,
                    ad_spend_cap_cents=3.14,
                    marketplaces=[
                        "marketplaces_example",
                    ],
                ),
                role_id="role_id_example",
            ),
        ],
    ) # CreateTeamInviteRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Invite someone to one or more stores, each with its permissions; returns the one-time accept URL.
        api_response = api_instance.create_team_invite(create_team_invite_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling TeamApi->create_team_invite: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_team_invite_request** | **CreateTeamInviteRequest**|  |

### Return type

**CreateTeamInviteResponse**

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

# **create_team_invite2**
> CreateTeamInvite2Response create_team_invite2(create_team_invite2_request)

Issue a team invitation; returns the one-time accept URL (nothing is emailed).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import team_api
from crossly.model.team.create_team_invite2_response import CreateTeamInvite2Response
from crossly.model.team.create_team_invite2_request import CreateTeamInvite2Request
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
    api_instance = team_api.TeamApi(api_client)
    create_team_invite2_request = CreateTeamInvite2Request(
        invitee_email="invitee_email_example",
        scopes=[
            "scopes_example",
        ],
        role="va",
    ) # CreateTeamInvite2Request | 

    # example passing only required values which don't have defaults set
    try:
        # Issue a team invitation; returns the one-time accept URL (nothing is emailed).
        api_response = api_instance.create_team_invite2(create_team_invite2_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling TeamApi->create_team_invite2: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_team_invite2_request** | **CreateTeamInvite2Request**|  |

### Return type

**CreateTeamInvite2Response**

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

# **create_team_leave**
> CreateTeamLeaveResponse create_team_leave()

Leave every team this user is currently a member of.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import team_api
from crossly.model.common.error import Error
from crossly.model.team.create_team_leave_response import CreateTeamLeaveResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = team_api.TeamApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Leave every team this user is currently a member of.
        api_response = api_instance.create_team_leave()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling TeamApi->create_team_leave: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**CreateTeamLeaveResponse**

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

# **create_team_member_store**
> TeamMemberStoreResponse create_team_member_store(id, create_team_member_store_request)

Add a team member to a store with its permissions.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import team_api
from crossly.model.common.team_member_store_response import TeamMemberStoreResponse
from crossly.model.team.create_team_member_store_request import CreateTeamMemberStoreRequest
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
    api_instance = team_api.TeamApi(api_client)
    id = "id_example" # str | 
    create_team_member_store_request = CreateTeamMemberStoreRequest(
        store="store_example",
        permissions=[
            "permissions_example",
        ],
        limits=TeamMemberStoreResponseDataAccessLimits(
            refund_cap_cents=3.14,
            discount_cap_pct=3.14,
            ad_spend_cap_cents=3.14,
            marketplaces=[
                "marketplaces_example",
            ],
        ),
        role_id="role_id_example",
    ) # CreateTeamMemberStoreRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Add a team member to a store with its permissions.
        api_response = api_instance.create_team_member_store(id, create_team_member_store_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling TeamApi->create_team_member_store: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_team_member_store_request** | **CreateTeamMemberStoreRequest**|  |

### Return type

**TeamMemberStoreResponse**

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

# **create_team_revoke**
> CreateTeamRevokeResponse create_team_revoke(create_team_revoke_request)

Revoke a pending invite OR an active team member.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import team_api
from crossly.model.team.create_team_revoke_response import CreateTeamRevokeResponse
from crossly.model.team.create_team_revoke_request import CreateTeamRevokeRequest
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
    api_instance = team_api.TeamApi(api_client)
    create_team_revoke_request = CreateTeamRevokeRequest(
        invitation_id="invitation_id_example",
        member_id="member_id_example",
    ) # CreateTeamRevokeRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Revoke a pending invite OR an active team member.
        api_response = api_instance.create_team_revoke(create_team_revoke_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling TeamApi->create_team_revoke: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_team_revoke_request** | **CreateTeamRevokeRequest**|  |

### Return type

**CreateTeamRevokeResponse**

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

# **create_team_role**
> CreateTeamRoleResponse create_team_role(create_team_role_request)

Save a custom team role: a name and the store permissions it holds.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import team_api
from crossly.model.team.create_team_role_response import CreateTeamRoleResponse
from crossly.model.common.error import Error
from crossly.model.team.create_team_role_request import CreateTeamRoleRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = team_api.TeamApi(api_client)
    create_team_role_request = CreateTeamRoleRequest(
        name="name_example",
        permissions=[
            "permissions_example",
        ],
        description="description_example",
    ) # CreateTeamRoleRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Save a custom team role: a name and the store permissions it holds.
        api_response = api_instance.create_team_role(create_team_role_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling TeamApi->create_team_role: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_team_role_request** | **CreateTeamRoleRequest**|  |

### Return type

**CreateTeamRoleResponse**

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

# **delete_team_member_store**
> DeleteLiveClipResponse delete_team_member_store(id, store)

Remove a team member from one store (their other stores stay).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import team_api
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
    api_instance = team_api.TeamApi(api_client)
    id = "id_example" # str | 
    store = "store_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Remove a team member from one store (their other stores stay).
        api_response = api_instance.delete_team_member_store(id, store)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling TeamApi->delete_team_member_store: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **store** | **str**|  |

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

# **delete_team_role**
> DeleteTeamRoleResponse delete_team_role(id)

Delete a saved team role; grants following it keep what they hold, as custom grants.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import team_api
from crossly.model.common.error import Error
from crossly.model.team.delete_team_role_response import DeleteTeamRoleResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = team_api.TeamApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Delete a saved team role; grants following it keep what they hold, as custom grants.
        api_response = api_instance.delete_team_role(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling TeamApi->delete_team_role: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**DeleteTeamRoleResponse**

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

# **get_assignee**
> GetAssigneeResponse get_assignee()

The teammates work can be assigned to (active seats; isMe marks yours).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import team_api
from crossly.model.common.error import Error
from crossly.model.common.get_assignee_response import GetAssigneeResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = team_api.TeamApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # The teammates work can be assigned to (active seats; isMe marks yours).
        api_response = api_instance.get_assignee()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling TeamApi->get_assignee: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetAssigneeResponse**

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

# **get_team**
> GetTeamResponse get_team()

List pending team invitations + active members.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import team_api
from crossly.model.team.get_team_response import GetTeamResponse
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
    api_instance = team_api.TeamApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # List pending team invitations + active members.
        api_response = api_instance.get_team()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling TeamApi->get_team: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetTeamResponse**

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

# **get_team_alert_routing**
> GetTeamAlertRoutingResponse get_team_alert_routing()

Who gets each alert group of a store: the owner, routed teammates, and the teammates' channels.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import team_api
from crossly.model.common.error import Error
from crossly.model.team.get_team_alert_routing_response import GetTeamAlertRoutingResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = team_api.TeamApi(api_client)
    storefront_id = "storefrontId_example" # str |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Who gets each alert group of a store: the owner, routed teammates, and the teammates' channels.
        api_response = api_instance.get_team_alert_routing(storefront_id=storefront_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling TeamApi->get_team_alert_routing: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **storefront_id** | **str**|  | [optional]

### Return type

**GetTeamAlertRoutingResponse**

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

# **get_team_member**
> GetTeamMemberResponse get_team_member(id)

One team member: added, last active and the stores they staff.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import team_api
from crossly.model.team.get_team_member_response import GetTeamMemberResponse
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
    api_instance = team_api.TeamApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # One team member: added, last active and the stores they staff.
        api_response = api_instance.get_team_member(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling TeamApi->get_team_member: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetTeamMemberResponse**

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

# **get_team_member_governance**
> GetTeamMemberGovernanceResponse get_team_member_governance(id)

A teammate's access window (end date) and working hours.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import team_api
from crossly.model.common.error import Error
from crossly.model.team.get_team_member_governance_response import GetTeamMemberGovernanceResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = team_api.TeamApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # A teammate's access window (end date) and working hours.
        api_response = api_instance.get_team_member_governance(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling TeamApi->get_team_member_governance: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetTeamMemberGovernanceResponse**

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

# **get_team_member_store**
> TeamMemberStoreResponse get_team_member_store(id, store)

A member's permissions and limits in one store (`all` = all current and future stores).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import team_api
from crossly.model.common.team_member_store_response import TeamMemberStoreResponse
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
    api_instance = team_api.TeamApi(api_client)
    id = "id_example" # str | 
    store = "store_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # A member's permissions and limits in one store (`all` = all current and future stores).
        api_response = api_instance.get_team_member_store(id, store)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling TeamApi->get_team_member_store: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **store** | **str**|  |

### Return type

**TeamMemberStoreResponse**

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

# **get_team_role**
> GetTeamRoleResponse get_team_role(id)

One saved team role with the store grants following it.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import team_api
from crossly.model.common.error import Error
from crossly.model.team.get_team_role_response import GetTeamRoleResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = team_api.TeamApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # One saved team role with the store grants following it.
        api_response = api_instance.get_team_role(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling TeamApi->get_team_role: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetTeamRoleResponse**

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

# **get_team_security**
> GetTeamSecurityResponse get_team_security()

The team's two-step sign-in rule, with which teammates have a second factor.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import team_api
from crossly.model.team.get_team_security_response import GetTeamSecurityResponse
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
    api_instance = team_api.TeamApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # The team's two-step sign-in rule, with which teammates have a second factor.
        api_response = api_instance.get_team_security()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling TeamApi->get_team_security: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetTeamSecurityResponse**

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

# **list_team_invites**
> ListTeamInvitesResponse list_team_invites()

List team invitations with the stores each adds the person to.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import team_api
from crossly.model.common.error import Error
from crossly.model.team.list_team_invites_response import ListTeamInvitesResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = team_api.TeamApi(api_client)
    store = "store_example" # str |  (optional)
    status = "all" # str |  (optional)
    sort = "expires" # str |  (optional)
    q = "q_example" # str |  (optional)
    page = 3.14 # float |  (optional)
    page_size = 3.14 # float |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # List team invitations with the stores each adds the person to.
        api_response = api_instance.list_team_invites(store=store, status=status, sort=sort, q=q, page=page, page_size=page_size)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling TeamApi->list_team_invites: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **store** | **str**|  | [optional]
 **status** | **str**|  | [optional]
 **sort** | **str**|  | [optional]
 **q** | **str**|  | [optional]
 **page** | **float**|  | [optional]
 **page_size** | **float**|  | [optional]

### Return type

**ListTeamInvitesResponse**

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

# **list_team_members**
> ListTeamMembersResponse list_team_members()

List team members with the stores each staffs (search, store, preset, permission, status, last active).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import team_api
from crossly.model.team.list_team_members_response import ListTeamMembersResponse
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
    api_instance = team_api.TeamApi(api_client)
    store = "store_example" # str | A store id, or 'all' (members holding the all-stores entry). (optional)
    role = "role_example" # str | A preset id (viewer…admin), 'custom', the account role 'account_admin', or `role:<id>` (a saved team role's followers). (optional)
    permission = "permission_example" # str |  (optional)
    status = "active" # str | active = reaches at least one store; no_stores = a seat with no store yet. (optional)
    last_active = "never" # str |  (optional)
    sort = "name" # str |  (optional)
    q = "q_example" # str |  (optional)
    page = 3.14 # float |  (optional)
    page_size = 3.14 # float |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # List team members with the stores each staffs (search, store, preset, permission, status, last active).
        api_response = api_instance.list_team_members(store=store, role=role, permission=permission, status=status, last_active=last_active, sort=sort, q=q, page=page, page_size=page_size)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling TeamApi->list_team_members: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **store** | **str**| A store id, or &#39;all&#39; (members holding the all-stores entry). | [optional]
 **role** | **str**| A preset id (viewer…admin), &#39;custom&#39;, the account role &#39;account_admin&#39;, or &#x60;role:&lt;id&gt;&#x60; (a saved team role&#39;s followers). | [optional]
 **permission** | **str**|  | [optional]
 **status** | **str**| active &#x3D; reaches at least one store; no_stores &#x3D; a seat with no store yet. | [optional]
 **last_active** | **str**|  | [optional]
 **sort** | **str**|  | [optional]
 **q** | **str**|  | [optional]
 **page** | **float**|  | [optional]
 **page_size** | **float**|  | [optional]

### Return type

**ListTeamMembersResponse**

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

# **list_team_roles**
> ListTeamRolesResponse list_team_roles()

List the saved custom team roles, each with how many store grants follow it.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import team_api
from crossly.model.common.error import Error
from crossly.model.team.list_team_roles_response import ListTeamRolesResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = team_api.TeamApi(api_client)
    page = 3.14 # float |  (optional)
    page_size = 3.14 # float |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # List the saved custom team roles, each with how many store grants follow it.
        api_response = api_instance.list_team_roles(page=page, page_size=page_size)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling TeamApi->list_team_roles: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **page** | **float**|  | [optional]
 **page_size** | **float**|  | [optional]

### Return type

**ListTeamRolesResponse**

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

# **list_team_stores**
> ListTeamStoresResponse list_team_stores()

The stores whose team you may see, invite to and manage.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import team_api
from crossly.model.team.list_team_stores_response import ListTeamStoresResponse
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
    api_instance = team_api.TeamApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # The stores whose team you may see, invite to and manage.
        api_response = api_instance.list_team_stores()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling TeamApi->list_team_stores: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListTeamStoresResponse**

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

# **update_team**
> OkResponse update_team(member_id, update_team_request)

Update a team member's scopes (owner only).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import team_api
from crossly.model.common.ok_response import OkResponse
from crossly.model.team.update_team_request import UpdateTeamRequest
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
    api_instance = team_api.TeamApi(api_client)
    member_id = "memberId_example" # str | 
    update_team_request = UpdateTeamRequest(
        scopes=[
            "scopes_example",
        ],
    ) # UpdateTeamRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Update a team member's scopes (owner only).
        api_response = api_instance.update_team(member_id, update_team_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling TeamApi->update_team: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **member_id** | **str**|  |
 **update_team_request** | **UpdateTeamRequest**|  |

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

# **update_team_alert_routing**
> UpdateTeamAlertRoutingResponse update_team_alert_routing(update_team_alert_routing_request)

Set who gets one alert group's alerts in a store (teammates, the owner, channels).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import team_api
from crossly.model.team.update_team_alert_routing_request import UpdateTeamAlertRoutingRequest
from crossly.model.common.error import Error
from crossly.model.team.update_team_alert_routing_response import UpdateTeamAlertRoutingResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = team_api.TeamApi(api_client)
    update_team_alert_routing_request = UpdateTeamAlertRoutingRequest(
        group="group_example",
        member_user_ids=[
            "member_user_ids_example",
        ],
        storefront_id="storefront_id_example",
        include_owner=True,
        channels=UpdateTeamAlertRoutingRequestChannels(
            email=True,
            push=True,
            in_app=True,
        ),
    ) # UpdateTeamAlertRoutingRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Set who gets one alert group's alerts in a store (teammates, the owner, channels).
        api_response = api_instance.update_team_alert_routing(update_team_alert_routing_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling TeamApi->update_team_alert_routing: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_team_alert_routing_request** | **UpdateTeamAlertRoutingRequest**|  |

### Return type

**UpdateTeamAlertRoutingResponse**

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

# **update_team_member_governance**
> GetTeamMemberGovernanceResponse update_team_member_governance(id, update_team_member_governance_request)

Set or clear a teammate's access window (end date) and working hours.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import team_api
from crossly.model.common.error import Error
from crossly.model.team.get_team_member_governance_response import GetTeamMemberGovernanceResponse
from crossly.model.team.update_team_member_governance_request import UpdateTeamMemberGovernanceRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = team_api.TeamApi(api_client)
    id = "id_example" # str | 
    update_team_member_governance_request = UpdateTeamMemberGovernanceRequest(
        access_expires_at="access_expires_at_example",
        working_hours=UpdateTeamMemberGovernanceRequestWorkingHours(
            tz="tz_example",
            days=[
                3.14,
            ],
            start="start_example",
            end="end_example",
        ),
    ) # UpdateTeamMemberGovernanceRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Set or clear a teammate's access window (end date) and working hours.
        api_response = api_instance.update_team_member_governance(id, update_team_member_governance_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling TeamApi->update_team_member_governance: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_team_member_governance_request** | **UpdateTeamMemberGovernanceRequest**|  |

### Return type

**GetTeamMemberGovernanceResponse**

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

# **update_team_member_store**
> TeamMemberStoreResponse update_team_member_store(id, store, update_team_member_store_request)

Set a member's permissions and limits in one store.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import team_api
from crossly.model.common.team_member_store_response import TeamMemberStoreResponse
from crossly.model.common.error import Error
from crossly.model.team.update_team_member_store_request import UpdateTeamMemberStoreRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = team_api.TeamApi(api_client)
    id = "id_example" # str | 
    store = "store_example" # str | 
    update_team_member_store_request = UpdateTeamMemberStoreRequest(
        permissions=[
            "permissions_example",
        ],
        limits=TeamMemberStoreResponseDataAccessLimits(
            refund_cap_cents=3.14,
            discount_cap_pct=3.14,
            ad_spend_cap_cents=3.14,
            marketplaces=[
                "marketplaces_example",
            ],
        ),
        role_id="role_id_example",
    ) # UpdateTeamMemberStoreRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Set a member's permissions and limits in one store.
        api_response = api_instance.update_team_member_store(id, store, update_team_member_store_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling TeamApi->update_team_member_store: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **store** | **str**|  |
 **update_team_member_store_request** | **UpdateTeamMemberStoreRequest**|  |

### Return type

**TeamMemberStoreResponse**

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

# **update_team_role**
> CreateTeamRoleResponse update_team_role(id, update_team_role_request)

Change a saved team role; a permission change reaches every store grant following it.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import team_api
from crossly.model.team.create_team_role_response import CreateTeamRoleResponse
from crossly.model.common.error import Error
from crossly.model.team.update_team_role_request import UpdateTeamRoleRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = team_api.TeamApi(api_client)
    id = "id_example" # str | 
    update_team_role_request = UpdateTeamRoleRequest(
        name="name_example",
        description="description_example",
        permissions=[
            "permissions_example",
        ],
    ) # UpdateTeamRoleRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Change a saved team role; a permission change reaches every store grant following it.
        api_response = api_instance.update_team_role(id, update_team_role_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling TeamApi->update_team_role: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **update_team_role_request** | **UpdateTeamRoleRequest**|  |

### Return type

**CreateTeamRoleResponse**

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

# **update_team_security**
> GetTeamSecurityResponse update_team_security(update_team_security_request)

Require (or stop requiring) two-step sign-in of every teammate.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import team_api
from crossly.model.team.get_team_security_response import GetTeamSecurityResponse
from crossly.model.common.error import Error
from crossly.model.team.update_team_security_request import UpdateTeamSecurityRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = team_api.TeamApi(api_client)
    update_team_security_request = UpdateTeamSecurityRequest(
        require_two_factor=True,
    ) # UpdateTeamSecurityRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Require (or stop requiring) two-step sign-in of every teammate.
        api_response = api_instance.update_team_security(update_team_security_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling TeamApi->update_team_security: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_team_security_request** | **UpdateTeamSecurityRequest**|  |

### Return type

**GetTeamSecurityResponse**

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

