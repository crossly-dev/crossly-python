
# flake8: noqa

# Import all APIs into this package.
# If you have many APIs here with many many models used in each API this may
# raise a `RecursionError`.
# In order to avoid this, import only the API that you directly need like:
#
#   from .api.ai_api import AIApi
#
# or import this package, but before doing it, use:
#
#   import sys
#   sys.setrecursionlimit(n)

# Import APIs into API package:
from crossly.api.ai_api import AIApi
from crossly.api.account_api import AccountApi
from crossly.api.accounts_api import AccountsApi
from crossly.api.activity_api import ActivityApi
from crossly.api.ads_api import AdsApi
from crossly.api.analytics_api import AnalyticsApi
from crossly.api.app_managed_listings_api import AppManagedListingsApi
from crossly.api.apps_api import AppsApi
from crossly.api.automation_api import AutomationApi
from crossly.api.billing_api import BillingApi
from crossly.api.books_api import BooksApi
from crossly.api.brand_drops_api import BrandDropsApi
from crossly.api.branding_api import BrandingApi
from crossly.api.breaks_api import BreaksApi
from crossly.api.bulk_batches_api import BulkBatchesApi
from crossly.api.buyer_api import BuyerApi
from crossly.api.cbx_api import CBXApi
from crossly.api.cosm_api import COSMApi
from crossly.api.catalog_api import CatalogApi
from crossly.api.channel_inventory_api import ChannelInventoryApi
from crossly.api.comp_watchlists_api import CompWatchlistsApi
from crossly.api.connections_api import ConnectionsApi
from crossly.api.conversations_api import ConversationsApi
from crossly.api.creator_api import CreatorApi
from crossly.api.creator_rewards_api import CreatorRewardsApi
from crossly.api.creator_studio_api import CreatorStudioApi
from crossly.api.crossly_wallet_api import CrosslyWalletApi
from crossly.api.custom_data_api import CustomDataApi
from crossly.api.customers_api import CustomersApi
from crossly.api.dao_api import DAOApi
from crossly.api.developer_apps_api import DeveloperAppsApi
from crossly.api.discounts_api import DiscountsApi
from crossly.api.drops_api import DropsApi
from crossly.api.embeds_api import EmbedsApi
from crossly.api.field_rules_api import FieldRulesApi
from crossly.api.funding_api import FundingApi
from crossly.api.grading_api import GradingApi
from crossly.api.group_buys_api import GroupBuysApi
from crossly.api.hub_api import HubApi
from crossly.api.imports_api import ImportsApi
from crossly.api.inbox_api import InboxApi
from crossly.api.integrations_api import IntegrationsApi
from crossly.api.inventory_api import InventoryApi
from crossly.api.listings_api import ListingsApi
from crossly.api.lookbooks_api import LookbooksApi
from crossly.api.magic_api import MagicApi
from crossly.api.marketing_api import MarketingApi
from crossly.api.mobile_api import MobileApi
from crossly.api.nft_market_api import NFTMarketApi
from crossly.api.neighbourhoods_api import NeighbourhoodsApi
from crossly.api.network_api import NetworkApi
from crossly.api.offers_api import OffersApi
from crossly.api.orders_api import OrdersApi
from crossly.api.pat_api import PATApi
from crossly.api.partner_api import PartnerApi
from crossly.api.payout_api import PayoutApi
from crossly.api.policy_presets_api import PolicyPresetsApi
from crossly.api.price_history_api import PriceHistoryApi
from crossly.api.price_rules_api import PriceRulesApi
from crossly.api.product_feeds_api import ProductFeedsApi
from crossly.api.product_sets_api import ProductSetsApi
from crossly.api.production_api import ProductionApi
from crossly.api.profile_api import ProfileApi
from crossly.api.reference_api import ReferenceApi
from crossly.api.restock_prompts_api import RestockPromptsApi
from crossly.api.returns_api import ReturnsApi
from crossly.api.sales_api import SalesApi
from crossly.api.sandbox_api import SandboxApi
from crossly.api.saved_views_api import SavedViewsApi
from crossly.api.scan_api import ScanApi
from crossly.api.search_api import SearchApi
from crossly.api.seller_profiles_api import SellerProfilesApi
from crossly.api.share_images_api import ShareImagesApi
from crossly.api.sku_presets_api import SkuPresetsApi
from crossly.api.source_sync_api import SourceSyncApi
from crossly.api.sourcing_api import SourcingApi
from crossly.api.stalls_api import StallsApi
from crossly.api.store_settings_api import StoreSettingsApi
from crossly.api.storefront_api import StorefrontApi
from crossly.api.storefronts_api import StorefrontsApi
from crossly.api.tcg_api import TCGApi
from crossly.api.tcg_creators_api import TCGCreatorsApi
from crossly.api.tax_api import TaxApi
from crossly.api.taxonomy_api import TaxonomyApi
from crossly.api.team_api import TeamApi
from crossly.api.templates_api import TemplatesApi
from crossly.api.toolbox_api import ToolboxApi
from crossly.api.trade_block_api import TradeBlockApi
from crossly.api.vault_markets_api import VaultMarketsApi
from crossly.api.wallet_api import WalletApi
from crossly.api.web3_api import Web3Api
from crossly.api.webhooks_api import WebhooksApi
from crossly.api.wholesale_api import WholesaleApi
from crossly.api.workflows_api import WorkflowsApi
from crossly.api.world_api import WorldApi
from crossly.api.worlds_api import WorldsApi
from crossly.api.worlds_http_api import WorldsHttpApi
from crossly.api.worlds_ads_api import WorldsAdsApi
from crossly.api.worlds_badges_api import WorldsBadgesApi
from crossly.api.worlds_data_api import WorldsDataApi
from crossly.api.worlds_engagement_api import WorldsEngagementApi
from crossly.api.worlds_gallery_api import WorldsGalleryApi
from crossly.api.worlds_money_api import WorldsMoneyApi
from crossly.api.worlds_packages_api import WorldsPackagesApi
from crossly.api.worlds_rewards_api import WorldsRewardsApi
from crossly.api.worlds_studio_api import WorldsStudioApi
from crossly.api.worlds_team_api import WorldsTeamApi
from crossly.api.default_api import DefaultApi
