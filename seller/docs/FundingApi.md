# crossly.FundingApi

All URIs are relative to *https://crossly.net/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_funding_apply**](FundingApi.md#create_funding_apply) | **POST** /v1/funding/apply | Apply for Crossly Funding. Decided at once on the checklist rules: approved opens your line (limit &#x3D; 25% of 90 days of settled Crossly payouts), declined lists why, needs_review goes to a person.
[**create_funding_draw**](FundingApi.md#create_funding_draw) | **POST** /v1/funding/draws | Draw on your line for a supplier order. Send the supplier, the invoice (an uploaded invoiceFileId from POST /v1/funding/invoice-files, a reference, or a URL) and the APR from the quote you accepted (acceptedAprBps); refused if your rate changed. The advance is held as in-platform Crossly balance, never cash. Idempotent on idempotencyKey.
[**create_funding_draw_approve**](FundingApi.md#create_funding_draw_approve) | **POST** /v1/funding/draws/{id}/approve | Approve a held draw. The two-person rule needs two distinct approvers; the requester never approves their own.
[**create_funding_draw_quote**](FundingApi.md#create_funding_draw_quote) | **POST** /v1/funding/draws/quote | The disclosure for a draw of amountCents: APR, the simple-interest fee for the full term, the total and the due date, plus your available headroom. Nothing is drawn.
[**create_funding_draw_reject**](FundingApi.md#create_funding_draw_reject) | **POST** /v1/funding/draws/{id}/reject | Reject a held draw. Nothing was drawn, so nothing is owed.
[**create_funding_draw_use**](FundingApi.md#create_funding_draw_use) | **POST** /v1/funding/draws/use | Request a draw for an approved use. Refused by the spend controls, held for approval (stage requested — no debt until disbursed), or disbursed at once as restricted funding CBX. A DEBT with interest: show the disclosure first.
[**create_funding_invoice_file**](FundingApi.md#create_funding_invoice_file) | **POST** /v1/funding/invoice-files | Sign an upload for a supplier invoice: a PDF or image (application/pdf, image/jpeg, image/png, image/webp, image/heic) of at most 15 MB. PUT the bytes to uploadUrl with the same Content-Type and exactly contentLength bytes, then draw with invoiceFileId &#x3D; file.id. Stored privately; one draw per file.
[**create_funding_pay_crossly_fee**](FundingApi.md#create_funding_pay_crossly_fee) | **POST** /v1/funding/pay/crossly-fees | Pay an open invoice of your Crossly plan with restricted funding CBX (no card is charged; the invoice is marked paid). Idempotent per invoice.
[**create_funding_pay_shipping_label**](FundingApi.md#create_funding_pay_shipping_label) | **POST** /v1/funding/pay/shipping-labels | Top up your shipping wallet with restricted funding CBX; labels you buy are then debited from it. Idempotent on idempotencyKey. Refused when the spend controls forbid shipping labels or it is over your approval threshold with no approved draw.
[**create_funding_pay_vault_fee**](FundingApi.md#create_funding_pay_vault_fee) | **POST** /v1/funding/pay/vault-fees | Ship a stored Vault unit home and pay its fee (shipping, storage owed, early withdrawal) with restricted funding CBX instead of your card.
[**create_funding_pool_stake**](FundingApi.md#create_funding_pool_stake) | **POST** /v1/funding/pool/stake | Stake earned CBX into the funding pool. Refused, with the reason, until the pool is live and staking is open.
[**create_funding_pool_unstake**](FundingApi.md#create_funding_pool_unstake) | **POST** /v1/funding/pool/unstake | Queue an unstake. Paid first-in first-out once your lockup has passed.
[**create_funding_pool_unstake_cancel**](FundingApi.md#create_funding_pool_unstake_cancel) | **POST** /v1/funding/pool/unstake/{id}/cancel | Cancel a queued unstake that has not been paid yet.
[**create_funding_pool_waitlist**](FundingApi.md#create_funding_pool_waitlist) | **POST** /v1/funding/pool/waitlist | Join the staker waitlist: told the moment staking into the funding pool opens.
[**create_funding_repay**](FundingApi.md#create_funding_repay) | **POST** /v1/funding/repay | Repay. source \&quot;balance\&quot; (default) takes it from your available Stripe payout balance and applies it at once. source \&quot;card\&quot; returns a PaymentIntent client secret to confirm with Stripe; source \&quot;checkout\&quot; returns checkoutUrl, a hosted Stripe Checkout page the seller pays on (no Stripe SDK needed). source \&quot;cbx\&quot; pays early from your EARNED CBX at the obligation rate (granted and funding CBX never repay a line) and applies at once. Card and checkout apply when the payment succeeds. Never more than you owe; idempotent on idempotencyKey.
[**create_funding_waitlist**](FundingApi.md#create_funding_waitlist) | **POST** /v1/funding/waitlist | Ask to be told when Crossly Funding opens (while the funding pool holds no capital). Idempotent: one entry per seller, the first ask keeps its place; requestedAmountCents (optional) is the amount you have in mind, never a limit. You are notified once, the first time the pool can lend.
[**delete_funding_member**](FundingApi.md#delete_funding_member) | **DELETE** /v1/funding/members/{memberUserId} | Remove a team member’s funding limit: they can no longer draw.
[**get_funding_control**](FundingApi.md#get_funding_control) | **GET** /v1/funding/controls | Your funding spend controls: approved uses, supplier allow/block lists, the approval threshold, the two-person rule and each team member’s funding limit.
[**get_funding_draw**](FundingApi.md#get_funding_draw) | **GET** /v1/funding/draws/{id} | One draw: amount, use, supplier, stage and its timeline (requested → approved → disbursed → spent → repaid).
[**get_funding_draw_invoice**](FundingApi.md#get_funding_draw_invoice) | **GET** /v1/funding/draws/{id}/invoice | A 15-minute signed link to a draw&#39;s uploaded supplier invoice, with the file&#39;s name, type and size. 404 when the draw has no uploaded file.
[**get_funding_invoice_advance_eligibility**](FundingApi.md#get_funding_invoice_advance_eligibility) | **GET** /v1/funding/invoice-advance-eligibility | What your Crossly Funding line could advance against your open wholesale invoices: per invoice its balance due, the advance at the rate (80%), what the line can cover now within its headroom (earliest due first), and why not (overdue, no line, line unavailable, over headroom). Eligibility only: an advance cannot be drawn against an invoice yet. X-Storefront-Id narrows to one store.
[**get_funding_line**](FundingApi.md#get_funding_line) | **GET** /v1/funding/line | Your line: limit, available, outstanding (principal + interest), APR, interest accrued since the last posting, the payoff figure, next due date, anything overdue, the per-draw schedule and your auto-repay share.
[**get_funding_offer**](FundingApi.md#get_funding_offer) | **GET** /v1/funding/offer | Your pre-qualified Crossly Funding limit and the eligibility checklist: each rule, whether you pass it, and what to do if not. Works with or without a line.
[**get_funding_pool**](FundingApi.md#get_funding_pool) | **GET** /v1/funding/pool | The Crossly Funding pool: live or not and why (no token yet, no pool, no price, no capacity), capacity, utilisation, the reserve, and the uses and suppliers it allows.
[**get_funding_pool_stake**](FundingApi.md#get_funding_pool_stake) | **GET** /v1/funding/pool/stake | Your position in the funding pool, the trailing APY reading (never a promise), lockup, unstake queue, history and the risk disclosure.
[**get_funding_spendable**](FundingApi.md#get_funding_spendable) | **GET** /v1/funding/spendable | What your restricted funding CBX can pay right now, in cents, for each Crossly use (shipping labels, Crossly fees, ads, Vault fees). 0 &#x3D; none, or your spend controls refuse that use.
[**get_funding_statement**](FundingApi.md#get_funding_statement) | **GET** /v1/funding/statements | A monthly statement (?month&#x3D;YYYY-MM, default the latest): opening balance, every draw, interest posting and payment, and the closing balance; plus the months available.
[**list_funding_approvals**](FundingApi.md#list_funding_approvals) | **GET** /v1/funding/approvals | Draws your spend controls hold for approval, with the approvals so far and how many are needed.
[**list_funding_draws**](FundingApi.md#list_funding_draws) | **GET** /v1/funding/draws | Every draw on your line: what it paid for (a supplier order, or a Crossly checkout), its APR, estimated fee and due date.
[**list_funding_receipts**](FundingApi.md#list_funding_receipts) | **GET** /v1/funding/receipts | Your funding payments to Crossly, newest first: the use, what it paid for, cents, status (pending, paid, failed) and the draw it was stamped against.
[**list_funding_repayments**](FundingApi.md#list_funding_repayments) | **GET** /v1/funding/repayments | Manual repayments (card / bank, or from your payout balance), newest first.
[**update_funding_autorepay**](FundingApi.md#update_funding_autorepay) | **PUT** /v1/funding/autorepay | Set the share of each Crossly payout applied to what you owe: a whole percent from 10 to 100 (default 20). Never more than you owe is taken.
[**update_funding_control**](FundingApi.md#update_funding_control) | **PUT** /v1/funding/controls | Change your funding spend controls. Enforced at every spend: wholesale checkout, labels, ads, Crossly and Vault fees.
[**update_funding_member**](FundingApi.md#update_funding_member) | **PUT** /v1/funding/members/{memberUserId} | Set a team member’s funding limit (per draw or per month).


# **create_funding_apply**
> CreateFundingApplyResponse create_funding_apply(create_funding_apply_request)

Apply for Crossly Funding. Decided at once on the checklist rules: approved opens your line (limit = 25% of 90 days of settled Crossly payouts), declined lists why, needs_review goes to a person.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import funding_api
from crossly.model.common.error import Error
from crossly.model.funding.create_funding_apply_request import CreateFundingApplyRequest
from crossly.model.funding.create_funding_apply_response import CreateFundingApplyResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = funding_api.FundingApi(api_client)
    create_funding_apply_request = CreateFundingApplyRequest(
        requested_cents=3.14,
        legal_name="legal_name_example",
        entity_type="other",
        years_operating=3.14,
        monthly_revenue_crossly_cents=3.14,
        monthly_revenue_other_cents=3.14,
        uses=[
            CreateFundingApplyRequestUsesItem("ads"),
        ],
        use_breakdown=[
            CreateFundingApplyRequestUseBreakdown(
                use="ads",
                cents=3.14,
            ),
        ],
        term_days=None,
        autorepay_pct=3.14,
        document_file_ids=[
            "document_file_ids_example",
        ],
        attest=True,
        accepted_terms_version="accepted_terms_version_example",
        intended_use="other",
        note="note_example",
    ) # CreateFundingApplyRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Apply for Crossly Funding. Decided at once on the checklist rules: approved opens your line (limit = 25% of 90 days of settled Crossly payouts), declined lists why, needs_review goes to a person.
        api_response = api_instance.create_funding_apply(create_funding_apply_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FundingApi->create_funding_apply: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_funding_apply_request** | **CreateFundingApplyRequest**|  |

### Return type

**CreateFundingApplyResponse**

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

# **create_funding_draw**
> CreateFundingDrawResponse create_funding_draw(create_funding_draw_request)

Draw on your line for a supplier order. Send the supplier, the invoice (an uploaded invoiceFileId from POST /v1/funding/invoice-files, a reference, or a URL) and the APR from the quote you accepted (acceptedAprBps); refused if your rate changed. The advance is held as in-platform Crossly balance, never cash. Idempotent on idempotencyKey.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import funding_api
from crossly.model.common.error import Error
from crossly.model.funding.create_funding_draw_response import CreateFundingDrawResponse
from crossly.model.funding.create_funding_draw_request import CreateFundingDrawRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = funding_api.FundingApi(api_client)
    create_funding_draw_request = CreateFundingDrawRequest(
        amount_cents=3.14,
        supplier_name="supplier_name_example",
        accepted_apr_bps=3.14,
        idempotency_key="idempotency_key_example",
        invoice_ref="invoice_ref_example",
        invoice_url="invoice_url_example",
        invoice_file_id="invoice_file_id_example",
    ) # CreateFundingDrawRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Draw on your line for a supplier order. Send the supplier, the invoice (an uploaded invoiceFileId from POST /v1/funding/invoice-files, a reference, or a URL) and the APR from the quote you accepted (acceptedAprBps); refused if your rate changed. The advance is held as in-platform Crossly balance, never cash. Idempotent on idempotencyKey.
        api_response = api_instance.create_funding_draw(create_funding_draw_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FundingApi->create_funding_draw: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_funding_draw_request** | **CreateFundingDrawRequest**|  |

### Return type

**CreateFundingDrawResponse**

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

# **create_funding_draw_approve**
> CreateFundingDrawRejectResponse create_funding_draw_approve(id)

Approve a held draw. The two-person rule needs two distinct approvers; the requester never approves their own.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import funding_api
from crossly.model.common.note_request import NoteRequest
from crossly.model.funding.create_funding_draw_reject_response import CreateFundingDrawRejectResponse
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
    api_instance = funding_api.FundingApi(api_client)
    id = "id_example" # str | 
    note_request = NoteRequest(
        note="note_example",
    ) # NoteRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Approve a held draw. The two-person rule needs two distinct approvers; the requester never approves their own.
        api_response = api_instance.create_funding_draw_approve(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FundingApi->create_funding_draw_approve: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Approve a held draw. The two-person rule needs two distinct approvers; the requester never approves their own.
        api_response = api_instance.create_funding_draw_approve(id, note_request=note_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FundingApi->create_funding_draw_approve: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **note_request** | **NoteRequest**|  | [optional]

### Return type

**CreateFundingDrawRejectResponse**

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

# **create_funding_draw_quote**
> CreateFundingDrawQuoteResponse create_funding_draw_quote(create_funding_draw_quote_request)

The disclosure for a draw of amountCents: APR, the simple-interest fee for the full term, the total and the due date, plus your available headroom. Nothing is drawn.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import funding_api
from crossly.model.common.error import Error
from crossly.model.funding.create_funding_draw_quote_request import CreateFundingDrawQuoteRequest
from crossly.model.funding.create_funding_draw_quote_response import CreateFundingDrawQuoteResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = funding_api.FundingApi(api_client)
    create_funding_draw_quote_request = CreateFundingDrawQuoteRequest(
        amount_cents=3.14,
    ) # CreateFundingDrawQuoteRequest | 

    # example passing only required values which don't have defaults set
    try:
        # The disclosure for a draw of amountCents: APR, the simple-interest fee for the full term, the total and the due date, plus your available headroom. Nothing is drawn.
        api_response = api_instance.create_funding_draw_quote(create_funding_draw_quote_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FundingApi->create_funding_draw_quote: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_funding_draw_quote_request** | **CreateFundingDrawQuoteRequest**|  |

### Return type

**CreateFundingDrawQuoteResponse**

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

# **create_funding_draw_reject**
> CreateFundingDrawRejectResponse create_funding_draw_reject(id)

Reject a held draw. Nothing was drawn, so nothing is owed.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import funding_api
from crossly.model.common.note_request import NoteRequest
from crossly.model.funding.create_funding_draw_reject_response import CreateFundingDrawRejectResponse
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
    api_instance = funding_api.FundingApi(api_client)
    id = "id_example" # str | 
    note_request = NoteRequest(
        note="note_example",
    ) # NoteRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Reject a held draw. Nothing was drawn, so nothing is owed.
        api_response = api_instance.create_funding_draw_reject(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FundingApi->create_funding_draw_reject: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Reject a held draw. Nothing was drawn, so nothing is owed.
        api_response = api_instance.create_funding_draw_reject(id, note_request=note_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FundingApi->create_funding_draw_reject: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **note_request** | **NoteRequest**|  | [optional]

### Return type

**CreateFundingDrawRejectResponse**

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

# **create_funding_draw_use**
> CreateFundingDrawUseResponse create_funding_draw_use(create_funding_draw_use_request)

Request a draw for an approved use. Refused by the spend controls, held for approval (stage requested — no debt until disbursed), or disbursed at once as restricted funding CBX. A DEBT with interest: show the disclosure first.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import funding_api
from crossly.model.funding.create_funding_draw_use_response import CreateFundingDrawUseResponse
from crossly.model.common.error import Error
from crossly.model.funding.create_funding_draw_use_request import CreateFundingDrawUseRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = funding_api.FundingApi(api_client)
    create_funding_draw_use_request = CreateFundingDrawUseRequest(
        cents=3.14,
        use="ads",
        accepted_apr_bps=3.14,
        idempotency_key="idempotency_key_example",
        counterparty_user_id="counterparty_user_id_example",
        for_member_user_id="for_member_user_id_example",
        note="note_example",
    ) # CreateFundingDrawUseRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Request a draw for an approved use. Refused by the spend controls, held for approval (stage requested — no debt until disbursed), or disbursed at once as restricted funding CBX. A DEBT with interest: show the disclosure first.
        api_response = api_instance.create_funding_draw_use(create_funding_draw_use_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FundingApi->create_funding_draw_use: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_funding_draw_use_request** | **CreateFundingDrawUseRequest**|  |

### Return type

**CreateFundingDrawUseResponse**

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

# **create_funding_invoice_file**
> CreateFundingInvoiceFileResponse create_funding_invoice_file(create_funding_invoice_file_request)

Sign an upload for a supplier invoice: a PDF or image (application/pdf, image/jpeg, image/png, image/webp, image/heic) of at most 15 MB. PUT the bytes to uploadUrl with the same Content-Type and exactly contentLength bytes, then draw with invoiceFileId = file.id. Stored privately; one draw per file.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import funding_api
from crossly.model.funding.create_funding_invoice_file_response import CreateFundingInvoiceFileResponse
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
    api_instance = funding_api.FundingApi(api_client)
    create_funding_invoice_file_request = CreateFundingInvoiceFileRequest(
        file_name="file_name_example",
        content_type="content_type_example",
        content_length=3.14,
    ) # CreateFundingInvoiceFileRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Sign an upload for a supplier invoice: a PDF or image (application/pdf, image/jpeg, image/png, image/webp, image/heic) of at most 15 MB. PUT the bytes to uploadUrl with the same Content-Type and exactly contentLength bytes, then draw with invoiceFileId = file.id. Stored privately; one draw per file.
        api_response = api_instance.create_funding_invoice_file(create_funding_invoice_file_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FundingApi->create_funding_invoice_file: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_funding_invoice_file_request** | **CreateFundingInvoiceFileRequest**|  |

### Return type

**CreateFundingInvoiceFileResponse**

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

# **create_funding_pay_crossly_fee**
> CreateFundingPayCrosslyFeeResponse create_funding_pay_crossly_fee(create_funding_pay_crossly_fee_request)

Pay an open invoice of your Crossly plan with restricted funding CBX (no card is charged; the invoice is marked paid). Idempotent per invoice.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import funding_api
from crossly.model.funding.create_funding_pay_crossly_fee_request import CreateFundingPayCrosslyFeeRequest
from crossly.model.funding.create_funding_pay_crossly_fee_response import CreateFundingPayCrosslyFeeResponse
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
    api_instance = funding_api.FundingApi(api_client)
    create_funding_pay_crossly_fee_request = CreateFundingPayCrosslyFeeRequest(
        invoice_id="invoice_id_example",
    ) # CreateFundingPayCrosslyFeeRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Pay an open invoice of your Crossly plan with restricted funding CBX (no card is charged; the invoice is marked paid). Idempotent per invoice.
        api_response = api_instance.create_funding_pay_crossly_fee(create_funding_pay_crossly_fee_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FundingApi->create_funding_pay_crossly_fee: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_funding_pay_crossly_fee_request** | **CreateFundingPayCrosslyFeeRequest**|  |

### Return type

**CreateFundingPayCrosslyFeeResponse**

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

# **create_funding_pay_shipping_label**
> CreateFundingPayShippingLabelResponse create_funding_pay_shipping_label(create_funding_pay_shipping_label_request)

Top up your shipping wallet with restricted funding CBX; labels you buy are then debited from it. Idempotent on idempotencyKey. Refused when the spend controls forbid shipping labels or it is over your approval threshold with no approved draw.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import funding_api
from crossly.model.common.error import Error
from crossly.model.funding.create_funding_pay_shipping_label_response import CreateFundingPayShippingLabelResponse
from crossly.model.funding.create_funding_pay_shipping_label_request import CreateFundingPayShippingLabelRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = funding_api.FundingApi(api_client)
    create_funding_pay_shipping_label_request = CreateFundingPayShippingLabelRequest(
        amount_cents=None,
        idempotency_key="idempotency_key_example",
    ) # CreateFundingPayShippingLabelRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Top up your shipping wallet with restricted funding CBX; labels you buy are then debited from it. Idempotent on idempotencyKey. Refused when the spend controls forbid shipping labels or it is over your approval threshold with no approved draw.
        api_response = api_instance.create_funding_pay_shipping_label(create_funding_pay_shipping_label_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FundingApi->create_funding_pay_shipping_label: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_funding_pay_shipping_label_request** | **CreateFundingPayShippingLabelRequest**|  |

### Return type

**CreateFundingPayShippingLabelResponse**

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

# **create_funding_pay_vault_fee**
> CreateFundingPayVaultFeeResponse create_funding_pay_vault_fee(create_funding_pay_vault_fee_request)

Ship a stored Vault unit home and pay its fee (shipping, storage owed, early withdrawal) with restricted funding CBX instead of your card.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import funding_api
from crossly.model.common.error import Error
from crossly.model.funding.create_funding_pay_vault_fee_response import CreateFundingPayVaultFeeResponse
from crossly.model.funding.create_funding_pay_vault_fee_request import CreateFundingPayVaultFeeRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = funding_api.FundingApi(api_client)
    create_funding_pay_vault_fee_request = CreateFundingPayVaultFeeRequest(
        vault_item_id="vault_item_id_example",
        speed="standard",
    ) # CreateFundingPayVaultFeeRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Ship a stored Vault unit home and pay its fee (shipping, storage owed, early withdrawal) with restricted funding CBX instead of your card.
        api_response = api_instance.create_funding_pay_vault_fee(create_funding_pay_vault_fee_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FundingApi->create_funding_pay_vault_fee: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_funding_pay_vault_fee_request** | **CreateFundingPayVaultFeeRequest**|  |

### Return type

**CreateFundingPayVaultFeeResponse**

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

# **create_funding_pool_stake**
> CreateFundingPoolStakeResponse create_funding_pool_stake(create_funding_pool_stake_request)

Stake earned CBX into the funding pool. Refused, with the reason, until the pool is live and staking is open.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import funding_api
from crossly.model.funding.create_funding_pool_stake_request import CreateFundingPoolStakeRequest
from crossly.model.common.error import Error
from crossly.model.funding.create_funding_pool_stake_response import CreateFundingPoolStakeResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = funding_api.FundingApi(api_client)
    create_funding_pool_stake_request = CreateFundingPoolStakeRequest(
        base_units="base_units_example",
        accepted_disclosure=True,
        idempotency_key="idempotency_key_example",
        lockup_days=None,
    ) # CreateFundingPoolStakeRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Stake earned CBX into the funding pool. Refused, with the reason, until the pool is live and staking is open.
        api_response = api_instance.create_funding_pool_stake(create_funding_pool_stake_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FundingApi->create_funding_pool_stake: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_funding_pool_stake_request** | **CreateFundingPoolStakeRequest**|  |

### Return type

**CreateFundingPoolStakeResponse**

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

# **create_funding_pool_unstake**
> FundingPoolResponse create_funding_pool_unstake(create_funding_pool_unstake_request)

Queue an unstake. Paid first-in first-out once your lockup has passed.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import funding_api
from crossly.model.common.funding_pool_response import FundingPoolResponse
from crossly.model.funding.create_funding_pool_unstake_request import CreateFundingPoolUnstakeRequest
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
    api_instance = funding_api.FundingApi(api_client)
    create_funding_pool_unstake_request = CreateFundingPoolUnstakeRequest(
        shares="shares_example",
        idempotency_key="idempotency_key_example",
    ) # CreateFundingPoolUnstakeRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Queue an unstake. Paid first-in first-out once your lockup has passed.
        api_response = api_instance.create_funding_pool_unstake(create_funding_pool_unstake_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FundingApi->create_funding_pool_unstake: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_funding_pool_unstake_request** | **CreateFundingPoolUnstakeRequest**|  |

### Return type

**FundingPoolResponse**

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

# **create_funding_pool_unstake_cancel**
> FundingPoolResponse create_funding_pool_unstake_cancel(id)

Cancel a queued unstake that has not been paid yet.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import funding_api
from crossly.model.common.funding_pool_response import FundingPoolResponse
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
    api_instance = funding_api.FundingApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Cancel a queued unstake that has not been paid yet.
        api_response = api_instance.create_funding_pool_unstake_cancel(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FundingApi->create_funding_pool_unstake_cancel: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**FundingPoolResponse**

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

# **create_funding_pool_waitlist**
> FundingPoolResponse create_funding_pool_waitlist()

Join the staker waitlist: told the moment staking into the funding pool opens.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import funding_api
from crossly.model.common.funding_pool_response import FundingPoolResponse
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
    api_instance = funding_api.FundingApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Join the staker waitlist: told the moment staking into the funding pool opens.
        api_response = api_instance.create_funding_pool_waitlist()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FundingApi->create_funding_pool_waitlist: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**FundingPoolResponse**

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

# **create_funding_repay**
> CreateFundingRepayResponse create_funding_repay(create_funding_repay_request)

Repay. source \"balance\" (default) takes it from your available Stripe payout balance and applies it at once. source \"card\" returns a PaymentIntent client secret to confirm with Stripe; source \"checkout\" returns checkoutUrl, a hosted Stripe Checkout page the seller pays on (no Stripe SDK needed). source \"cbx\" pays early from your EARNED CBX at the obligation rate (granted and funding CBX never repay a line) and applies at once. Card and checkout apply when the payment succeeds. Never more than you owe; idempotent on idempotencyKey.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import funding_api
from crossly.model.common.error import Error
from crossly.model.funding.create_funding_repay_response import CreateFundingRepayResponse
from crossly.model.funding.create_funding_repay_request import CreateFundingRepayRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = funding_api.FundingApi(api_client)
    create_funding_repay_request = CreateFundingRepayRequest(
        amount_cents=3.14,
        idempotency_key="idempotency_key_example",
        source="card",
    ) # CreateFundingRepayRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Repay. source \"balance\" (default) takes it from your available Stripe payout balance and applies it at once. source \"card\" returns a PaymentIntent client secret to confirm with Stripe; source \"checkout\" returns checkoutUrl, a hosted Stripe Checkout page the seller pays on (no Stripe SDK needed). source \"cbx\" pays early from your EARNED CBX at the obligation rate (granted and funding CBX never repay a line) and applies at once. Card and checkout apply when the payment succeeds. Never more than you owe; idempotent on idempotencyKey.
        api_response = api_instance.create_funding_repay(create_funding_repay_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FundingApi->create_funding_repay: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_funding_repay_request** | **CreateFundingRepayRequest**|  |

### Return type

**CreateFundingRepayResponse**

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

# **create_funding_waitlist**
> CreateFundingWaitlistResponse create_funding_waitlist()

Ask to be told when Crossly Funding opens (while the funding pool holds no capital). Idempotent: one entry per seller, the first ask keeps its place; requestedAmountCents (optional) is the amount you have in mind, never a limit. You are notified once, the first time the pool can lend.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import funding_api
from crossly.model.common.error import Error
from crossly.model.funding.create_funding_waitlist_response import CreateFundingWaitlistResponse
from crossly.model.funding.create_funding_waitlist_request import CreateFundingWaitlistRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = funding_api.FundingApi(api_client)
    create_funding_waitlist_request = CreateFundingWaitlistRequest(
        requested_amount_cents=3.14,
    ) # CreateFundingWaitlistRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Ask to be told when Crossly Funding opens (while the funding pool holds no capital). Idempotent: one entry per seller, the first ask keeps its place; requestedAmountCents (optional) is the amount you have in mind, never a limit. You are notified once, the first time the pool can lend.
        api_response = api_instance.create_funding_waitlist(create_funding_waitlist_request=create_funding_waitlist_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FundingApi->create_funding_waitlist: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_funding_waitlist_request** | **CreateFundingWaitlistRequest**|  | [optional]

### Return type

**CreateFundingWaitlistResponse**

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

# **delete_funding_member**
> DeleteFundingMemberResponse delete_funding_member(member_user_id)

Remove a team member’s funding limit: they can no longer draw.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import funding_api
from crossly.model.funding.delete_funding_member_response import DeleteFundingMemberResponse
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
    api_instance = funding_api.FundingApi(api_client)
    member_user_id = "memberUserId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Remove a team member’s funding limit: they can no longer draw.
        api_response = api_instance.delete_funding_member(member_user_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FundingApi->delete_funding_member: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **member_user_id** | **str**|  |

### Return type

**DeleteFundingMemberResponse**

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

# **get_funding_control**
> GetFundingControlResponse get_funding_control()

Your funding spend controls: approved uses, supplier allow/block lists, the approval threshold, the two-person rule and each team member’s funding limit.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import funding_api
from crossly.model.funding.get_funding_control_response import GetFundingControlResponse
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
    api_instance = funding_api.FundingApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your funding spend controls: approved uses, supplier allow/block lists, the approval threshold, the two-person rule and each team member’s funding limit.
        api_response = api_instance.get_funding_control()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FundingApi->get_funding_control: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetFundingControlResponse**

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

# **get_funding_draw**
> GetFundingDrawResponse get_funding_draw(id)

One draw: amount, use, supplier, stage and its timeline (requested → approved → disbursed → spent → repaid).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import funding_api
from crossly.model.common.error import Error
from crossly.model.funding.get_funding_draw_response import GetFundingDrawResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = funding_api.FundingApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # One draw: amount, use, supplier, stage and its timeline (requested → approved → disbursed → spent → repaid).
        api_response = api_instance.get_funding_draw(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FundingApi->get_funding_draw: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetFundingDrawResponse**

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

# **get_funding_draw_invoice**
> GetFundingDrawInvoiceResponse get_funding_draw_invoice(id)

A 15-minute signed link to a draw's uploaded supplier invoice, with the file's name, type and size. 404 when the draw has no uploaded file.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import funding_api
from crossly.model.common.error import Error
from crossly.model.funding.get_funding_draw_invoice_response import GetFundingDrawInvoiceResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = funding_api.FundingApi(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # A 15-minute signed link to a draw's uploaded supplier invoice, with the file's name, type and size. 404 when the draw has no uploaded file.
        api_response = api_instance.get_funding_draw_invoice(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FundingApi->get_funding_draw_invoice: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetFundingDrawInvoiceResponse**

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

# **get_funding_invoice_advance_eligibility**
> GetFundingInvoiceAdvanceEligibilityResponse get_funding_invoice_advance_eligibility()

What your Crossly Funding line could advance against your open wholesale invoices: per invoice its balance due, the advance at the rate (80%), what the line can cover now within its headroom (earliest due first), and why not (overdue, no line, line unavailable, over headroom). Eligibility only: an advance cannot be drawn against an invoice yet. X-Storefront-Id narrows to one store.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import funding_api
from crossly.model.funding.get_funding_invoice_advance_eligibility_response import GetFundingInvoiceAdvanceEligibilityResponse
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
    api_instance = funding_api.FundingApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # What your Crossly Funding line could advance against your open wholesale invoices: per invoice its balance due, the advance at the rate (80%), what the line can cover now within its headroom (earliest due first), and why not (overdue, no line, line unavailable, over headroom). Eligibility only: an advance cannot be drawn against an invoice yet. X-Storefront-Id narrows to one store.
        api_response = api_instance.get_funding_invoice_advance_eligibility()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FundingApi->get_funding_invoice_advance_eligibility: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetFundingInvoiceAdvanceEligibilityResponse**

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

# **get_funding_line**
> GetFundingLineResponse get_funding_line()

Your line: limit, available, outstanding (principal + interest), APR, interest accrued since the last posting, the payoff figure, next due date, anything overdue, the per-draw schedule and your auto-repay share.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import funding_api
from crossly.model.common.error import Error
from crossly.model.funding.get_funding_line_response import GetFundingLineResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = funding_api.FundingApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your line: limit, available, outstanding (principal + interest), APR, interest accrued since the last posting, the payoff figure, next due date, anything overdue, the per-draw schedule and your auto-repay share.
        api_response = api_instance.get_funding_line()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FundingApi->get_funding_line: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetFundingLineResponse**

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

# **get_funding_offer**
> GetFundingOfferResponse get_funding_offer()

Your pre-qualified Crossly Funding limit and the eligibility checklist: each rule, whether you pass it, and what to do if not. Works with or without a line.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import funding_api
from crossly.model.funding.get_funding_offer_response import GetFundingOfferResponse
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
    api_instance = funding_api.FundingApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your pre-qualified Crossly Funding limit and the eligibility checklist: each rule, whether you pass it, and what to do if not. Works with or without a line.
        api_response = api_instance.get_funding_offer()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FundingApi->get_funding_offer: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetFundingOfferResponse**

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

# **get_funding_pool**
> GetFundingPoolResponse get_funding_pool()

The Crossly Funding pool: live or not and why (no token yet, no pool, no price, no capacity), capacity, utilisation, the reserve, and the uses and suppliers it allows.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import funding_api
from crossly.model.common.error import Error
from crossly.model.funding.get_funding_pool_response import GetFundingPoolResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = funding_api.FundingApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # The Crossly Funding pool: live or not and why (no token yet, no pool, no price, no capacity), capacity, utilisation, the reserve, and the uses and suppliers it allows.
        api_response = api_instance.get_funding_pool()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FundingApi->get_funding_pool: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetFundingPoolResponse**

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

# **get_funding_pool_stake**
> FundingPoolResponse get_funding_pool_stake()

Your position in the funding pool, the trailing APY reading (never a promise), lockup, unstake queue, history and the risk disclosure.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import funding_api
from crossly.model.common.funding_pool_response import FundingPoolResponse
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
    api_instance = funding_api.FundingApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your position in the funding pool, the trailing APY reading (never a promise), lockup, unstake queue, history and the risk disclosure.
        api_response = api_instance.get_funding_pool_stake()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FundingApi->get_funding_pool_stake: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**FundingPoolResponse**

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

# **get_funding_spendable**
> GetFundingSpendableResponse get_funding_spendable()

What your restricted funding CBX can pay right now, in cents, for each Crossly use (shipping labels, Crossly fees, ads, Vault fees). 0 = none, or your spend controls refuse that use.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import funding_api
from crossly.model.common.error import Error
from crossly.model.funding.get_funding_spendable_response import GetFundingSpendableResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = funding_api.FundingApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # What your restricted funding CBX can pay right now, in cents, for each Crossly use (shipping labels, Crossly fees, ads, Vault fees). 0 = none, or your spend controls refuse that use.
        api_response = api_instance.get_funding_spendable()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FundingApi->get_funding_spendable: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetFundingSpendableResponse**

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

# **get_funding_statement**
> GetFundingStatementResponse get_funding_statement()

A monthly statement (?month=YYYY-MM, default the latest): opening balance, every draw, interest posting and payment, and the closing balance; plus the months available.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import funding_api
from crossly.model.common.error import Error
from crossly.model.funding.get_funding_statement_response import GetFundingStatementResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = funding_api.FundingApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # A monthly statement (?month=YYYY-MM, default the latest): opening balance, every draw, interest posting and payment, and the closing balance; plus the months available.
        api_response = api_instance.get_funding_statement()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FundingApi->get_funding_statement: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetFundingStatementResponse**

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

# **list_funding_approvals**
> ListFundingApprovalsResponse list_funding_approvals()

Draws your spend controls hold for approval, with the approvals so far and how many are needed.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import funding_api
from crossly.model.common.error import Error
from crossly.model.funding.list_funding_approvals_response import ListFundingApprovalsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = funding_api.FundingApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Draws your spend controls hold for approval, with the approvals so far and how many are needed.
        api_response = api_instance.list_funding_approvals()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FundingApi->list_funding_approvals: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListFundingApprovalsResponse**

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

# **list_funding_draws**
> ListFundingDrawsResponse list_funding_draws()

Every draw on your line: what it paid for (a supplier order, or a Crossly checkout), its APR, estimated fee and due date.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import funding_api
from crossly.model.funding.list_funding_draws_response import ListFundingDrawsResponse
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
    api_instance = funding_api.FundingApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Every draw on your line: what it paid for (a supplier order, or a Crossly checkout), its APR, estimated fee and due date.
        api_response = api_instance.list_funding_draws()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FundingApi->list_funding_draws: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListFundingDrawsResponse**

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

# **list_funding_receipts**
> ListFundingReceiptsResponse list_funding_receipts()

Your funding payments to Crossly, newest first: the use, what it paid for, cents, status (pending, paid, failed) and the draw it was stamped against.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import funding_api
from crossly.model.funding.list_funding_receipts_response import ListFundingReceiptsResponse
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
    api_instance = funding_api.FundingApi(api_client)
    limit = 3.14 # float |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Your funding payments to Crossly, newest first: the use, what it paid for, cents, status (pending, paid, failed) and the draw it was stamped against.
        api_response = api_instance.list_funding_receipts(limit=limit)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FundingApi->list_funding_receipts: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **limit** | **float**|  | [optional]

### Return type

**ListFundingReceiptsResponse**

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

# **list_funding_repayments**
> ListFundingRepaymentsResponse list_funding_repayments()

Manual repayments (card / bank, or from your payout balance), newest first.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import funding_api
from crossly.model.funding.list_funding_repayments_response import ListFundingRepaymentsResponse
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
    api_instance = funding_api.FundingApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Manual repayments (card / bank, or from your payout balance), newest first.
        api_response = api_instance.list_funding_repayments()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FundingApi->list_funding_repayments: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListFundingRepaymentsResponse**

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

# **update_funding_autorepay**
> UpdateFundingAutorepayResponse update_funding_autorepay(update_funding_autorepay_request)

Set the share of each Crossly payout applied to what you owe: a whole percent from 10 to 100 (default 20). Never more than you owe is taken.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import funding_api
from crossly.model.funding.update_funding_autorepay_request import UpdateFundingAutorepayRequest
from crossly.model.common.error import Error
from crossly.model.funding.update_funding_autorepay_response import UpdateFundingAutorepayResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = funding_api.FundingApi(api_client)
    update_funding_autorepay_request = UpdateFundingAutorepayRequest(
        pct=3.14,
    ) # UpdateFundingAutorepayRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Set the share of each Crossly payout applied to what you owe: a whole percent from 10 to 100 (default 20). Never more than you owe is taken.
        api_response = api_instance.update_funding_autorepay(update_funding_autorepay_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FundingApi->update_funding_autorepay: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_funding_autorepay_request** | **UpdateFundingAutorepayRequest**|  |

### Return type

**UpdateFundingAutorepayResponse**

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

# **update_funding_control**
> UpdateFundingControlResponse update_funding_control(update_funding_control_request)

Change your funding spend controls. Enforced at every spend: wholesale checkout, labels, ads, Crossly and Vault fees.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import funding_api
from crossly.model.funding.update_funding_control_request import UpdateFundingControlRequest
from crossly.model.common.error import Error
from crossly.model.funding.update_funding_control_response import UpdateFundingControlResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = funding_api.FundingApi(api_client)
    update_funding_control_request = UpdateFundingControlRequest(
        allowed_uses=[
            UpdateFundingControlRequestAllowedUsesItem("ads"),
        ],
        allowed_counterparty_ids=[
            "allowed_counterparty_ids_example",
        ],
        blocked_counterparty_ids=[
            "blocked_counterparty_ids_example",
        ],
        approval_threshold_cents=3.14,
        two_person_rule=True,
    ) # UpdateFundingControlRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Change your funding spend controls. Enforced at every spend: wholesale checkout, labels, ads, Crossly and Vault fees.
        api_response = api_instance.update_funding_control(update_funding_control_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FundingApi->update_funding_control: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_funding_control_request** | **UpdateFundingControlRequest**|  |

### Return type

**UpdateFundingControlResponse**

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

# **update_funding_member**
> UpdateFundingMemberResponse update_funding_member(member_user_id, update_funding_member_request)

Set a team member’s funding limit (per draw or per month).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import funding_api
from crossly.model.common.error import Error
from crossly.model.funding.update_funding_member_response import UpdateFundingMemberResponse
from crossly.model.funding.update_funding_member_request import UpdateFundingMemberRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = funding_api.FundingApi(api_client)
    member_user_id = "memberUserId_example" # str | 
    update_funding_member_request = UpdateFundingMemberRequest(
        limit_cents=3.14,
        period="month",
    ) # UpdateFundingMemberRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Set a team member’s funding limit (per draw or per month).
        api_response = api_instance.update_funding_member(member_user_id, update_funding_member_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling FundingApi->update_funding_member: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **member_user_id** | **str**|  |
 **update_funding_member_request** | **UpdateFundingMemberRequest**|  |

### Return type

**UpdateFundingMemberResponse**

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

