# crossly.Web3Api

All URIs are relative to *https://crossly.net/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_web3_alert**](Web3Api.md#create_web3_alert) | **POST** /v1/web3/alerts | Set a price alert on a token, or on a whole collection without tokenId: you are notified when one is listed at or below &#x60;price&#x60; (the chain&#39;s native coin). Setting it again moves the price.
[**create_web3_auction**](Web3Api.md#create_web3_auction) | **POST** /v1/web3/auctions | Start an English auction on a token in your linked wallet: &#x60;reserve&#x60; is the opening bid in the chain&#39;s native coin, &#x60;hours&#x60; its length (1–720). Bids must rise 5%; a late bid extends the end by 10 minutes.
[**create_web3_auction_cancel**](Web3Api.md#create_web3_auction_cancel) | **POST** /v1/web3/auctions/{id}/cancel | Call off your auction while it has no bids.
[**create_web3_creator_claim**](Web3Api.md#create_web3_creator_claim) | **POST** /v1/web3/creator/claims | Claim an EVM collection as its creator: its owner() must be one of your verified wallets. Returns &#x60;{ chain, contract }&#x60;.
[**create_web3_crosslist**](Web3Api.md#create_web3_crosslist) | **POST** /v1/web3/crosslist | Submit signed Seaport listings for several marketplaces at once (crossly, opensea); results per marketplace.
[**create_web3_drop_remind**](Web3Api.md#create_web3_drop_remind) | **POST** /v1/web3/drops/{id}/remind | Turn the 15-minute reminder for a drop on, or off if it already is. Returns &#x60;{ remindMe }&#x60;.
[**create_web3_favorite**](Web3Api.md#create_web3_favorite) | **POST** /v1/web3/favorites | Favourite an NFT, or unfavourite it if it already is. Returns &#x60;{ favorited }&#x60;.
[**create_web3_launch**](Web3Api.md#create_web3_launch) | **POST** /v1/web3/launches | Draft a launchpad collection: name, symbol, supply, mint price (wei of the chain’s native currency), schedule, optional holder phase and royalty. Crossly takes 5% of each mint inside the contract.
[**create_web3_launch_airdrop**](Web3Api.md#create_web3_launch_airdrop) | **POST** /v1/web3/launches/{id}/airdrop | Plan an airdrop (one free NFT each, up to 500) to &#x60;addresses&#x60; and/or the holders of &#x60;holdersOf&#x60;. Returns the transactions for the owner wallet; no payment moves.
[**create_web3_launch_art**](Web3Api.md#create_web3_launch_art) | **POST** /v1/web3/launches/{id}/art | Append per-token art (image URL, name, traits), up to the supply, before the reveal. Returns &#x60;{ count }&#x60;.
[**create_web3_launch_confirm_deploy**](Web3Api.md#create_web3_launch_confirm_deploy) | **POST** /v1/web3/launches/{id}/confirm-deploy | Confirm a sent deploy transaction: the contract must be the Crossly launch contract with this draft’s settings; it then goes live.
[**create_web3_launch_follow_creator**](Web3Api.md#create_web3_launch_follow_creator) | **POST** /v1/web3/launches/{id}/follow-creator | Follow the creator of a launch: their launches are announced to you, and again when each opens. Returns &#x60;{ following }&#x60;.
[**create_web3_launch_reveal**](Web3Api.md#create_web3_launch_reveal) | **POST** /v1/web3/launches/{id}/reveal | Reveal the art: one random offset maps every token to its asset for good. Returns &#x60;{ revealedAt }&#x60;.
[**create_web3_order**](Web3Api.md#create_web3_order) | **POST** /v1/web3/orders | Place a signed Seaport 1.6 order (listing, offer or collection offer) in the Crossly book.
[**create_web3_order_cancel**](Web3Api.md#create_web3_order_cancel) | **POST** /v1/web3/orders/{chain}/{hash}/cancel | Take one of your orders out of the Crossly book.
[**create_web3_order_fulfillment_batch**](Web3Api.md#create_web3_order_fulfillment_batch) | **POST** /v1/web3/orders/fulfillment-batch | Fulfilments for sweeping several listings in one Seaport transaction; unfillable ones are skipped with a reason.
[**create_web3_phygital**](Web3Api.md#create_web3_phygital) | **POST** /v1/web3/phygitals | Make an NFT you hold redeemable for one of your physical inventory items.
[**create_web3_phygital_redeem**](Web3Api.md#create_web3_phygital_redeem) | **POST** /v1/web3/phygitals/{id}/redeem | Redeem a phygital you hold (checked on-chain) for its physical item, with a shipping address. Once per phygital.
[**create_web3_phygital_redemption_ship**](Web3Api.md#create_web3_phygital_redemption_ship) | **POST** /v1/web3/phygitals/redemptions/{id}/ship | Mark a redemption shipped with its carrier and tracking number; the redeemer is notified.
[**create_web3_rarible_draft**](Web3Api.md#create_web3_rarible_draft) | **POST** /v1/web3/rarible/draft | Draft a Rarible V2 listing for an NFT in your linked wallet: the EIP-712 order to sign and whether Rarible&#39;s transfer proxy is approved.
[**create_web3_rarible_listing**](Web3Api.md#create_web3_rarible_listing) | **POST** /v1/web3/rarible/listings | Submit a signed Rarible V2 listing: the signature is verified, then the order is posted to Rarible and recorded.
[**create_web3_solana_list_tx**](Web3Api.md#create_web3_solana_list_tx) | **POST** /v1/web3/solana/{marketplace}/list-tx | Build an unsigned listing transaction on the Crossly book, Tensor or Magic Eden for a Solana NFT in your linked wallet.
[**create_web3_solana_listing**](Web3Api.md#create_web3_solana_listing) | **POST** /v1/web3/solana/{marketplace}/listings | Record a Crossly-book, Tensor or Magic Eden listing your wallet sent (read back from the chain first).
[**create_web3_solana_offer**](Web3Api.md#create_web3_solana_offer) | **POST** /v1/web3/solana/offers | Record a sent bid; it is recorded only once its trade state exists on chain.
[**create_web3_solana_offer_accept_tx**](Web3Api.md#create_web3_solana_offer_accept_tx) | **POST** /v1/web3/solana/offers/{hash}/accept-tx | Build the sale into a bid from your linked wallet that holds the NFT (sell + execute_sale, one transaction).
[**create_web3_solana_offer_cancel_tx**](Web3Api.md#create_web3_solana_offer_cancel_tx) | **POST** /v1/web3/solana/offers/{hash}/cancel-tx | Build the cancel of your bid: the SOL your other bids do not need comes back.
[**create_web3_solana_offer_confirm**](Web3Api.md#create_web3_solana_offer_confirm) | **POST** /v1/web3/solana/offers/{hash}/confirm | Apply a sent accept or cancel once the chain shows the bid closed.
[**create_web3_solana_offer_tx**](Web3Api.md#create_web3_solana_offer_tx) | **POST** /v1/web3/solana/offers/tx | Build a bid on a Solana NFT on Crossly&#39;s book for your linked wallet to sign; the SOL goes into your Auction House escrow.
[**create_web3_solana_order_buy_tx**](Web3Api.md#create_web3_solana_order_buy_tx) | **POST** /v1/web3/solana/orders/{hash}/buy-tx | Build the unsigned transaction that buys a Solana listing (price capped at the listed price).
[**create_web3_solana_order_confirm**](Web3Api.md#create_web3_solana_order_confirm) | **POST** /v1/web3/solana/orders/{hash}/confirm | Apply a sent Solana buy or delist to the book (the transaction is read back from the chain).
[**create_web3_solana_order_delist_tx**](Web3Api.md#create_web3_solana_order_delist_tx) | **POST** /v1/web3/solana/orders/{hash}/delist-tx | Build the unsigned transaction that takes your Solana listing down.
[**create_web3_solana_tensor_bid_accept_tx**](Web3Api.md#create_web3_solana_tensor_bid_accept_tx) | **POST** /v1/web3/solana/tensor-bids/accept-tx | Build the transaction that sells your NFT into a Tensor bid, never below &#x60;minLamports&#x60;.
[**create_web3_solana_tensor_bid_cancel_tx**](Web3Api.md#create_web3_solana_tensor_bid_cancel_tx) | **POST** /v1/web3/solana/tensor-bids/cancel-tx | Build the transaction that cancels your Tensor bid.
[**create_web3_solana_tensor_bid_confirm**](Web3Api.md#create_web3_solana_tensor_bid_confirm) | **POST** /v1/web3/solana/tensor-bids/confirm | After your wallet’s Tensor transaction confirms: &#x60;action&#x60; place, cancel or accept, with its &#x60;signature&#x60; and the &#x60;wallet&#x60; that signed. Checked on chain, then recorded in your Activity. Accept needs listings:write; place and cancel need buyer:offers:write.
[**create_web3_solana_tensor_bid_place_tx**](Web3Api.md#create_web3_solana_tensor_bid_place_tx) | **POST** /v1/web3/solana/tensor-bids/place-tx | Build a Tensor collection bid (or trait bid with &#x60;trait&#x60;) for your Solana wallet to sign. Price in lamports.
[**create_web3_staking_stake**](Web3Api.md#create_web3_staking_stake) | **POST** /v1/web3/staking/stake | Lock earned CBX (&#x60;baseUnits&#x60;, a string) into the best tier it reaches. 409 while a stake or unstake is in progress.
[**create_web3_staking_unstake**](Web3Api.md#create_web3_staking_unstake) | **POST** /v1/web3/staking/unstake | Start unstaking: the earn boost stops now, the tokens release when the tier’s cooldown ends. Returns &#x60;{ unlocksAt, cooldownDays }&#x60;.
[**create_web3_store_wallet**](Web3Api.md#create_web3_store_wallet) | **POST** /v1/web3/store-wallets | Link one of your verified wallets to the store so it sells NFTs from it and is paid into it.
[**create_web3_store_wallet_challenge**](Web3Api.md#create_web3_store_wallet_challenge) | **POST** /v1/web3/store-wallets/challenge | Start adding a selling wallet to the store: the message the wallet signs.
[**create_web3_store_wallet_import**](Web3Api.md#create_web3_store_wallet_import) | **POST** /v1/web3/store-wallets/{walletId}/import | Add picked NFTs (&#x60;tokens: [{ chain, contract, tokenId }]&#x60;) from a store wallet to inventory.
[**create_web3_store_wallet_sync**](Web3Api.md#create_web3_store_wallet_sync) | **POST** /v1/web3/store-wallets/{walletId}/sync | Sync a store wallet: refresh its NFTs in inventory; new ones are added when the store&#39;s link auto-imports.
[**create_web3_store_wallet_verify**](Web3Api.md#create_web3_store_wallet_verify) | **POST** /v1/web3/store-wallets/verify | Finish adding a selling wallet: verify its signature and link it to the store.
[**create_web3_token_refresh**](Web3Api.md#create_web3_token_refresh) | **POST** /v1/web3/tokens/{chain}/{contract}/{tokenId}/refresh | Re-read a token&#39;s metadata from the chain&#39;s provider (name, traits, image — a new image is copied to Crossly&#39;s CDN). Once per token per 10 minutes.
[**create_web3_transaction**](Web3Api.md#create_web3_transaction) | **POST** /v1/web3/transactions | Apply a Seaport transaction&#39;s fills and cancels to the Crossly book (read from the receipt).
[**create_web3_wallet_challenge**](Web3Api.md#create_web3_wallet_challenge) | **POST** /v1/web3/wallets/challenge | Start linking a wallet: returns the message the wallet must sign.
[**create_web3_wallet_import**](Web3Api.md#create_web3_wallet_import) | **POST** /v1/web3/wallets/{id}/import | Add picked NFTs (&#x60;tokens&#x60;: chain, contract, tokenId; up to 200) from a linked wallet to inventory. Tokens the wallet does not hold are counted in &#x60;notInWallet&#x60;, never added.
[**create_web3_wallet_sync**](Web3Api.md#create_web3_wallet_sync) | **POST** /v1/web3/wallets/{id}/sync | Import a linked wallet&#39;s NFTs into inventory; archives ones that have left the wallet.
[**create_web3_wallet_verify**](Web3Api.md#create_web3_wallet_verify) | **POST** /v1/web3/wallets/verify | Finish linking a wallet with its signature over the challenge message.
[**delete_web3_alert**](Web3Api.md#delete_web3_alert) | **DELETE** /v1/web3/alerts/{id} | Delete a price alert.
[**delete_web3_holder_perk**](Web3Api.md#delete_web3_holder_perk) | **DELETE** /v1/web3/holder-perks/{id} | DEPRECATED: use /api/v1/discounts/holders/:id. Remove a Collection holders deal. Returns &#x60;{ ok }&#x60;.
[**delete_web3_launch**](Web3Api.md#delete_web3_launch) | **DELETE** /v1/web3/launches/{id} | Delete a launch draft that never went live. Returns &#x60;{ ok }&#x60;.
[**delete_web3_launch_follow_creator**](Web3Api.md#delete_web3_launch_follow_creator) | **DELETE** /v1/web3/launches/{id}/follow-creator | Stop following the creator of a launch. Returns &#x60;{ following }&#x60;.
[**delete_web3_launch_perk**](Web3Api.md#delete_web3_launch_perk) | **DELETE** /v1/web3/launches/{id}/perks | Remove every collection perk of a launch. Returns &#x60;{ ok }&#x60;.
[**delete_web3_marketplace_key**](Web3Api.md#delete_web3_marketplace_key) | **DELETE** /v1/web3/marketplace-keys/{marketplace} | Remove your own key for a marketplace; Crossly&#39;s key is used again.
[**delete_web3_store_wallet**](Web3Api.md#delete_web3_store_wallet) | **DELETE** /v1/web3/store-wallets/{walletId} | Stop the store selling from a wallet (the wallet and its other stores are unaffected).
[**delete_web3_wallet**](Web3Api.md#delete_web3_wallet) | **DELETE** /v1/web3/wallets/{id} | Unlink a wallet. Its NFTs stay in inventory but stop syncing.
[**get_web3_auction**](Web3Api.md#get_web3_auction) | **GET** /v1/web3/auctions/{chain}/{contract}/{tokenId} | A token&#39;s live (or latest) auction: reserve, end, top bid, bid count and the minimum next bid.
[**get_web3_balance**](Web3Api.md#get_web3_balance) | **GET** /v1/web3/balances | Every CBX you have, in one read, with the three balances kept apart.
[**get_web3_browse**](Web3Api.md#get_web3_browse) | **GET** /v1/web3/browse | The Web3 directory&#39;s categories and chains, with how many collections each holds.
[**get_web3_collection**](Web3Api.md#get_web3_collection) | **GET** /v1/web3/collections/{chain}/{contract} | A collection: metadata and Crossly stats (floor, listed, volume, best collection offer).
[**get_web3_collection_depth**](Web3Api.md#get_web3_collection_depth) | **GET** /v1/web3/collections/{chain}/{contract}/depth | A collection&#39;s Crossly order book by price level — asks cheapest first, bids dearest first, with running totals — and the floor of every trait value.
[**get_web3_collection_insight**](Web3Api.md#get_web3_collection_insight) | **GET** /v1/web3/collections/{chain}/{contract}/insights | On-chain insights for a collection: holders, trait counts across the whole collection, recent transfers and a 30-day activity series.
[**get_web3_collection_item**](Web3Api.md#get_web3_collection_item) | **GET** /v1/web3/collections/{chain}/{contract}/items | A collection&#39;s NFTs: filter by traits (repeat trait&#x3D;Type:Value; OR within a type, AND across), search by name or token id, sort by id, rarity or Crossly price. Whole-collection once indexed.
[**get_web3_collection_trait**](Web3Api.md#get_web3_collection_trait) | **GET** /v1/web3/collections/{chain}/{contract}/traits | Every trait type and value in a collection, with how many tokens have each.
[**get_web3_collection_trait_token**](Web3Api.md#get_web3_collection_trait_token) | **GET** /v1/web3/collections/{chain}/{contract}/trait-tokens | Token ids in a collection with one trait — what a trait offer commits to.
[**get_web3_collector**](Web3Api.md#get_web3_collector) | **GET** /v1/web3/collector | Your collector perks: how many different NFTs you bought through Crossly, your Collector pin tier, relist rewards paid, and each NFT you still hold with the Bought on Crossly mark.
[**get_web3_creator**](Web3Api.md#get_web3_creator) | **GET** /v1/web3/creator/{chain}/{contract} | A collection’s creator dashboard: sales by marketplace and day, estimated royalties, holders, and for a launch the mint revenue and what is waiting to be withdrawn (wei of the chain’s native currency).
[**get_web3_crosslist_quote**](Web3Api.md#get_web3_crosslist_quote) | **GET** /v1/web3/crosslist/quote | Each marketplace&#39;s terms for listing a token: Crossly fee, OpenSea required fees and zone, Tensor availability.
[**get_web3_featured**](Web3Api.md#get_web3_featured) | **GET** /v1/web3/featured | The NFT home&#39;s featured collections: chosen by Crossly, else the hottest.
[**get_web3_inventory**](Web3Api.md#get_web3_inventory) | **GET** /v1/web3/inventory/{itemId} | The NFT behind an inventory item: its token, wallet, and open listings on every marketplace (null if it is not an NFT).
[**get_web3_launch_allowlist_root_tx**](Web3Api.md#get_web3_launch_allowlist_root_tx) | **GET** /v1/web3/launches/{id}/allowlist/root-tx | The setAllowlistRoot transaction for the allowlist Crossly holds (EVM, live): &#x60;{ chain, from, to, data }&#x60;.
[**get_web3_launch_deploy_tx**](Web3Api.md#get_web3_launch_deploy_tx) | **GET** /v1/web3/launches/{id}/deploy-tx | The contract-creation transaction for the draft: send it from the owner wallet, then confirm it. Returns &#x60;{ chain, from, data }&#x60;.
[**get_web3_launch_stat**](Web3Api.md#get_web3_launch_stat) | **GET** /v1/web3/launches/{id}/stats | A launch’s phase timeline, mint progress, proceeds (gross, Crossly’s cut, yours; airdrops excluded), allowlist and art counts, and recent mints.
[**get_web3_launch_tool**](Web3Api.md#get_web3_launch_tool) | **GET** /v1/web3/launches/{id}/tools | A launch’s creator tools: allowlist size and root (and whether the contract has it yet), uploaded art and reveal, supply minted.
[**get_web3_order_fulfillment**](Web3Api.md#get_web3_order_fulfillment) | **GET** /v1/web3/orders/{chain}/{hash}/fulfillment | The signed order a taker passes to Seaport, after re-checking it can still fill.
[**get_web3_phygital**](Web3Api.md#get_web3_phygital) | **GET** /v1/web3/phygitals/{chain}/{contract}/{tokenId} | A token&#39;s phygital: the physical item it can be redeemed for, and whether it has been.
[**get_web3_phygital2**](Web3Api.md#get_web3_phygital2) | **GET** /v1/web3/phygitals | Phygitals you linked (with each redemption and its shipping address) and ones you redeemed.
[**get_web3_portfolio**](Web3Api.md#get_web3_portfolio) | **GET** /v1/web3/portfolio | Your NFTs with value (Crossly floor, else recent sales) and cost (what a linked wallet paid), realised sales, and USD totals at each day’s coin price.
[**get_web3_portfolio_tax**](Web3Api.md#get_web3_portfolio_tax) | **GET** /v1/web3/portfolio/tax | One calendar year of NFT disposals from your linked wallets as CSV text: acquired, sold, proceeds, cost basis, gain (coin and USD).
[**get_web3_profile**](Web3Api.md#get_web3_profile) | **GET** /v1/web3/profiles/{address} | A wallet&#39;s public profile: NFTs held, open Crossly listings, and activity.
[**get_web3_resolve**](Web3Api.md#get_web3_resolve) | **GET** /v1/web3/resolve/{chain}/{slug} | A collection&#39;s chain and contract from its readable URL slug (e.g. eth / boredapeyachtclub).
[**get_web3_solana_collection_tensor_bid**](Web3Api.md#get_web3_solana_collection_tensor_bid) | **GET** /v1/web3/solana/collections/{collection}/tensor-bids | A Solana collection’s Tensor bids (collection-wide and by trait), best first; price in lamports. Needs your Tensor key.
[**get_web3_staking**](Web3Api.md#get_web3_staking) | **GET** /v1/web3/staking | Your CBX stake: what is locked, its tier, the tier ladder and your past positions.
[**get_web3_store_wallet_holding**](Web3Api.md#get_web3_store_wallet_holding) | **GET** /v1/web3/store-wallets/{walletId}/holdings | What a store wallet holds (chain + contract + token id), each marked in-inventory or not.
[**get_web3_store_wallet_nft**](Web3Api.md#get_web3_store_wallet_nft) | **GET** /v1/web3/store-wallets/nfts | The store&#39;s Crossly NFTs: plots (deeds and leases), streets its owner founded and vault receipt tokens in its wallets, with the wallets a plot purchase and a receipt export use.
[**get_web3_token**](Web3Api.md#get_web3_token) | **GET** /v1/web3/tokens/{chain}/{contract}/{tokenId} | One NFT: metadata, traits, owner, open listings and offers, activity.
[**get_web3_wallet_holding**](Web3Api.md#get_web3_wallet_holding) | **GET** /v1/web3/wallets/{id}/holdings | What a linked wallet holds right now, each NFT marked &#x60;inInventory&#x60; or not. Reads the chain; writes nothing.
[**list_web3_activity**](Web3Api.md#list_web3_activity) | **GET** /v1/web3/activity | Listings, offers, sales and cancels in the Crossly book, newest first.
[**list_web3_alerts**](Web3Api.md#list_web3_alerts) | **GET** /v1/web3/alerts | Your NFT price alerts, with the cheapest open Crossly listing each one covers now.
[**list_web3_approvals**](Web3Api.md#list_web3_approvals) | **GET** /v1/web3/approvals | Your collections the OpenSea conduit is approved to move, per linked wallet.
[**list_web3_auctions**](Web3Api.md#list_web3_auctions) | **GET** /v1/web3/auctions | Live English auctions on the Crossly book, ending soonest first, each with its top bid and the least the next bid can be.
[**list_web3_browse_collections**](Web3Api.md#list_web3_browse_collections) | **GET** /v1/web3/browse/collections | Browse NFT collections by chain, category and name; sort hot (Crossly sales, listings, favourites), new, volume, floor or name.
[**list_web3_browse_tokens**](Web3Api.md#list_web3_browse_tokens) | **GET** /v1/web3/browse/tokens | Hot NFTs: what is for sale on Crossly first, then tokens from the hottest collections.
[**list_web3_bundles**](Web3Api.md#list_web3_bundles) | **GET** /v1/web3/bundles | Open bundle listings (2–30 NFTs for one price), newest first, by chain or by a contract any item is from.
[**list_web3_collection_history**](Web3Api.md#list_web3_collection_history) | **GET** /v1/web3/collections/{chain}/{contract}/history | Daily floor, sales, volume, holders and listed count for a collection, oldest first (up to 365 days).
[**list_web3_collections**](Web3Api.md#list_web3_collections) | **GET** /v1/web3/collections | Collections ranked by 30-day Crossly volume, with floor and listed count.
[**list_web3_creator_collections**](Web3Api.md#list_web3_creator_collections) | **GET** /v1/web3/creator/collections | Collections you are the creator of: your launches, and contracts you claimed by owning them.
[**list_web3_drops**](Web3Api.md#list_web3_drops) | **GET** /v1/web3/drops | Upcoming and live NFT drops (curated mints on the creator&#39;s own page), soonest first, with whether you asked to be reminded.
[**list_web3_holder_perks**](Web3Api.md#list_web3_holder_perks) | **GET** /v1/web3/holder-perks | DEPRECATED: use /api/v1/discounts/holders. Your Collection holders deals in the old holder-perk shape, best first.
[**list_web3_launch_perks**](Web3Api.md#list_web3_launch_perks) | **GET** /v1/web3/launches/{id}/perks | The perks holders of this launch’s collection get (percent off your shop, early drop access, a World item, a loyalty tier, live early entry, an event ticket).
[**list_web3_launches**](Web3Api.md#list_web3_launches) | **GET** /v1/web3/launches | Your launchpad collections (drafts and live), newest first, with minted count and phase.
[**list_web3_listings**](Web3Api.md#list_web3_listings) | **GET** /v1/web3/listings | Open NFT listings in the Crossly book — the cheapest per token.
[**list_web3_marketplace_keys**](Web3Api.md#list_web3_marketplace_keys) | **GET** /v1/web3/marketplace-keys | Your own marketplace API keys (last four characters only) and whether Crossly&#39;s key covers each marketplace.
[**list_web3_nfts**](Web3Api.md#list_web3_nfts) | **GET** /v1/web3/nfts | List the NFTs in your inventory, imported from your linked wallets.
[**list_web3_orders**](Web3Api.md#list_web3_orders) | **GET** /v1/web3/orders | Your orders in the Crossly book (listings and offers), any status. With X-Storefront-Id: that store&#39;s listings (offers always).
[**list_web3_purchases**](Web3Api.md#list_web3_purchases) | **GET** /v1/web3/purchases | NFTs your linked wallets bought — on Crossly or any marketplace the chain feed saw — newest first, with price and whether you still hold each.
[**list_web3_rankings**](Web3Api.md#list_web3_rankings) | **GET** /v1/web3/rankings | Collections by sales volume over 24h, 7d or 30d, in one coin: the ETH chains together, or Polygon / Solana on their own.
[**list_web3_reserved**](Web3Api.md#list_web3_reserved) | **GET** /v1/web3/reserved | Private listings reserved for one of your linked wallets — only you can see or buy them.
[**list_web3_sales**](Web3Api.md#list_web3_sales) | **GET** /v1/web3/sales | The latest NFT sales across the directory, from the chain (Seaport and Blur) and the Crossly book, newest first; page with &#x60;before&#x60;.
[**list_web3_search**](Web3Api.md#list_web3_search) | **GET** /v1/web3/search | Find collections by contract address (every chain) or by name.
[**list_web3_search_tokens**](Web3Api.md#list_web3_search_tokens) | **GET** /v1/web3/search/tokens | Find tokens by collection name and number: &#39;pudgy 42&#39;, &#39;Bored Ape #1234&#39;.
[**list_web3_store_wallet_balances**](Web3Api.md#list_web3_store_wallet_balances) | **GET** /v1/web3/store-wallets/balances | The native-coin balance (SOL, ETH, POL, …) of each of the store&#39;s selling wallets, read on chain.
[**list_web3_store_wallet_marketplaces**](Web3Api.md#list_web3_store_wallet_marketplaces) | **GET** /v1/web3/store-wallets/marketplaces | Each NFT marketplace&#39;s status for this store: Live only with a usable API key AND a verified store wallet of its network switched on for it. &#x60;keyMode&#x60; is &#x60;crossly&#x60; (Crossly&#39;s key, nothing to set up) or &#x60;own_key&#x60; (connect your own key).
[**list_web3_store_wallets**](Web3Api.md#list_web3_store_wallets) | **GET** /v1/web3/store-wallets | List the store&#39;s selling wallets (X-Storefront-Id; default store when omitted).
[**list_web3_wallets**](Web3Api.md#list_web3_wallets) | **GET** /v1/web3/wallets | List your verified, linked wallets (EVM and Solana).
[**list_web3_watchlist**](Web3Api.md#list_web3_watchlist) | **GET** /v1/web3/watchlist | Your favourited NFTs, with the cheapest open Crossly listing and the last sale of each.
[**update_web3_holder_perk**](Web3Api.md#update_web3_holder_perk) | **PUT** /v1/web3/holder-perks | DEPRECATED: use /api/v1/discounts/holders. Set the percent off (100–5000 bps) holders of a collection get in your store (the key’s store, else the default); one per collection.
[**update_web3_launch**](Web3Api.md#update_web3_launch) | **PATCH** /v1/web3/launches/{id} | Edit a launch draft (or a failed deploy) before it deploys: any creation field except chain and owner. The schedule is re-checked; 409 once live.
[**update_web3_launch_allowlist**](Web3Api.md#update_web3_launch_allowlist) | **PUT** /v1/web3/launches/{id}/allowlist | Replace the early-phase allowlist (up to 10,000 wallets). EVM live launches get back &#x60;rootTx&#x60;, the setAllowlistRoot transaction for the owner wallet.
[**update_web3_launch_perk**](Web3Api.md#update_web3_launch_perk) | **PUT** /v1/web3/launches/{id}/perks | Replace a launch’s collection perks: &#x60;{ perks: [{ config: { type, ... }, active }] }&#x60;, one per type; a type left out is removed.
[**update_web3_marketplace_key**](Web3Api.md#update_web3_marketplace_key) | **PUT** /v1/web3/marketplace-keys/{marketplace} | Save your own API key for a marketplace (checked against the marketplace first where it can be); stored encrypted.
[**update_web3_store_wallet**](Web3Api.md#update_web3_store_wallet) | **PATCH** /v1/web3/store-wallets/{walletId} | Turn on or off whether syncing this store wallet adds new NFTs to the store’s inventory (X-Storefront-Id).
[**update_web3_store_wallet_default**](Web3Api.md#update_web3_store_wallet_default) | **PUT** /v1/web3/store-wallets/{walletId}/default | Make a linked wallet the store&#39;s default selling wallet on its network (EVM or Solana).
[**update_web3_store_wallet_marketplace**](Web3Api.md#update_web3_store_wallet_marketplace) | **PUT** /v1/web3/store-wallets/{walletId}/marketplaces/{marketplace} | Switch one NFT marketplace (opensea, rarible on EVM; magic_eden, tensor on Solana) on or off for a store wallet: &#x60;{ enabled }&#x60;.
[**update_web3_wallet**](Web3Api.md#update_web3_wallet) | **PATCH** /v1/web3/wallets/{id} | Change a linked wallet: &#x60;autoImport&#x60; (a sync adds new NFTs to inventory; off, it only refreshes the ones there) and &#x60;label&#x60;.


# **create_web3_alert**
> IdResponse create_web3_alert(create_web3_alert_request)

Set a price alert on a token, or on a whole collection without tokenId: you are notified when one is listed at or below `price` (the chain's native coin). Setting it again moves the price.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.create_web3_alert_request import CreateWeb3AlertRequest
from crossly.model.common.id_response import IdResponse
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
    api_instance = web3_api.Web3Api(api_client)
    create_web3_alert_request = CreateWeb3AlertRequest(
        chain="ethereum",
        contract="contract_example",
        price="price_example",
        token_id="token_id_example",
    ) # CreateWeb3AlertRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Set a price alert on a token, or on a whole collection without tokenId: you are notified when one is listed at or below `price` (the chain's native coin). Setting it again moves the price.
        api_response = api_instance.create_web3_alert(create_web3_alert_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_alert: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_web3_alert_request** | **CreateWeb3AlertRequest**|  |

### Return type

**IdResponse**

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

# **create_web3_auction**
> CreateWeb3AuctionResponse create_web3_auction(create_web3_auction_request)

Start an English auction on a token in your linked wallet: `reserve` is the opening bid in the chain's native coin, `hours` its length (1–720). Bids must rise 5%; a late bid extends the end by 10 minutes.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.create_web3_auction_request import CreateWeb3AuctionRequest
from crossly.model.web3.create_web3_auction_response import CreateWeb3AuctionResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    create_web3_auction_request = CreateWeb3AuctionRequest(
        chain="ethereum",
        contract="contract_example",
        token_id="token_id_example",
        reserve="reserve_example",
        hours=None,
    ) # CreateWeb3AuctionRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Start an English auction on a token in your linked wallet: `reserve` is the opening bid in the chain's native coin, `hours` its length (1–720). Bids must rise 5%; a late bid extends the end by 10 minutes.
        api_response = api_instance.create_web3_auction(create_web3_auction_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_auction: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_web3_auction_request** | **CreateWeb3AuctionRequest**|  |

### Return type

**CreateWeb3AuctionResponse**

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

# **create_web3_auction_cancel**
> OkResponse create_web3_auction_cancel(id)

Call off your auction while it has no bids.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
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
    api_instance = web3_api.Web3Api(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Call off your auction while it has no bids.
        api_response = api_instance.create_web3_auction_cancel(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_auction_cancel: %s\n" % e)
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

# **create_web3_creator_claim**
> CreateWeb3CreatorClaimResponse create_web3_creator_claim(create_web3_creator_claim_request)

Claim an EVM collection as its creator: its owner() must be one of your verified wallets. Returns `{ chain, contract }`.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.create_web3_creator_claim_request import CreateWeb3CreatorClaimRequest
from crossly.model.common.error import Error
from crossly.model.web3.create_web3_creator_claim_response import CreateWeb3CreatorClaimResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    create_web3_creator_claim_request = CreateWeb3CreatorClaimRequest(
        chain="ethereum",
        contract="contract_example",
    ) # CreateWeb3CreatorClaimRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Claim an EVM collection as its creator: its owner() must be one of your verified wallets. Returns `{ chain, contract }`.
        api_response = api_instance.create_web3_creator_claim(create_web3_creator_claim_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_creator_claim: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_web3_creator_claim_request** | **CreateWeb3CreatorClaimRequest**|  |

### Return type

**CreateWeb3CreatorClaimResponse**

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

# **create_web3_crosslist**
> CreateWeb3CrosslistResponse create_web3_crosslist(create_web3_crosslist_request)

Submit signed Seaport listings for several marketplaces at once (crossly, opensea); results per marketplace.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.create_web3_crosslist_request import CreateWeb3CrosslistRequest
from crossly.model.web3.create_web3_crosslist_response import CreateWeb3CrosslistResponse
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
    api_instance = web3_api.Web3Api(api_client)
    create_web3_crosslist_request = CreateWeb3CrosslistRequest(
        chain="ethereum",
        orders=[
            CreateWeb3CrosslistRequestOrders(
                marketplace="crossly",
                components=CreateWeb3CrosslistRequestOrdersComponents(
                    offerer="offerer_example",
                    zone="zone_example",
                    offer=[
                        {
                            "key": None,
                        },
                    ],
                    consideration=[
                        {
                            "key": None,
                        },
                    ],
                    order_type=None,
                    start_time="start_time_example",
                    end_time="end_time_example",
                    zone_hash="zone_hash_example",
                    salt="salt_example",
                    conduit_key="conduit_key_example",
                    counter="counter_example",
                ),
                signature="signature_example",
            ),
        ],
    ) # CreateWeb3CrosslistRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Submit signed Seaport listings for several marketplaces at once (crossly, opensea); results per marketplace.
        api_response = api_instance.create_web3_crosslist(create_web3_crosslist_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_crosslist: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_web3_crosslist_request** | **CreateWeb3CrosslistRequest**|  |

### Return type

**CreateWeb3CrosslistResponse**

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

# **create_web3_drop_remind**
> CreateWeb3DropRemindResponse create_web3_drop_remind(id)

Turn the 15-minute reminder for a drop on, or off if it already is. Returns `{ remindMe }`.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.create_web3_drop_remind_response import CreateWeb3DropRemindResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Turn the 15-minute reminder for a drop on, or off if it already is. Returns `{ remindMe }`.
        api_response = api_instance.create_web3_drop_remind(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_drop_remind: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**CreateWeb3DropRemindResponse**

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

# **create_web3_favorite**
> CreateWeb3FavoriteResponse create_web3_favorite(create_web3_favorite_request)

Favourite an NFT, or unfavourite it if it already is. Returns `{ favorited }`.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.create_web3_favorite_response import CreateWeb3FavoriteResponse
from crossly.model.common.error import Error
from crossly.model.web3.create_web3_favorite_request import CreateWeb3FavoriteRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    create_web3_favorite_request = CreateWeb3FavoriteRequest(
        chain="ethereum",
        contract="contract_example",
        token_id="token_id_example",
    ) # CreateWeb3FavoriteRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Favourite an NFT, or unfavourite it if it already is. Returns `{ favorited }`.
        api_response = api_instance.create_web3_favorite(create_web3_favorite_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_favorite: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_web3_favorite_request** | **CreateWeb3FavoriteRequest**|  |

### Return type

**CreateWeb3FavoriteResponse**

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

# **create_web3_launch**
> ListWeb3LaunchesItem create_web3_launch(create_web3_launch_request)

Draft a launchpad collection: name, symbol, supply, mint price (wei of the chain’s native currency), schedule, optional holder phase and royalty. Crossly takes 5% of each mint inside the contract.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.create_web3_launch_request import CreateWeb3LaunchRequest
from crossly.model.web3.list_web3_launches_item import ListWeb3LaunchesItem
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
    api_instance = web3_api.Web3Api(api_client)
    create_web3_launch_request = CreateWeb3LaunchRequest(
        chain="ethereum",
        name="name_example",
        symbol="symbol_example",
        max_supply=3.14,
        price_wei="price_wei_example",
        public_start="public_start_example",
        owner_address="owner_address_example",
        description="description_example",
        image_url="image_url_example",
        holder_start="holder_start_example",
        end_time="end_time_example",
        holder_gate="holder_gate_example",
        max_per_wallet=3.14,
        royalty_bps=3.14,
        card_set_id="card_set_id_example",
        creation_refs=[
            "creation_refs_example",
        ],
        holder_perks=[
            CreateWeb3LaunchRequestHolderPerksItem(
                type="type_example",
                percent=3.14,
                note="note_example",
                hours=3.14,
                creation_ref="creation_ref_example",
                name="name_example",
                tier_id="tier_id_example",
                tier_name="tier_name_example",
            ),
        ],
    ) # CreateWeb3LaunchRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Draft a launchpad collection: name, symbol, supply, mint price (wei of the chain’s native currency), schedule, optional holder phase and royalty. Crossly takes 5% of each mint inside the contract.
        api_response = api_instance.create_web3_launch(create_web3_launch_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_launch: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_web3_launch_request** | **CreateWeb3LaunchRequest**|  |

### Return type

**ListWeb3LaunchesItem**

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

# **create_web3_launch_airdrop**
> CreateWeb3LaunchAirdropResponse create_web3_launch_airdrop(id)

Plan an airdrop (one free NFT each, up to 500) to `addresses` and/or the holders of `holdersOf`. Returns the transactions for the owner wallet; no payment moves.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.create_web3_launch_airdrop_response import CreateWeb3LaunchAirdropResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Plan an airdrop (one free NFT each, up to 500) to `addresses` and/or the holders of `holdersOf`. Returns the transactions for the owner wallet; no payment moves.
        api_response = api_instance.create_web3_launch_airdrop(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_launch_airdrop: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**CreateWeb3LaunchAirdropResponse**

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

# **create_web3_launch_art**
> CreateWeb3LaunchArtResponse create_web3_launch_art(id)

Append per-token art (image URL, name, traits), up to the supply, before the reveal. Returns `{ count }`.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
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
    api_instance = web3_api.Web3Api(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Append per-token art (image URL, name, traits), up to the supply, before the reveal. Returns `{ count }`.
        api_response = api_instance.create_web3_launch_art(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_launch_art: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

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

# **create_web3_launch_confirm_deploy**
> ListWeb3LaunchesItem create_web3_launch_confirm_deploy(id)

Confirm a sent deploy transaction: the contract must be the Crossly launch contract with this draft’s settings; it then goes live.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.list_web3_launches_item import ListWeb3LaunchesItem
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
    api_instance = web3_api.Web3Api(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Confirm a sent deploy transaction: the contract must be the Crossly launch contract with this draft’s settings; it then goes live.
        api_response = api_instance.create_web3_launch_confirm_deploy(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_launch_confirm_deploy: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**ListWeb3LaunchesItem**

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

# **create_web3_launch_follow_creator**
> CreateWeb3LaunchFollowCreatorResponse create_web3_launch_follow_creator(id)

Follow the creator of a launch: their launches are announced to you, and again when each opens. Returns `{ following }`.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.create_web3_launch_follow_creator_response import CreateWeb3LaunchFollowCreatorResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Follow the creator of a launch: their launches are announced to you, and again when each opens. Returns `{ following }`.
        api_response = api_instance.create_web3_launch_follow_creator(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_launch_follow_creator: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**CreateWeb3LaunchFollowCreatorResponse**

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

# **create_web3_launch_reveal**
> CreateWeb3LaunchRevealResponse create_web3_launch_reveal(id)

Reveal the art: one random offset maps every token to its asset for good. Returns `{ revealedAt }`.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.create_web3_launch_reveal_response import CreateWeb3LaunchRevealResponse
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
    api_instance = web3_api.Web3Api(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Reveal the art: one random offset maps every token to its asset for good. Returns `{ revealedAt }`.
        api_response = api_instance.create_web3_launch_reveal(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_launch_reveal: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**CreateWeb3LaunchRevealResponse**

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

# **create_web3_order**
> CreateWeb3OrderResponse create_web3_order(create_web3_order_request)

Place a signed Seaport 1.6 order (listing, offer or collection offer) in the Crossly book.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.create_web3_order_request import CreateWeb3OrderRequest
from crossly.model.web3.create_web3_order_response import CreateWeb3OrderResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    create_web3_order_request = CreateWeb3OrderRequest(
        chain="ethereum",
        signature="signature_example",
        components=CreateWeb3OrderRequestComponents(
            offerer="offerer_example",
            zone="zone_example",
            offer=[
                CreateWeb3OrderRequestComponentsOffer(
                    item_type=None,
                    token="token_example",
                    identifier_or_criteria="identifier_or_criteria_example",
                    start_amount="start_amount_example",
                    end_amount="end_amount_example",
                ),
            ],
            consideration=[
                CreateWeb3OrderRequestComponentsConsideration(
                    item_type=None,
                    token="token_example",
                    identifier_or_criteria="identifier_or_criteria_example",
                    start_amount="start_amount_example",
                    end_amount="end_amount_example",
                    recipient="recipient_example",
                ),
            ],
            order_type=None,
            start_time="start_time_example",
            end_time="end_time_example",
            zone_hash="zone_hash_example",
            salt="salt_example",
            conduit_key="conduit_key_example",
            counter="counter_example",
        ),
        criteria=CreateWeb3OrderRequestCriteria(
            trait_type="trait_type_example",
            value="value_example",
            token_ids=[
                "token_ids_example",
            ],
        ),
        reserved_for="reserved_for_example",
    ) # CreateWeb3OrderRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Place a signed Seaport 1.6 order (listing, offer or collection offer) in the Crossly book.
        api_response = api_instance.create_web3_order(create_web3_order_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_order: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_web3_order_request** | **CreateWeb3OrderRequest**|  |

### Return type

**CreateWeb3OrderResponse**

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

# **create_web3_order_cancel**
> OkResponse create_web3_order_cancel(chain, hash)

Take one of your orders out of the Crossly book.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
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
    api_instance = web3_api.Web3Api(api_client)
    chain = "chain_example" # str | 
    hash = "hash_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Take one of your orders out of the Crossly book.
        api_response = api_instance.create_web3_order_cancel(chain, hash)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_order_cancel: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chain** | **str**|  |
 **hash** | **str**|  |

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

# **create_web3_order_fulfillment_batch**
> CreateWeb3OrderFulfillmentBatchResponse create_web3_order_fulfillment_batch(create_web3_order_fulfillment_batch_request)

Fulfilments for sweeping several listings in one Seaport transaction; unfillable ones are skipped with a reason.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.create_web3_order_fulfillment_batch_request import CreateWeb3OrderFulfillmentBatchRequest
from crossly.model.common.error import Error
from crossly.model.web3.create_web3_order_fulfillment_batch_response import CreateWeb3OrderFulfillmentBatchResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    create_web3_order_fulfillment_batch_request = CreateWeb3OrderFulfillmentBatchRequest(
        chain="ethereum",
        order_hashes=[
            "order_hashes_example",
        ],
    ) # CreateWeb3OrderFulfillmentBatchRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Fulfilments for sweeping several listings in one Seaport transaction; unfillable ones are skipped with a reason.
        api_response = api_instance.create_web3_order_fulfillment_batch(create_web3_order_fulfillment_batch_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_order_fulfillment_batch: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_web3_order_fulfillment_batch_request** | **CreateWeb3OrderFulfillmentBatchRequest**|  |

### Return type

**CreateWeb3OrderFulfillmentBatchResponse**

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

# **create_web3_phygital**
> CreateWeb3PhygitalResponse create_web3_phygital(create_web3_phygital_request)

Make an NFT you hold redeemable for one of your physical inventory items.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.create_web3_phygital_request import CreateWeb3PhygitalRequest
from crossly.model.web3.create_web3_phygital_response import CreateWeb3PhygitalResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    create_web3_phygital_request = CreateWeb3PhygitalRequest(
        chain="ethereum",
        contract="contract_example",
        token_id="token_id_example",
        inventory_item_id="inventory_item_id_example",
        title="title_example",
        description="description_example",
    ) # CreateWeb3PhygitalRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Make an NFT you hold redeemable for one of your physical inventory items.
        api_response = api_instance.create_web3_phygital(create_web3_phygital_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_phygital: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_web3_phygital_request** | **CreateWeb3PhygitalRequest**|  |

### Return type

**CreateWeb3PhygitalResponse**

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

# **create_web3_phygital_redeem**
> CreateWeb3PhygitalRedeemResponse create_web3_phygital_redeem(id, create_web3_phygital_redeem_request)

Redeem a phygital you hold (checked on-chain) for its physical item, with a shipping address. Once per phygital.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.create_web3_phygital_redeem_response import CreateWeb3PhygitalRedeemResponse
from crossly.model.web3.create_web3_phygital_redeem_request import CreateWeb3PhygitalRedeemRequest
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
    api_instance = web3_api.Web3Api(api_client)
    id = "id_example" # str | 
    create_web3_phygital_redeem_request = CreateWeb3PhygitalRedeemRequest(
        ship_to=CreateWeb3PhygitalRedeemRequestShipTo(
            name="name_example",
            line1="line1_example",
            city="city_example",
            postal_code="postal_code_example",
            country="country_example",
            line2="line2_example",
            region="region_example",
            phone="phone_example",
        ),
    ) # CreateWeb3PhygitalRedeemRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Redeem a phygital you hold (checked on-chain) for its physical item, with a shipping address. Once per phygital.
        api_response = api_instance.create_web3_phygital_redeem(id, create_web3_phygital_redeem_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_phygital_redeem: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_web3_phygital_redeem_request** | **CreateWeb3PhygitalRedeemRequest**|  |

### Return type

**CreateWeb3PhygitalRedeemResponse**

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

# **create_web3_phygital_redemption_ship**
> OkResponse create_web3_phygital_redemption_ship(id, create_web3_phygital_redemption_ship_request)

Mark a redemption shipped with its carrier and tracking number; the redeemer is notified.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.ok_response import OkResponse
from crossly.model.common.error import Error
from crossly.model.web3.create_web3_phygital_redemption_ship_request import CreateWeb3PhygitalRedemptionShipRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    id = "id_example" # str | 
    create_web3_phygital_redemption_ship_request = CreateWeb3PhygitalRedemptionShipRequest(
        carrier="carrier_example",
        tracking_number="tracking_number_example",
    ) # CreateWeb3PhygitalRedemptionShipRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Mark a redemption shipped with its carrier and tracking number; the redeemer is notified.
        api_response = api_instance.create_web3_phygital_redemption_ship(id, create_web3_phygital_redemption_ship_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_phygital_redemption_ship: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |
 **create_web3_phygital_redemption_ship_request** | **CreateWeb3PhygitalRedemptionShipRequest**|  |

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

# **create_web3_rarible_draft**
> CreateWeb3RaribleDraftResponse create_web3_rarible_draft(create_web3_rarible_draft_request)

Draft a Rarible V2 listing for an NFT in your linked wallet: the EIP-712 order to sign and whether Rarible's transfer proxy is approved.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.create_web3_rarible_draft_request import CreateWeb3RaribleDraftRequest
from crossly.model.common.error import Error
from crossly.model.web3.create_web3_rarible_draft_response import CreateWeb3RaribleDraftResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    create_web3_rarible_draft_request = CreateWeb3RaribleDraftRequest(
        chain="ethereum",
        maker="maker_example",
        contract="contract_example",
        token_id="token_id_example",
        standard="erc721",
        price_wei="price_wei_example",
        days=None,
    ) # CreateWeb3RaribleDraftRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Draft a Rarible V2 listing for an NFT in your linked wallet: the EIP-712 order to sign and whether Rarible's transfer proxy is approved.
        api_response = api_instance.create_web3_rarible_draft(create_web3_rarible_draft_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_rarible_draft: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_web3_rarible_draft_request** | **CreateWeb3RaribleDraftRequest**|  |

### Return type

**CreateWeb3RaribleDraftResponse**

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

# **create_web3_rarible_listing**
> OrderHashResponse create_web3_rarible_listing(create_web3_rarible_listing_request)

Submit a signed Rarible V2 listing: the signature is verified, then the order is posted to Rarible and recorded.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.create_web3_rarible_listing_request import CreateWeb3RaribleListingRequest
from crossly.model.common.order_hash_response import OrderHashResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    create_web3_rarible_listing_request = CreateWeb3RaribleListingRequest(
        token_id="token_id_example",
        standard="erc721",
        chain="ethereum",
        contract="contract_example",
        maker="maker_example",
        price_wei="price_wei_example",
        salt="salt_example",
        start=None,
        end=None,
        signature="signature_example",
    ) # CreateWeb3RaribleListingRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Submit a signed Rarible V2 listing: the signature is verified, then the order is posted to Rarible and recorded.
        api_response = api_instance.create_web3_rarible_listing(create_web3_rarible_listing_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_rarible_listing: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_web3_rarible_listing_request** | **CreateWeb3RaribleListingRequest**|  |

### Return type

**OrderHashResponse**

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

# **create_web3_solana_list_tx**
> CreateWeb3SolanaListTxResponse create_web3_solana_list_tx(marketplace, create_web3_solana_list_tx_request)

Build an unsigned listing transaction on the Crossly book, Tensor or Magic Eden for a Solana NFT in your linked wallet.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.create_web3_solana_list_tx_response import CreateWeb3SolanaListTxResponse
from crossly.model.web3.create_web3_solana_list_tx_request import CreateWeb3SolanaListTxRequest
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
    api_instance = web3_api.Web3Api(api_client)
    marketplace = "crossly" # str | 
    create_web3_solana_list_tx_request = CreateWeb3SolanaListTxRequest(
        mint="mint_example",
        owner="owner_example",
        price_sol="price_sol_example",
        blockhash="blockhash_example",
        expire_in_days=None,
    ) # CreateWeb3SolanaListTxRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Build an unsigned listing transaction on the Crossly book, Tensor or Magic Eden for a Solana NFT in your linked wallet.
        api_response = api_instance.create_web3_solana_list_tx(marketplace, create_web3_solana_list_tx_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_solana_list_tx: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **marketplace** | **str**|  |
 **create_web3_solana_list_tx_request** | **CreateWeb3SolanaListTxRequest**|  |

### Return type

**CreateWeb3SolanaListTxResponse**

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

# **create_web3_solana_listing**
> OrderHashResponse create_web3_solana_listing(marketplace, create_web3_solana_listing_request)

Record a Crossly-book, Tensor or Magic Eden listing your wallet sent (read back from the chain first).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.create_web3_solana_listing_request import CreateWeb3SolanaListingRequest
from crossly.model.common.order_hash_response import OrderHashResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    marketplace = "crossly" # str | 
    create_web3_solana_listing_request = CreateWeb3SolanaListingRequest(
        owner="owner_example",
        mint="mint_example",
        price_sol="price_sol_example",
        signature="signature_example",
        expire_in_days=None,
    ) # CreateWeb3SolanaListingRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Record a Crossly-book, Tensor or Magic Eden listing your wallet sent (read back from the chain first).
        api_response = api_instance.create_web3_solana_listing(marketplace, create_web3_solana_listing_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_solana_listing: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **marketplace** | **str**|  |
 **create_web3_solana_listing_request** | **CreateWeb3SolanaListingRequest**|  |

### Return type

**OrderHashResponse**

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

# **create_web3_solana_offer**
> OrderHashResponse create_web3_solana_offer(create_web3_solana_offer_request)

Record a sent bid; it is recorded only once its trade state exists on chain.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.create_web3_solana_offer_request import CreateWeb3SolanaOfferRequest
from crossly.model.common.order_hash_response import OrderHashResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    create_web3_solana_offer_request = CreateWeb3SolanaOfferRequest(
        mint="mint_example",
        buyer="buyer_example",
        price_sol="price_sol_example",
        signature="signature_example",
    ) # CreateWeb3SolanaOfferRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Record a sent bid; it is recorded only once its trade state exists on chain.
        api_response = api_instance.create_web3_solana_offer(create_web3_solana_offer_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_solana_offer: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_web3_solana_offer_request** | **CreateWeb3SolanaOfferRequest**|  |

### Return type

**OrderHashResponse**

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

# **create_web3_solana_offer_accept_tx**
> CreateWeb3SolanaListTxResponse create_web3_solana_offer_accept_tx(hash, create_web3_solana_offer_accept_tx_request)

Build the sale into a bid from your linked wallet that holds the NFT (sell + execute_sale, one transaction).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.create_web3_solana_list_tx_response import CreateWeb3SolanaListTxResponse
from crossly.model.common.error import Error
from crossly.model.web3.create_web3_solana_offer_accept_tx_request import CreateWeb3SolanaOfferAcceptTxRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    hash = "hash_example" # str | 
    create_web3_solana_offer_accept_tx_request = CreateWeb3SolanaOfferAcceptTxRequest(
        seller="seller_example",
        blockhash="blockhash_example",
    ) # CreateWeb3SolanaOfferAcceptTxRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Build the sale into a bid from your linked wallet that holds the NFT (sell + execute_sale, one transaction).
        api_response = api_instance.create_web3_solana_offer_accept_tx(hash, create_web3_solana_offer_accept_tx_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_solana_offer_accept_tx: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **hash** | **str**|  |
 **create_web3_solana_offer_accept_tx_request** | **CreateWeb3SolanaOfferAcceptTxRequest**|  |

### Return type

**CreateWeb3SolanaListTxResponse**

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

# **create_web3_solana_offer_cancel_tx**
> CreateWeb3SolanaListTxResponse create_web3_solana_offer_cancel_tx(hash, create_web3_solana_offer_cancel_tx_request)

Build the cancel of your bid: the SOL your other bids do not need comes back.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.create_web3_solana_list_tx_response import CreateWeb3SolanaListTxResponse
from crossly.model.common.error import Error
from crossly.model.web3.create_web3_solana_offer_cancel_tx_request import CreateWeb3SolanaOfferCancelTxRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    hash = "hash_example" # str | 
    create_web3_solana_offer_cancel_tx_request = CreateWeb3SolanaOfferCancelTxRequest(
        blockhash="blockhash_example",
    ) # CreateWeb3SolanaOfferCancelTxRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Build the cancel of your bid: the SOL your other bids do not need comes back.
        api_response = api_instance.create_web3_solana_offer_cancel_tx(hash, create_web3_solana_offer_cancel_tx_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_solana_offer_cancel_tx: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **hash** | **str**|  |
 **create_web3_solana_offer_cancel_tx_request** | **CreateWeb3SolanaOfferCancelTxRequest**|  |

### Return type

**CreateWeb3SolanaListTxResponse**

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

# **create_web3_solana_offer_confirm**
> CreateWeb3SolanaOfferConfirmResponse create_web3_solana_offer_confirm(hash, create_web3_solana_offer_confirm_request)

Apply a sent accept or cancel once the chain shows the bid closed.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.create_web3_solana_offer_confirm_response import CreateWeb3SolanaOfferConfirmResponse
from crossly.model.web3.create_web3_solana_offer_confirm_request import CreateWeb3SolanaOfferConfirmRequest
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
    api_instance = web3_api.Web3Api(api_client)
    hash = "hash_example" # str | 
    create_web3_solana_offer_confirm_request = CreateWeb3SolanaOfferConfirmRequest(
        signature="signature_example",
        action="accept",
        seller="seller_example",
    ) # CreateWeb3SolanaOfferConfirmRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Apply a sent accept or cancel once the chain shows the bid closed.
        api_response = api_instance.create_web3_solana_offer_confirm(hash, create_web3_solana_offer_confirm_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_solana_offer_confirm: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **hash** | **str**|  |
 **create_web3_solana_offer_confirm_request** | **CreateWeb3SolanaOfferConfirmRequest**|  |

### Return type

**CreateWeb3SolanaOfferConfirmResponse**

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

# **create_web3_solana_offer_tx**
> CreateWeb3SolanaOfferTxResponse create_web3_solana_offer_tx(create_web3_solana_offer_tx_request)

Build a bid on a Solana NFT on Crossly's book for your linked wallet to sign; the SOL goes into your Auction House escrow.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.create_web3_solana_offer_tx_request import CreateWeb3SolanaOfferTxRequest
from crossly.model.common.error import Error
from crossly.model.web3.create_web3_solana_offer_tx_response import CreateWeb3SolanaOfferTxResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    create_web3_solana_offer_tx_request = CreateWeb3SolanaOfferTxRequest(
        mint="mint_example",
        buyer="buyer_example",
        price_sol="price_sol_example",
        blockhash="blockhash_example",
    ) # CreateWeb3SolanaOfferTxRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Build a bid on a Solana NFT on Crossly's book for your linked wallet to sign; the SOL goes into your Auction House escrow.
        api_response = api_instance.create_web3_solana_offer_tx(create_web3_solana_offer_tx_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_solana_offer_tx: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_web3_solana_offer_tx_request** | **CreateWeb3SolanaOfferTxRequest**|  |

### Return type

**CreateWeb3SolanaOfferTxResponse**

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

# **create_web3_solana_order_buy_tx**
> CreateWeb3SolanaOrderBuyTxResponse create_web3_solana_order_buy_tx(hash, create_web3_solana_order_buy_tx_request)

Build the unsigned transaction that buys a Solana listing (price capped at the listed price).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.create_web3_solana_order_buy_tx_request import CreateWeb3SolanaOrderBuyTxRequest
from crossly.model.common.error import Error
from crossly.model.web3.create_web3_solana_order_buy_tx_response import CreateWeb3SolanaOrderBuyTxResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    hash = "hash_example" # str | 
    create_web3_solana_order_buy_tx_request = CreateWeb3SolanaOrderBuyTxRequest(
        buyer="buyer_example",
        blockhash="blockhash_example",
    ) # CreateWeb3SolanaOrderBuyTxRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Build the unsigned transaction that buys a Solana listing (price capped at the listed price).
        api_response = api_instance.create_web3_solana_order_buy_tx(hash, create_web3_solana_order_buy_tx_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_solana_order_buy_tx: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **hash** | **str**|  |
 **create_web3_solana_order_buy_tx_request** | **CreateWeb3SolanaOrderBuyTxRequest**|  |

### Return type

**CreateWeb3SolanaOrderBuyTxResponse**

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

# **create_web3_solana_order_confirm**
> CreateWeb3SolanaOfferConfirmResponse create_web3_solana_order_confirm(hash, create_web3_solana_order_confirm_request)

Apply a sent Solana buy or delist to the book (the transaction is read back from the chain).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.create_web3_solana_offer_confirm_response import CreateWeb3SolanaOfferConfirmResponse
from crossly.model.web3.create_web3_solana_order_confirm_request import CreateWeb3SolanaOrderConfirmRequest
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
    api_instance = web3_api.Web3Api(api_client)
    hash = "hash_example" # str | 
    create_web3_solana_order_confirm_request = CreateWeb3SolanaOrderConfirmRequest(
        signature="signature_example",
        action="delist",
        buyer="buyer_example",
    ) # CreateWeb3SolanaOrderConfirmRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Apply a sent Solana buy or delist to the book (the transaction is read back from the chain).
        api_response = api_instance.create_web3_solana_order_confirm(hash, create_web3_solana_order_confirm_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_solana_order_confirm: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **hash** | **str**|  |
 **create_web3_solana_order_confirm_request** | **CreateWeb3SolanaOrderConfirmRequest**|  |

### Return type

**CreateWeb3SolanaOfferConfirmResponse**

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

# **create_web3_solana_order_delist_tx**
> CreateWeb3SolanaListTxResponse create_web3_solana_order_delist_tx(hash, create_web3_solana_offer_cancel_tx_request)

Build the unsigned transaction that takes your Solana listing down.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.create_web3_solana_list_tx_response import CreateWeb3SolanaListTxResponse
from crossly.model.common.error import Error
from crossly.model.web3.create_web3_solana_offer_cancel_tx_request import CreateWeb3SolanaOfferCancelTxRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    hash = "hash_example" # str | 
    create_web3_solana_offer_cancel_tx_request = CreateWeb3SolanaOfferCancelTxRequest(
        blockhash="blockhash_example",
    ) # CreateWeb3SolanaOfferCancelTxRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Build the unsigned transaction that takes your Solana listing down.
        api_response = api_instance.create_web3_solana_order_delist_tx(hash, create_web3_solana_offer_cancel_tx_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_solana_order_delist_tx: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **hash** | **str**|  |
 **create_web3_solana_offer_cancel_tx_request** | **CreateWeb3SolanaOfferCancelTxRequest**|  |

### Return type

**CreateWeb3SolanaListTxResponse**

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

# **create_web3_solana_tensor_bid_accept_tx**
> CreateWeb3SolanaTensorBidPlaceTxResponse create_web3_solana_tensor_bid_accept_tx()

Build the transaction that sells your NFT into a Tensor bid, never below `minLamports`.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.create_web3_solana_tensor_bid_place_tx_response import CreateWeb3SolanaTensorBidPlaceTxResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Build the transaction that sells your NFT into a Tensor bid, never below `minLamports`.
        api_response = api_instance.create_web3_solana_tensor_bid_accept_tx()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_solana_tensor_bid_accept_tx: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**CreateWeb3SolanaTensorBidPlaceTxResponse**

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

# **create_web3_solana_tensor_bid_cancel_tx**
> CreateWeb3SolanaTensorBidPlaceTxResponse create_web3_solana_tensor_bid_cancel_tx()

Build the transaction that cancels your Tensor bid.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.create_web3_solana_tensor_bid_place_tx_response import CreateWeb3SolanaTensorBidPlaceTxResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Build the transaction that cancels your Tensor bid.
        api_response = api_instance.create_web3_solana_tensor_bid_cancel_tx()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_solana_tensor_bid_cancel_tx: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**CreateWeb3SolanaTensorBidPlaceTxResponse**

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

# **create_web3_solana_tensor_bid_confirm**
> CreateWeb3SolanaTensorBidConfirmResponse create_web3_solana_tensor_bid_confirm()

After your wallet’s Tensor transaction confirms: `action` place, cancel or accept, with its `signature` and the `wallet` that signed. Checked on chain, then recorded in your Activity. Accept needs listings:write; place and cancel need buyer:offers:write.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.create_web3_solana_tensor_bid_confirm_response import CreateWeb3SolanaTensorBidConfirmResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # After your wallet’s Tensor transaction confirms: `action` place, cancel or accept, with its `signature` and the `wallet` that signed. Checked on chain, then recorded in your Activity. Accept needs listings:write; place and cancel need buyer:offers:write.
        api_response = api_instance.create_web3_solana_tensor_bid_confirm()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_solana_tensor_bid_confirm: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**CreateWeb3SolanaTensorBidConfirmResponse**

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

# **create_web3_solana_tensor_bid_place_tx**
> CreateWeb3SolanaTensorBidPlaceTxResponse create_web3_solana_tensor_bid_place_tx()

Build a Tensor collection bid (or trait bid with `trait`) for your Solana wallet to sign. Price in lamports.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.create_web3_solana_tensor_bid_place_tx_response import CreateWeb3SolanaTensorBidPlaceTxResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Build a Tensor collection bid (or trait bid with `trait`) for your Solana wallet to sign. Price in lamports.
        api_response = api_instance.create_web3_solana_tensor_bid_place_tx()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_solana_tensor_bid_place_tx: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**CreateWeb3SolanaTensorBidPlaceTxResponse**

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

# **create_web3_staking_stake**
> CreateWeb3StakingStakeResponse create_web3_staking_stake()

Lock earned CBX (`baseUnits`, a string) into the best tier it reaches. 409 while a stake or unstake is in progress.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.create_web3_staking_stake_response import CreateWeb3StakingStakeResponse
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
    api_instance = web3_api.Web3Api(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Lock earned CBX (`baseUnits`, a string) into the best tier it reaches. 409 while a stake or unstake is in progress.
        api_response = api_instance.create_web3_staking_stake()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_staking_stake: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**CreateWeb3StakingStakeResponse**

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

# **create_web3_staking_unstake**
> CreateWeb3StakingUnstakeResponse create_web3_staking_unstake()

Start unstaking: the earn boost stops now, the tokens release when the tier’s cooldown ends. Returns `{ unlocksAt, cooldownDays }`.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.create_web3_staking_unstake_response import CreateWeb3StakingUnstakeResponse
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
    api_instance = web3_api.Web3Api(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Start unstaking: the earn boost stops now, the tokens release when the tier’s cooldown ends. Returns `{ unlocksAt, cooldownDays }`.
        api_response = api_instance.create_web3_staking_unstake()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_staking_unstake: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**CreateWeb3StakingUnstakeResponse**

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

# **create_web3_store_wallet**
> CreateWeb3StoreWalletResponse create_web3_store_wallet(create_web3_store_wallet_request)

Link one of your verified wallets to the store so it sells NFTs from it and is paid into it.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.create_web3_store_wallet_response import CreateWeb3StoreWalletResponse
from crossly.model.web3.create_web3_store_wallet_request import CreateWeb3StoreWalletRequest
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
    api_instance = web3_api.Web3Api(api_client)
    create_web3_store_wallet_request = CreateWeb3StoreWalletRequest(
        wallet_id="wallet_id_example",
    ) # CreateWeb3StoreWalletRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Link one of your verified wallets to the store so it sells NFTs from it and is paid into it.
        api_response = api_instance.create_web3_store_wallet(create_web3_store_wallet_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_store_wallet: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_web3_store_wallet_request** | **CreateWeb3StoreWalletRequest**|  |

### Return type

**CreateWeb3StoreWalletResponse**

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

# **create_web3_store_wallet_challenge**
> CreateWeb3WalletChallengeResponse create_web3_store_wallet_challenge(create_web3_wallet_challenge_request)

Start adding a selling wallet to the store: the message the wallet signs.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.create_web3_wallet_challenge_request import CreateWeb3WalletChallengeRequest
from crossly.model.web3.create_web3_wallet_challenge_response import CreateWeb3WalletChallengeResponse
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
    api_instance = web3_api.Web3Api(api_client)
    create_web3_wallet_challenge_request = CreateWeb3WalletChallengeRequest(
        family="solana",
        address="address_example",
        chain_id=None,
    ) # CreateWeb3WalletChallengeRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Start adding a selling wallet to the store: the message the wallet signs.
        api_response = api_instance.create_web3_store_wallet_challenge(create_web3_wallet_challenge_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_store_wallet_challenge: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_web3_wallet_challenge_request** | **CreateWeb3WalletChallengeRequest**|  |

### Return type

**CreateWeb3WalletChallengeResponse**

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

# **create_web3_store_wallet_import**
> CreateWeb3WalletImportResponse create_web3_store_wallet_import(wallet_id, create_web3_store_wallet_import_request)

Add picked NFTs (`tokens: [{ chain, contract, tokenId }]`) from a store wallet to inventory.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.create_web3_store_wallet_import_request import CreateWeb3StoreWalletImportRequest
from crossly.model.web3.create_web3_wallet_import_response import CreateWeb3WalletImportResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    wallet_id = "walletId_example" # str | 
    create_web3_store_wallet_import_request = CreateWeb3StoreWalletImportRequest(
        tokens=[
            CreateWeb3FavoriteRequest(
                chain="ethereum",
                contract="contract_example",
                token_id="token_id_example",
            ),
        ],
    ) # CreateWeb3StoreWalletImportRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Add picked NFTs (`tokens: [{ chain, contract, tokenId }]`) from a store wallet to inventory.
        api_response = api_instance.create_web3_store_wallet_import(wallet_id, create_web3_store_wallet_import_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_store_wallet_import: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **wallet_id** | **str**|  |
 **create_web3_store_wallet_import_request** | **CreateWeb3StoreWalletImportRequest**|  |

### Return type

**CreateWeb3WalletImportResponse**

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

# **create_web3_store_wallet_sync**
> CreateWeb3StoreWalletSyncResponse create_web3_store_wallet_sync(wallet_id)

Sync a store wallet: refresh its NFTs in inventory; new ones are added when the store's link auto-imports.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.create_web3_store_wallet_sync_response import CreateWeb3StoreWalletSyncResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    wallet_id = "walletId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Sync a store wallet: refresh its NFTs in inventory; new ones are added when the store's link auto-imports.
        api_response = api_instance.create_web3_store_wallet_sync(wallet_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_store_wallet_sync: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **wallet_id** | **str**|  |

### Return type

**CreateWeb3StoreWalletSyncResponse**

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

# **create_web3_store_wallet_verify**
> CreateWeb3StoreWalletResponse create_web3_store_wallet_verify(create_web3_store_wallet_verify_request)

Finish adding a selling wallet: verify its signature and link it to the store.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.create_web3_store_wallet_response import CreateWeb3StoreWalletResponse
from crossly.model.common.error import Error
from crossly.model.web3.create_web3_store_wallet_verify_request import CreateWeb3StoreWalletVerifyRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    create_web3_store_wallet_verify_request = CreateWeb3StoreWalletVerifyRequest(
        wallet_id="wallet_id_example",
        signature="signature_example",
    ) # CreateWeb3StoreWalletVerifyRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Finish adding a selling wallet: verify its signature and link it to the store.
        api_response = api_instance.create_web3_store_wallet_verify(create_web3_store_wallet_verify_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_store_wallet_verify: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_web3_store_wallet_verify_request** | **CreateWeb3StoreWalletVerifyRequest**|  |

### Return type

**CreateWeb3StoreWalletResponse**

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

# **create_web3_token_refresh**
> CreateWeb3TokenRefreshResponse create_web3_token_refresh(chain, contract, token_id)

Re-read a token's metadata from the chain's provider (name, traits, image — a new image is copied to Crossly's CDN). Once per token per 10 minutes.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.create_web3_token_refresh_response import CreateWeb3TokenRefreshResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    chain = "chain_example" # str | 
    contract = "contract_example" # str | 
    token_id = "tokenId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Re-read a token's metadata from the chain's provider (name, traits, image — a new image is copied to Crossly's CDN). Once per token per 10 minutes.
        api_response = api_instance.create_web3_token_refresh(chain, contract, token_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_token_refresh: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chain** | **str**|  |
 **contract** | **str**|  |
 **token_id** | **str**|  |

### Return type

**CreateWeb3TokenRefreshResponse**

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

# **create_web3_transaction**
> CreateWeb3TransactionResponse create_web3_transaction(create_web3_transaction_request)

Apply a Seaport transaction's fills and cancels to the Crossly book (read from the receipt).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.create_web3_transaction_request import CreateWeb3TransactionRequest
from crossly.model.web3.create_web3_transaction_response import CreateWeb3TransactionResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    create_web3_transaction_request = CreateWeb3TransactionRequest(
        chain="ethereum",
        tx_hash="tx_hash_example",
    ) # CreateWeb3TransactionRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Apply a Seaport transaction's fills and cancels to the Crossly book (read from the receipt).
        api_response = api_instance.create_web3_transaction(create_web3_transaction_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_transaction: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_web3_transaction_request** | **CreateWeb3TransactionRequest**|  |

### Return type

**CreateWeb3TransactionResponse**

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

# **create_web3_wallet_challenge**
> CreateWeb3WalletChallengeResponse create_web3_wallet_challenge(create_web3_wallet_challenge_request)

Start linking a wallet: returns the message the wallet must sign.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.create_web3_wallet_challenge_request import CreateWeb3WalletChallengeRequest
from crossly.model.web3.create_web3_wallet_challenge_response import CreateWeb3WalletChallengeResponse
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
    api_instance = web3_api.Web3Api(api_client)
    create_web3_wallet_challenge_request = CreateWeb3WalletChallengeRequest(
        family="solana",
        address="address_example",
        chain_id=None,
    ) # CreateWeb3WalletChallengeRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Start linking a wallet: returns the message the wallet must sign.
        api_response = api_instance.create_web3_wallet_challenge(create_web3_wallet_challenge_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_wallet_challenge: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_web3_wallet_challenge_request** | **CreateWeb3WalletChallengeRequest**|  |

### Return type

**CreateWeb3WalletChallengeResponse**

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

# **create_web3_wallet_import**
> CreateWeb3WalletImportResponse create_web3_wallet_import(id)

Add picked NFTs (`tokens`: chain, contract, tokenId; up to 200) from a linked wallet to inventory. Tokens the wallet does not hold are counted in `notInWallet`, never added.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.create_web3_wallet_import_response import CreateWeb3WalletImportResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Add picked NFTs (`tokens`: chain, contract, tokenId; up to 200) from a linked wallet to inventory. Tokens the wallet does not hold are counted in `notInWallet`, never added.
        api_response = api_instance.create_web3_wallet_import(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_wallet_import: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**CreateWeb3WalletImportResponse**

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

# **create_web3_wallet_sync**
> CreateWeb3WalletSyncResponse create_web3_wallet_sync(id)

Import a linked wallet's NFTs into inventory; archives ones that have left the wallet.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.create_web3_wallet_sync_response import CreateWeb3WalletSyncResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Import a linked wallet's NFTs into inventory; archives ones that have left the wallet.
        api_response = api_instance.create_web3_wallet_sync(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_wallet_sync: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**CreateWeb3WalletSyncResponse**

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

# **create_web3_wallet_verify**
> CreateWeb3WalletVerifyResponse create_web3_wallet_verify(create_web3_wallet_verify_request)

Finish linking a wallet with its signature over the challenge message.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.create_web3_wallet_verify_request import CreateWeb3WalletVerifyRequest
from crossly.model.web3.create_web3_wallet_verify_response import CreateWeb3WalletVerifyResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    create_web3_wallet_verify_request = CreateWeb3WalletVerifyRequest(
        wallet_id="wallet_id_example",
        signature="signature_example",
    ) # CreateWeb3WalletVerifyRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Finish linking a wallet with its signature over the challenge message.
        api_response = api_instance.create_web3_wallet_verify(create_web3_wallet_verify_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->create_web3_wallet_verify: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_web3_wallet_verify_request** | **CreateWeb3WalletVerifyRequest**|  |

### Return type

**CreateWeb3WalletVerifyResponse**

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

# **delete_web3_alert**
> OkResponse delete_web3_alert(id)

Delete a price alert.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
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
    api_instance = web3_api.Web3Api(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Delete a price alert.
        api_response = api_instance.delete_web3_alert(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->delete_web3_alert: %s\n" % e)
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

# **delete_web3_holder_perk**
> OkResponse delete_web3_holder_perk(id)

DEPRECATED: use /api/v1/discounts/holders/:id. Remove a Collection holders deal. Returns `{ ok }`.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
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
    api_instance = web3_api.Web3Api(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # DEPRECATED: use /api/v1/discounts/holders/:id. Remove a Collection holders deal. Returns `{ ok }`.
        api_response = api_instance.delete_web3_holder_perk(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->delete_web3_holder_perk: %s\n" % e)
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

# **delete_web3_launch**
> OkResponse delete_web3_launch(id)

Delete a launch draft that never went live. Returns `{ ok }`.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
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
    api_instance = web3_api.Web3Api(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Delete a launch draft that never went live. Returns `{ ok }`.
        api_response = api_instance.delete_web3_launch(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->delete_web3_launch: %s\n" % e)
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

# **delete_web3_launch_follow_creator**
> CreateWeb3LaunchFollowCreatorResponse delete_web3_launch_follow_creator(id)

Stop following the creator of a launch. Returns `{ following }`.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.create_web3_launch_follow_creator_response import CreateWeb3LaunchFollowCreatorResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Stop following the creator of a launch. Returns `{ following }`.
        api_response = api_instance.delete_web3_launch_follow_creator(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->delete_web3_launch_follow_creator: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**CreateWeb3LaunchFollowCreatorResponse**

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

# **delete_web3_launch_perk**
> OkResponse delete_web3_launch_perk(id)

Remove every collection perk of a launch. Returns `{ ok }`.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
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
    api_instance = web3_api.Web3Api(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Remove every collection perk of a launch. Returns `{ ok }`.
        api_response = api_instance.delete_web3_launch_perk(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->delete_web3_launch_perk: %s\n" % e)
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

# **delete_web3_marketplace_key**
> delete_web3_marketplace_key(marketplace)

Remove your own key for a marketplace; Crossly's key is used again.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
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
    api_instance = web3_api.Web3Api(api_client)
    marketplace = "opensea" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Remove your own key for a marketplace; Crossly's key is used again.
        api_instance.delete_web3_marketplace_key(marketplace)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->delete_web3_marketplace_key: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **marketplace** | **str**|  |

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

# **delete_web3_store_wallet**
> delete_web3_store_wallet(wallet_id)

Stop the store selling from a wallet (the wallet and its other stores are unaffected).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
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
    api_instance = web3_api.Web3Api(api_client)
    wallet_id = "walletId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Stop the store selling from a wallet (the wallet and its other stores are unaffected).
        api_instance.delete_web3_store_wallet(wallet_id)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->delete_web3_store_wallet: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **wallet_id** | **str**|  |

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

# **delete_web3_wallet**
> OkResponse delete_web3_wallet(id)

Unlink a wallet. Its NFTs stay in inventory but stop syncing.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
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
    api_instance = web3_api.Web3Api(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Unlink a wallet. Its NFTs stay in inventory but stop syncing.
        api_response = api_instance.delete_web3_wallet(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->delete_web3_wallet: %s\n" % e)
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

# **get_web3_auction**
> GetWeb3AuctionResponse get_web3_auction(chain, contract, token_id)

A token's live (or latest) auction: reserve, end, top bid, bid count and the minimum next bid.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.get_web3_auction_response import GetWeb3AuctionResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    chain = "chain_example" # str | 
    contract = "contract_example" # str | 
    token_id = "tokenId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # A token's live (or latest) auction: reserve, end, top bid, bid count and the minimum next bid.
        api_response = api_instance.get_web3_auction(chain, contract, token_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->get_web3_auction: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chain** | **str**|  |
 **contract** | **str**|  |
 **token_id** | **str**|  |

### Return type

**GetWeb3AuctionResponse**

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

# **get_web3_balance**
> GetWeb3BalanceResponse get_web3_balance()

Every CBX you have, in one read, with the three balances kept apart.

`credit`: EARNED (withdrawable once matured; `withdrawableBaseUnits` is earned minus anything staked) and GRANTED (in-platform spend only, never withdrawable). `connected`: headroom on your connected-wallet delegation, a ceiling on what Crossly may pull, never a balance. `wallets`: each linked wallet with its own on-chain CBX (`status` read / not_solana / not_live / unavailable). `totals.allBaseUnits` is credit + wallets and never adds the delegation headroom. Amounts are base-unit strings (`decimals`).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.get_web3_balance_response import GetWeb3BalanceResponse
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
    api_instance = web3_api.Web3Api(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Every CBX you have, in one read, with the three balances kept apart.
        api_response = api_instance.get_web3_balance()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->get_web3_balance: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetWeb3BalanceResponse**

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

# **get_web3_browse**
> GetWeb3BrowseResponse get_web3_browse()

The Web3 directory's categories and chains, with how many collections each holds.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.get_web3_browse_response import GetWeb3BrowseResponse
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
    api_instance = web3_api.Web3Api(api_client)
    chain = "ethereum" # str |  (optional)
    category = "pfps" # str |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # The Web3 directory's categories and chains, with how many collections each holds.
        api_response = api_instance.get_web3_browse(chain=chain, category=category)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->get_web3_browse: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chain** | **str**|  | [optional]
 **category** | **str**|  | [optional]

### Return type

**GetWeb3BrowseResponse**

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

# **get_web3_collection**
> GetWeb3CollectionResponse get_web3_collection(chain, contract)

A collection: metadata and Crossly stats (floor, listed, volume, best collection offer).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.get_web3_collection_response import GetWeb3CollectionResponse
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
    api_instance = web3_api.Web3Api(api_client)
    chain = "chain_example" # str | 
    contract = "contract_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # A collection: metadata and Crossly stats (floor, listed, volume, best collection offer).
        api_response = api_instance.get_web3_collection(chain, contract)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->get_web3_collection: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chain** | **str**|  |
 **contract** | **str**|  |

### Return type

**GetWeb3CollectionResponse**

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

# **get_web3_collection_depth**
> GetWeb3CollectionDepthResponse get_web3_collection_depth(chain, contract)

A collection's Crossly order book by price level — asks cheapest first, bids dearest first, with running totals — and the floor of every trait value.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.get_web3_collection_depth_response import GetWeb3CollectionDepthResponse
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
    api_instance = web3_api.Web3Api(api_client)
    chain = "chain_example" # str | 
    contract = "contract_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # A collection's Crossly order book by price level — asks cheapest first, bids dearest first, with running totals — and the floor of every trait value.
        api_response = api_instance.get_web3_collection_depth(chain, contract)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->get_web3_collection_depth: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chain** | **str**|  |
 **contract** | **str**|  |

### Return type

**GetWeb3CollectionDepthResponse**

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

# **get_web3_collection_insight**
> GetWeb3CollectionInsightResponse get_web3_collection_insight(chain, contract)

On-chain insights for a collection: holders, trait counts across the whole collection, recent transfers and a 30-day activity series.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.get_web3_collection_insight_response import GetWeb3CollectionInsightResponse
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
    api_instance = web3_api.Web3Api(api_client)
    chain = "chain_example" # str | 
    contract = "contract_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # On-chain insights for a collection: holders, trait counts across the whole collection, recent transfers and a 30-day activity series.
        api_response = api_instance.get_web3_collection_insight(chain, contract)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->get_web3_collection_insight: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chain** | **str**|  |
 **contract** | **str**|  |

### Return type

**GetWeb3CollectionInsightResponse**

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

# **get_web3_collection_item**
> GetWeb3CollectionItemResponse get_web3_collection_item(chain, contract)

A collection's NFTs: filter by traits (repeat trait=Type:Value; OR within a type, AND across), search by name or token id, sort by id, rarity or Crossly price. Whole-collection once indexed.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.get_web3_collection_item_response import GetWeb3CollectionItemResponse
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
    api_instance = web3_api.Web3Api(api_client)
    chain = "chain_example" # str | 
    contract = "contract_example" # str | 
    offset = 3.14 # float |  (optional)
    limit = 3.14 # float |  (optional)
    q = "q_example" # str |  (optional)
    sort = "id" # str |  (optional)
    trait = "trait_example" # str |  (optional)
    listed = True # bool |  (optional)
    page_key = "pageKey_example" # str |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # A collection's NFTs: filter by traits (repeat trait=Type:Value; OR within a type, AND across), search by name or token id, sort by id, rarity or Crossly price. Whole-collection once indexed.
        api_response = api_instance.get_web3_collection_item(chain, contract)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->get_web3_collection_item: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # A collection's NFTs: filter by traits (repeat trait=Type:Value; OR within a type, AND across), search by name or token id, sort by id, rarity or Crossly price. Whole-collection once indexed.
        api_response = api_instance.get_web3_collection_item(chain, contract, offset=offset, limit=limit, q=q, sort=sort, trait=trait, listed=listed, page_key=page_key)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->get_web3_collection_item: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chain** | **str**|  |
 **contract** | **str**|  |
 **offset** | **float**|  | [optional]
 **limit** | **float**|  | [optional]
 **q** | **str**|  | [optional]
 **sort** | **str**|  | [optional]
 **trait** | **str**|  | [optional]
 **listed** | **bool**|  | [optional]
 **page_key** | **str**|  | [optional]

### Return type

**GetWeb3CollectionItemResponse**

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

# **get_web3_collection_trait**
> GetWeb3CollectionTraitResponse get_web3_collection_trait(chain, contract)

Every trait type and value in a collection, with how many tokens have each.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.get_web3_collection_trait_response import GetWeb3CollectionTraitResponse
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
    api_instance = web3_api.Web3Api(api_client)
    chain = "chain_example" # str | 
    contract = "contract_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Every trait type and value in a collection, with how many tokens have each.
        api_response = api_instance.get_web3_collection_trait(chain, contract)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->get_web3_collection_trait: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chain** | **str**|  |
 **contract** | **str**|  |

### Return type

**GetWeb3CollectionTraitResponse**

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

# **get_web3_collection_trait_token**
> GetWeb3CollectionTraitTokenResponse get_web3_collection_trait_token(chain, contract, type, value)

Token ids in a collection with one trait — what a trait offer commits to.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.get_web3_collection_trait_token_response import GetWeb3CollectionTraitTokenResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    chain = "chain_example" # str | 
    contract = "contract_example" # str | 
    type = "type_example" # str | 
    value = "value_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Token ids in a collection with one trait — what a trait offer commits to.
        api_response = api_instance.get_web3_collection_trait_token(chain, contract, type, value)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->get_web3_collection_trait_token: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chain** | **str**|  |
 **contract** | **str**|  |
 **type** | **str**|  |
 **value** | **str**|  |

### Return type

**GetWeb3CollectionTraitTokenResponse**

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

# **get_web3_collector**
> GetWeb3CollectorResponse get_web3_collector()

Your collector perks: how many different NFTs you bought through Crossly, your Collector pin tier, relist rewards paid, and each NFT you still hold with the Bought on Crossly mark.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.get_web3_collector_response import GetWeb3CollectorResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your collector perks: how many different NFTs you bought through Crossly, your Collector pin tier, relist rewards paid, and each NFT you still hold with the Bought on Crossly mark.
        api_response = api_instance.get_web3_collector()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->get_web3_collector: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetWeb3CollectorResponse**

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

# **get_web3_creator**
> GetWeb3CreatorResponse get_web3_creator(chain, contract)

A collection’s creator dashboard: sales by marketplace and day, estimated royalties, holders, and for a launch the mint revenue and what is waiting to be withdrawn (wei of the chain’s native currency).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.get_web3_creator_response import GetWeb3CreatorResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    chain = "chain_example" # str | 
    contract = "contract_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # A collection’s creator dashboard: sales by marketplace and day, estimated royalties, holders, and for a launch the mint revenue and what is waiting to be withdrawn (wei of the chain’s native currency).
        api_response = api_instance.get_web3_creator(chain, contract)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->get_web3_creator: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chain** | **str**|  |
 **contract** | **str**|  |

### Return type

**GetWeb3CreatorResponse**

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

# **get_web3_crosslist_quote**
> GetWeb3CrosslistQuoteResponse get_web3_crosslist_quote(chain, contract, token_id)

Each marketplace's terms for listing a token: Crossly fee, OpenSea required fees and zone, Tensor availability.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.get_web3_crosslist_quote_response import GetWeb3CrosslistQuoteResponse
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
    api_instance = web3_api.Web3Api(api_client)
    chain = "ethereum" # str | 
    contract = "contract_example" # str | 
    token_id = "tokenId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Each marketplace's terms for listing a token: Crossly fee, OpenSea required fees and zone, Tensor availability.
        api_response = api_instance.get_web3_crosslist_quote(chain, contract, token_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->get_web3_crosslist_quote: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chain** | **str**|  |
 **contract** | **str**|  |
 **token_id** | **str**|  |

### Return type

**GetWeb3CrosslistQuoteResponse**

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

# **get_web3_featured**
> GetWeb3FeaturedResponse get_web3_featured()

The NFT home's featured collections: chosen by Crossly, else the hottest.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.get_web3_featured_response import GetWeb3FeaturedResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # The NFT home's featured collections: chosen by Crossly, else the hottest.
        api_response = api_instance.get_web3_featured()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->get_web3_featured: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetWeb3FeaturedResponse**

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

# **get_web3_inventory**
> GetWeb3InventoryResponse get_web3_inventory(item_id)

The NFT behind an inventory item: its token, wallet, and open listings on every marketplace (null if it is not an NFT).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.get_web3_inventory_response import GetWeb3InventoryResponse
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
    api_instance = web3_api.Web3Api(api_client)
    item_id = "itemId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # The NFT behind an inventory item: its token, wallet, and open listings on every marketplace (null if it is not an NFT).
        api_response = api_instance.get_web3_inventory(item_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->get_web3_inventory: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **item_id** | **str**|  |

### Return type

**GetWeb3InventoryResponse**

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

# **get_web3_launch_allowlist_root_tx**
> GetWeb3LaunchAllowlistRootTxResponse get_web3_launch_allowlist_root_tx(id)

The setAllowlistRoot transaction for the allowlist Crossly holds (EVM, live): `{ chain, from, to, data }`.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.get_web3_launch_allowlist_root_tx_response import GetWeb3LaunchAllowlistRootTxResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # The setAllowlistRoot transaction for the allowlist Crossly holds (EVM, live): `{ chain, from, to, data }`.
        api_response = api_instance.get_web3_launch_allowlist_root_tx(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->get_web3_launch_allowlist_root_tx: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetWeb3LaunchAllowlistRootTxResponse**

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

# **get_web3_launch_deploy_tx**
> GetWeb3LaunchDeployTxResponse get_web3_launch_deploy_tx(id)

The contract-creation transaction for the draft: send it from the owner wallet, then confirm it. Returns `{ chain, from, data }`.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.get_web3_launch_deploy_tx_response import GetWeb3LaunchDeployTxResponse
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
    api_instance = web3_api.Web3Api(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # The contract-creation transaction for the draft: send it from the owner wallet, then confirm it. Returns `{ chain, from, data }`.
        api_response = api_instance.get_web3_launch_deploy_tx(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->get_web3_launch_deploy_tx: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetWeb3LaunchDeployTxResponse**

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

# **get_web3_launch_stat**
> GetWeb3LaunchStatResponse get_web3_launch_stat(id)

A launch’s phase timeline, mint progress, proceeds (gross, Crossly’s cut, yours; airdrops excluded), allowlist and art counts, and recent mints.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.get_web3_launch_stat_response import GetWeb3LaunchStatResponse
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
    api_instance = web3_api.Web3Api(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # A launch’s phase timeline, mint progress, proceeds (gross, Crossly’s cut, yours; airdrops excluded), allowlist and art counts, and recent mints.
        api_response = api_instance.get_web3_launch_stat(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->get_web3_launch_stat: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetWeb3LaunchStatResponse**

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

# **get_web3_launch_tool**
> GetWeb3LaunchToolResponse get_web3_launch_tool(id)

A launch’s creator tools: allowlist size and root (and whether the contract has it yet), uploaded art and reveal, supply minted.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.get_web3_launch_tool_response import GetWeb3LaunchToolResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # A launch’s creator tools: allowlist size and root (and whether the contract has it yet), uploaded art and reveal, supply minted.
        api_response = api_instance.get_web3_launch_tool(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->get_web3_launch_tool: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetWeb3LaunchToolResponse**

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

# **get_web3_order_fulfillment**
> GetWeb3OrderFulfillmentResponse get_web3_order_fulfillment(chain, hash)

The signed order a taker passes to Seaport, after re-checking it can still fill.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.get_web3_order_fulfillment_response import GetWeb3OrderFulfillmentResponse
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
    api_instance = web3_api.Web3Api(api_client)
    chain = "chain_example" # str | 
    hash = "hash_example" # str | 
    token_id = "tokenId_example" # str |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # The signed order a taker passes to Seaport, after re-checking it can still fill.
        api_response = api_instance.get_web3_order_fulfillment(chain, hash)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->get_web3_order_fulfillment: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # The signed order a taker passes to Seaport, after re-checking it can still fill.
        api_response = api_instance.get_web3_order_fulfillment(chain, hash, token_id=token_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->get_web3_order_fulfillment: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chain** | **str**|  |
 **hash** | **str**|  |
 **token_id** | **str**|  | [optional]

### Return type

**GetWeb3OrderFulfillmentResponse**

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

# **get_web3_phygital**
> GetWeb3PhygitalResponse get_web3_phygital(chain, contract, token_id)

A token's phygital: the physical item it can be redeemed for, and whether it has been.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.get_web3_phygital_response import GetWeb3PhygitalResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    chain = "chain_example" # str | 
    contract = "contract_example" # str | 
    token_id = "tokenId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # A token's phygital: the physical item it can be redeemed for, and whether it has been.
        api_response = api_instance.get_web3_phygital(chain, contract, token_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->get_web3_phygital: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chain** | **str**|  |
 **contract** | **str**|  |
 **token_id** | **str**|  |

### Return type

**GetWeb3PhygitalResponse**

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

# **get_web3_phygital2**
> GetWeb3Phygital2Response get_web3_phygital2()

Phygitals you linked (with each redemption and its shipping address) and ones you redeemed.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.get_web3_phygital2_response import GetWeb3Phygital2Response
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Phygitals you linked (with each redemption and its shipping address) and ones you redeemed.
        api_response = api_instance.get_web3_phygital2()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->get_web3_phygital2: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetWeb3Phygital2Response**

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

# **get_web3_portfolio**
> GetWeb3PortfolioResponse get_web3_portfolio()

Your NFTs with value (Crossly floor, else recent sales) and cost (what a linked wallet paid), realised sales, and USD totals at each day’s coin price.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.get_web3_portfolio_response import GetWeb3PortfolioResponse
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
    api_instance = web3_api.Web3Api(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your NFTs with value (Crossly floor, else recent sales) and cost (what a linked wallet paid), realised sales, and USD totals at each day’s coin price.
        api_response = api_instance.get_web3_portfolio()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->get_web3_portfolio: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetWeb3PortfolioResponse**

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

# **get_web3_portfolio_tax**
> GetWeb3PortfolioTaxResponse get_web3_portfolio_tax(year)

One calendar year of NFT disposals from your linked wallets as CSV text: acquired, sold, proceeds, cost basis, gain (coin and USD).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.get_web3_portfolio_tax_response import GetWeb3PortfolioTaxResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    year = 3.14 # float | 

    # example passing only required values which don't have defaults set
    try:
        # One calendar year of NFT disposals from your linked wallets as CSV text: acquired, sold, proceeds, cost basis, gain (coin and USD).
        api_response = api_instance.get_web3_portfolio_tax(year)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->get_web3_portfolio_tax: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **year** | **float**|  |

### Return type

**GetWeb3PortfolioTaxResponse**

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

# **get_web3_profile**
> GetWeb3ProfileResponse get_web3_profile(address)

A wallet's public profile: NFTs held, open Crossly listings, and activity.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.get_web3_profile_response import GetWeb3ProfileResponse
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
    api_instance = web3_api.Web3Api(api_client)
    address = "address_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # A wallet's public profile: NFTs held, open Crossly listings, and activity.
        api_response = api_instance.get_web3_profile(address)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->get_web3_profile: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**|  |

### Return type

**GetWeb3ProfileResponse**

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

# **get_web3_resolve**
> GetWeb3ResolveResponse get_web3_resolve(chain, slug)

A collection's chain and contract from its readable URL slug (e.g. eth / boredapeyachtclub).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.get_web3_resolve_response import GetWeb3ResolveResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    chain = "chain_example" # str | 
    slug = "slug_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # A collection's chain and contract from its readable URL slug (e.g. eth / boredapeyachtclub).
        api_response = api_instance.get_web3_resolve(chain, slug)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->get_web3_resolve: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chain** | **str**|  |
 **slug** | **str**|  |

### Return type

**GetWeb3ResolveResponse**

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

# **get_web3_solana_collection_tensor_bid**
> GetWeb3SolanaCollectionTensorBidResponse get_web3_solana_collection_tensor_bid(collection)

A Solana collection’s Tensor bids (collection-wide and by trait), best first; price in lamports. Needs your Tensor key.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.get_web3_solana_collection_tensor_bid_response import GetWeb3SolanaCollectionTensorBidResponse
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
    api_instance = web3_api.Web3Api(api_client)
    collection = "collection_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # A Solana collection’s Tensor bids (collection-wide and by trait), best first; price in lamports. Needs your Tensor key.
        api_response = api_instance.get_web3_solana_collection_tensor_bid(collection)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->get_web3_solana_collection_tensor_bid: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **collection** | **str**|  |

### Return type

**GetWeb3SolanaCollectionTensorBidResponse**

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

# **get_web3_staking**
> GetWeb3StakingResponse get_web3_staking()

Your CBX stake: what is locked, its tier, the tier ladder and your past positions.

A stake locks EARNED CBX; it moves nothing and pays no yield. Each tier buys a withdrawal-fee discount and an earn-rate boost on future purchases, and has a cooldown before an unstake releases.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.get_web3_staking_response import GetWeb3StakingResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your CBX stake: what is locked, its tier, the tier ladder and your past positions.
        api_response = api_instance.get_web3_staking()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->get_web3_staking: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetWeb3StakingResponse**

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

# **get_web3_store_wallet_holding**
> GetWeb3WalletHoldingResponse get_web3_store_wallet_holding(wallet_id)

What a store wallet holds (chain + contract + token id), each marked in-inventory or not.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.get_web3_wallet_holding_response import GetWeb3WalletHoldingResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    wallet_id = "walletId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # What a store wallet holds (chain + contract + token id), each marked in-inventory or not.
        api_response = api_instance.get_web3_store_wallet_holding(wallet_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->get_web3_store_wallet_holding: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **wallet_id** | **str**|  |

### Return type

**GetWeb3WalletHoldingResponse**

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

# **get_web3_store_wallet_nft**
> GetWeb3StoreWalletNftResponse get_web3_store_wallet_nft()

The store's Crossly NFTs: plots (deeds and leases), streets its owner founded and vault receipt tokens in its wallets, with the wallets a plot purchase and a receipt export use.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.get_web3_store_wallet_nft_response import GetWeb3StoreWalletNftResponse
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
    api_instance = web3_api.Web3Api(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # The store's Crossly NFTs: plots (deeds and leases), streets its owner founded and vault receipt tokens in its wallets, with the wallets a plot purchase and a receipt export use.
        api_response = api_instance.get_web3_store_wallet_nft()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->get_web3_store_wallet_nft: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetWeb3StoreWalletNftResponse**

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

# **get_web3_token**
> GetWeb3TokenResponse get_web3_token(chain, contract, token_id)

One NFT: metadata, traits, owner, open listings and offers, activity.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.get_web3_token_response import GetWeb3TokenResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    chain = "chain_example" # str | 
    contract = "contract_example" # str | 
    token_id = "tokenId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # One NFT: metadata, traits, owner, open listings and offers, activity.
        api_response = api_instance.get_web3_token(chain, contract, token_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->get_web3_token: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chain** | **str**|  |
 **contract** | **str**|  |
 **token_id** | **str**|  |

### Return type

**GetWeb3TokenResponse**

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

# **get_web3_wallet_holding**
> GetWeb3WalletHoldingResponse get_web3_wallet_holding(id)

What a linked wallet holds right now, each NFT marked `inInventory` or not. Reads the chain; writes nothing.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.get_web3_wallet_holding_response import GetWeb3WalletHoldingResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # What a linked wallet holds right now, each NFT marked `inInventory` or not. Reads the chain; writes nothing.
        api_response = api_instance.get_web3_wallet_holding(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->get_web3_wallet_holding: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**GetWeb3WalletHoldingResponse**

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

# **list_web3_activity**
> ListWeb3ActivityResponse list_web3_activity()

Listings, offers, sales and cancels in the Crossly book, newest first.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.list_web3_activity_response import ListWeb3ActivityResponse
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
    api_instance = web3_api.Web3Api(api_client)
    chain = "ethereum" # str |  (optional)
    contract = "contract_example" # str |  (optional)
    token_id = "tokenId_example" # str |  (optional)
    limit = 3.14 # float |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Listings, offers, sales and cancels in the Crossly book, newest first.
        api_response = api_instance.list_web3_activity(chain=chain, contract=contract, token_id=token_id, limit=limit)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->list_web3_activity: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chain** | **str**|  | [optional]
 **contract** | **str**|  | [optional]
 **token_id** | **str**|  | [optional]
 **limit** | **float**|  | [optional]

### Return type

**ListWeb3ActivityResponse**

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

# **list_web3_alerts**
> ListWeb3AlertsResponse list_web3_alerts()

Your NFT price alerts, with the cheapest open Crossly listing each one covers now.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.list_web3_alerts_response import ListWeb3AlertsResponse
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
    api_instance = web3_api.Web3Api(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your NFT price alerts, with the cheapest open Crossly listing each one covers now.
        api_response = api_instance.list_web3_alerts()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->list_web3_alerts: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListWeb3AlertsResponse**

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

# **list_web3_approvals**
> ListWeb3ApprovalsResponse list_web3_approvals()

Your collections the OpenSea conduit is approved to move, per linked wallet.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.list_web3_approvals_response import ListWeb3ApprovalsResponse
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
    api_instance = web3_api.Web3Api(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your collections the OpenSea conduit is approved to move, per linked wallet.
        api_response = api_instance.list_web3_approvals()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->list_web3_approvals: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListWeb3ApprovalsResponse**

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

# **list_web3_auctions**
> ListWeb3AuctionsResponse list_web3_auctions()

Live English auctions on the Crossly book, ending soonest first, each with its top bid and the least the next bid can be.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.list_web3_auctions_response import ListWeb3AuctionsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    chain = "ethereum" # str |  (optional)
    limit = 3.14 # float |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Live English auctions on the Crossly book, ending soonest first, each with its top bid and the least the next bid can be.
        api_response = api_instance.list_web3_auctions(chain=chain, limit=limit)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->list_web3_auctions: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chain** | **str**|  | [optional]
 **limit** | **float**|  | [optional]

### Return type

**ListWeb3AuctionsResponse**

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

# **list_web3_browse_collections**
> ListWeb3BrowseCollectionsResponse list_web3_browse_collections()

Browse NFT collections by chain, category and name; sort hot (Crossly sales, listings, favourites), new, volume, floor or name.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.list_web3_browse_collections_response import ListWeb3BrowseCollectionsResponse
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
    api_instance = web3_api.Web3Api(api_client)
    chain = "ethereum" # str |  (optional)
    category = "pfps" # str |  (optional)
    q = "q_example" # str |  (optional)
    sort = "name" # str |  (optional)
    listed = True # bool |  (optional)
    verified = True # bool |  (optional)
    floor_min = "floorMin_example" # str | Floor range in the chosen chain's native coin, e.g. 0.5 (ETH); ignored without a chain. (optional)
    floor_max = "floorMax_example" # str |  (optional)
    limit = 3.14 # float |  (optional)
    offset = 3.14 # float |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Browse NFT collections by chain, category and name; sort hot (Crossly sales, listings, favourites), new, volume, floor or name.
        api_response = api_instance.list_web3_browse_collections(chain=chain, category=category, q=q, sort=sort, listed=listed, verified=verified, floor_min=floor_min, floor_max=floor_max, limit=limit, offset=offset)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->list_web3_browse_collections: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chain** | **str**|  | [optional]
 **category** | **str**|  | [optional]
 **q** | **str**|  | [optional]
 **sort** | **str**|  | [optional]
 **listed** | **bool**|  | [optional]
 **verified** | **bool**|  | [optional]
 **floor_min** | **str**| Floor range in the chosen chain&#39;s native coin, e.g. 0.5 (ETH); ignored without a chain. | [optional]
 **floor_max** | **str**|  | [optional]
 **limit** | **float**|  | [optional]
 **offset** | **float**|  | [optional]

### Return type

**ListWeb3BrowseCollectionsResponse**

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

# **list_web3_browse_tokens**
> ListWeb3BrowseTokensResponse list_web3_browse_tokens()

Hot NFTs: what is for sale on Crossly first, then tokens from the hottest collections.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.list_web3_browse_tokens_response import ListWeb3BrowseTokensResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    chain = "ethereum" # str |  (optional)
    category = "pfps" # str |  (optional)
    limit = 3.14 # float |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Hot NFTs: what is for sale on Crossly first, then tokens from the hottest collections.
        api_response = api_instance.list_web3_browse_tokens(chain=chain, category=category, limit=limit)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->list_web3_browse_tokens: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chain** | **str**|  | [optional]
 **category** | **str**|  | [optional]
 **limit** | **float**|  | [optional]

### Return type

**ListWeb3BrowseTokensResponse**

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

# **list_web3_bundles**
> ListWeb3BundlesResponse list_web3_bundles()

Open bundle listings (2–30 NFTs for one price), newest first, by chain or by a contract any item is from.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.list_web3_bundles_response import ListWeb3BundlesResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    chain = "ethereum" # str |  (optional)
    contract = "contract_example" # str |  (optional)
    limit = 3.14 # float |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Open bundle listings (2–30 NFTs for one price), newest first, by chain or by a contract any item is from.
        api_response = api_instance.list_web3_bundles(chain=chain, contract=contract, limit=limit)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->list_web3_bundles: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chain** | **str**|  | [optional]
 **contract** | **str**|  | [optional]
 **limit** | **float**|  | [optional]

### Return type

**ListWeb3BundlesResponse**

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

# **list_web3_collection_history**
> ListWeb3CollectionHistoryResponse list_web3_collection_history(chain, contract)

Daily floor, sales, volume, holders and listed count for a collection, oldest first (up to 365 days).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.list_web3_collection_history_response import ListWeb3CollectionHistoryResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    chain = "chain_example" # str | 
    contract = "contract_example" # str | 
    days = 3.14 # float |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Daily floor, sales, volume, holders and listed count for a collection, oldest first (up to 365 days).
        api_response = api_instance.list_web3_collection_history(chain, contract)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->list_web3_collection_history: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Daily floor, sales, volume, holders and listed count for a collection, oldest first (up to 365 days).
        api_response = api_instance.list_web3_collection_history(chain, contract, days=days)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->list_web3_collection_history: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chain** | **str**|  |
 **contract** | **str**|  |
 **days** | **float**|  | [optional]

### Return type

**ListWeb3CollectionHistoryResponse**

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

# **list_web3_collections**
> ListWeb3CollectionsResponse list_web3_collections()

Collections ranked by 30-day Crossly volume, with floor and listed count.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.list_web3_collections_response import ListWeb3CollectionsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    chain = "ethereum" # str |  (optional)
    limit = 3.14 # float |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Collections ranked by 30-day Crossly volume, with floor and listed count.
        api_response = api_instance.list_web3_collections(chain=chain, limit=limit)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->list_web3_collections: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chain** | **str**|  | [optional]
 **limit** | **float**|  | [optional]

### Return type

**ListWeb3CollectionsResponse**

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

# **list_web3_creator_collections**
> ListWeb3CreatorCollectionsResponse list_web3_creator_collections()

Collections you are the creator of: your launches, and contracts you claimed by owning them.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.list_web3_creator_collections_response import ListWeb3CreatorCollectionsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Collections you are the creator of: your launches, and contracts you claimed by owning them.
        api_response = api_instance.list_web3_creator_collections()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->list_web3_creator_collections: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListWeb3CreatorCollectionsResponse**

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

# **list_web3_drops**
> ListWeb3DropsResponse list_web3_drops()

Upcoming and live NFT drops (curated mints on the creator's own page), soonest first, with whether you asked to be reminded.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.list_web3_drops_response import ListWeb3DropsResponse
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
    api_instance = web3_api.Web3Api(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Upcoming and live NFT drops (curated mints on the creator's own page), soonest first, with whether you asked to be reminded.
        api_response = api_instance.list_web3_drops()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->list_web3_drops: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListWeb3DropsResponse**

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

# **list_web3_holder_perks**
> ListWeb3HolderPerksResponse list_web3_holder_perks()

DEPRECATED: use /api/v1/discounts/holders. Your Collection holders deals in the old holder-perk shape, best first.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.list_web3_holder_perks_response import ListWeb3HolderPerksResponse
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
    api_instance = web3_api.Web3Api(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # DEPRECATED: use /api/v1/discounts/holders. Your Collection holders deals in the old holder-perk shape, best first.
        api_response = api_instance.list_web3_holder_perks()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->list_web3_holder_perks: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListWeb3HolderPerksResponse**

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

# **list_web3_launch_perks**
> ListWeb3LaunchPerksResponse list_web3_launch_perks(id)

The perks holders of this launch’s collection get (percent off your shop, early drop access, a World item, a loyalty tier, live early entry, an event ticket).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.list_web3_launch_perks_response import ListWeb3LaunchPerksResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # The perks holders of this launch’s collection get (percent off your shop, early drop access, a World item, a loyalty tier, live early entry, an event ticket).
        api_response = api_instance.list_web3_launch_perks(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->list_web3_launch_perks: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**ListWeb3LaunchPerksResponse**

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

# **list_web3_launches**
> ListWeb3LaunchesResponse list_web3_launches()

Your launchpad collections (drafts and live), newest first, with minted count and phase.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.list_web3_launches_response import ListWeb3LaunchesResponse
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
    api_instance = web3_api.Web3Api(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your launchpad collections (drafts and live), newest first, with minted count and phase.
        api_response = api_instance.list_web3_launches()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->list_web3_launches: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListWeb3LaunchesResponse**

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

# **list_web3_listings**
> ListWeb3ListingsResponse list_web3_listings()

Open NFT listings in the Crossly book — the cheapest per token.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.list_web3_listings_response import ListWeb3ListingsResponse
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
    api_instance = web3_api.Web3Api(api_client)
    page = 3.14 # float |  (optional)
    limit = 3.14 # float |  (optional)
    chain = "ethereum" # str |  (optional)
    contract = "contract_example" # str |  (optional)
    sort = "price_asc" # str |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Open NFT listings in the Crossly book — the cheapest per token.
        api_response = api_instance.list_web3_listings(page=page, limit=limit, chain=chain, contract=contract, sort=sort)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->list_web3_listings: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **page** | **float**|  | [optional]
 **limit** | **float**|  | [optional]
 **chain** | **str**|  | [optional]
 **contract** | **str**|  | [optional]
 **sort** | **str**|  | [optional]

### Return type

**ListWeb3ListingsResponse**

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

# **list_web3_marketplace_keys**
> ListWeb3MarketplaceKeysResponse list_web3_marketplace_keys()

Your own marketplace API keys (last four characters only) and whether Crossly's key covers each marketplace.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.list_web3_marketplace_keys_response import ListWeb3MarketplaceKeysResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your own marketplace API keys (last four characters only) and whether Crossly's key covers each marketplace.
        api_response = api_instance.list_web3_marketplace_keys()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->list_web3_marketplace_keys: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListWeb3MarketplaceKeysResponse**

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

# **list_web3_nfts**
> ListWeb3NftsResponse list_web3_nfts()

List the NFTs in your inventory, imported from your linked wallets.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.list_web3_nfts_response import ListWeb3NftsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    chain = "ethereum" # str |  (optional)
    wallet_id = "walletId_example" # str |  (optional)
    page = 1 # int |  (optional)
    limit = 1 # int |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # List the NFTs in your inventory, imported from your linked wallets.
        api_response = api_instance.list_web3_nfts(chain=chain, wallet_id=wallet_id, page=page, limit=limit)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->list_web3_nfts: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chain** | **str**|  | [optional]
 **wallet_id** | **str**|  | [optional]
 **page** | **int**|  | [optional]
 **limit** | **int**|  | [optional]

### Return type

**ListWeb3NftsResponse**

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

# **list_web3_orders**
> ListWeb3OrdersResponse list_web3_orders()

Your orders in the Crossly book (listings and offers), any status. With X-Storefront-Id: that store's listings (offers always).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.list_web3_orders_response import ListWeb3OrdersResponse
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
    api_instance = web3_api.Web3Api(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your orders in the Crossly book (listings and offers), any status. With X-Storefront-Id: that store's listings (offers always).
        api_response = api_instance.list_web3_orders()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->list_web3_orders: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListWeb3OrdersResponse**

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

# **list_web3_purchases**
> ListWeb3PurchasesResponse list_web3_purchases()

NFTs your linked wallets bought — on Crossly or any marketplace the chain feed saw — newest first, with price and whether you still hold each.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.list_web3_purchases_response import ListWeb3PurchasesResponse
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
    api_instance = web3_api.Web3Api(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # NFTs your linked wallets bought — on Crossly or any marketplace the chain feed saw — newest first, with price and whether you still hold each.
        api_response = api_instance.list_web3_purchases()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->list_web3_purchases: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListWeb3PurchasesResponse**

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

# **list_web3_rankings**
> ListWeb3RankingsResponse list_web3_rankings()

Collections by sales volume over 24h, 7d or 30d, in one coin: the ETH chains together, or Polygon / Solana on their own.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.list_web3_rankings_response import ListWeb3RankingsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    window = "24h" # str |  (optional)
    chain = "ethereum" # str |  (optional)
    category = "pfps" # str |  (optional)
    limit = 3.14 # float |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Collections by sales volume over 24h, 7d or 30d, in one coin: the ETH chains together, or Polygon / Solana on their own.
        api_response = api_instance.list_web3_rankings(window=window, chain=chain, category=category, limit=limit)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->list_web3_rankings: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **window** | **str**|  | [optional]
 **chain** | **str**|  | [optional]
 **category** | **str**|  | [optional]
 **limit** | **float**|  | [optional]

### Return type

**ListWeb3RankingsResponse**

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

# **list_web3_reserved**
> ListWeb3BundlesResponse list_web3_reserved()

Private listings reserved for one of your linked wallets — only you can see or buy them.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.list_web3_bundles_response import ListWeb3BundlesResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Private listings reserved for one of your linked wallets — only you can see or buy them.
        api_response = api_instance.list_web3_reserved()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->list_web3_reserved: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListWeb3BundlesResponse**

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

# **list_web3_sales**
> ListWeb3SalesResponse list_web3_sales()

The latest NFT sales across the directory, from the chain (Seaport and Blur) and the Crossly book, newest first; page with `before`.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.list_web3_sales_response import ListWeb3SalesResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    chain = "ethereum" # str |  (optional)
    category = "pfps" # str |  (optional)
    limit = 3.14 # float |  (optional)
    before = "before_example" # str |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # The latest NFT sales across the directory, from the chain (Seaport and Blur) and the Crossly book, newest first; page with `before`.
        api_response = api_instance.list_web3_sales(chain=chain, category=category, limit=limit, before=before)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->list_web3_sales: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chain** | **str**|  | [optional]
 **category** | **str**|  | [optional]
 **limit** | **float**|  | [optional]
 **before** | **str**|  | [optional]

### Return type

**ListWeb3SalesResponse**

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

# **list_web3_search**
> ListWeb3SearchResponse list_web3_search(q)

Find collections by contract address (every chain) or by name.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.list_web3_search_response import ListWeb3SearchResponse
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
    api_instance = web3_api.Web3Api(api_client)
    q = "q_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Find collections by contract address (every chain) or by name.
        api_response = api_instance.list_web3_search(q)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->list_web3_search: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **q** | **str**|  |

### Return type

**ListWeb3SearchResponse**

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

# **list_web3_search_tokens**
> ListWeb3SearchTokensResponse list_web3_search_tokens(q)

Find tokens by collection name and number: 'pudgy 42', 'Bored Ape #1234'.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.list_web3_search_tokens_response import ListWeb3SearchTokensResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    q = "q_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Find tokens by collection name and number: 'pudgy 42', 'Bored Ape #1234'.
        api_response = api_instance.list_web3_search_tokens(q)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->list_web3_search_tokens: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **q** | **str**|  |

### Return type

**ListWeb3SearchTokensResponse**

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

# **list_web3_store_wallet_balances**
> ListWeb3StoreWalletBalancesResponse list_web3_store_wallet_balances()

The native-coin balance (SOL, ETH, POL, …) of each of the store's selling wallets, read on chain.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.list_web3_store_wallet_balances_response import ListWeb3StoreWalletBalancesResponse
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
    api_instance = web3_api.Web3Api(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # The native-coin balance (SOL, ETH, POL, …) of each of the store's selling wallets, read on chain.
        api_response = api_instance.list_web3_store_wallet_balances()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->list_web3_store_wallet_balances: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListWeb3StoreWalletBalancesResponse**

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

# **list_web3_store_wallet_marketplaces**
> ListWeb3StoreWalletMarketplacesResponse list_web3_store_wallet_marketplaces()

Each NFT marketplace's status for this store: Live only with a usable API key AND a verified store wallet of its network switched on for it. `keyMode` is `crossly` (Crossly's key, nothing to set up) or `own_key` (connect your own key).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.list_web3_store_wallet_marketplaces_response import ListWeb3StoreWalletMarketplacesResponse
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
    api_instance = web3_api.Web3Api(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Each NFT marketplace's status for this store: Live only with a usable API key AND a verified store wallet of its network switched on for it. `keyMode` is `crossly` (Crossly's key, nothing to set up) or `own_key` (connect your own key).
        api_response = api_instance.list_web3_store_wallet_marketplaces()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->list_web3_store_wallet_marketplaces: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListWeb3StoreWalletMarketplacesResponse**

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

# **list_web3_store_wallets**
> ListWeb3StoreWalletsResponse list_web3_store_wallets()

List the store's selling wallets (X-Storefront-Id; default store when omitted).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.list_web3_store_wallets_response import ListWeb3StoreWalletsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # List the store's selling wallets (X-Storefront-Id; default store when omitted).
        api_response = api_instance.list_web3_store_wallets()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->list_web3_store_wallets: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListWeb3StoreWalletsResponse**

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

# **list_web3_wallets**
> ListWeb3WalletsResponse list_web3_wallets()

List your verified, linked wallets (EVM and Solana).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.list_web3_wallets_response import ListWeb3WalletsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # List your verified, linked wallets (EVM and Solana).
        api_response = api_instance.list_web3_wallets()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->list_web3_wallets: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListWeb3WalletsResponse**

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

# **list_web3_watchlist**
> ListWeb3WatchlistResponse list_web3_watchlist()

Your favourited NFTs, with the cheapest open Crossly listing and the last sale of each.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.list_web3_watchlist_response import ListWeb3WatchlistResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your favourited NFTs, with the cheapest open Crossly listing and the last sale of each.
        api_response = api_instance.list_web3_watchlist()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->list_web3_watchlist: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListWeb3WatchlistResponse**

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

# **update_web3_holder_perk**
> UpdateWeb3HolderPerkResponse update_web3_holder_perk(update_web3_holder_perk_request)

DEPRECATED: use /api/v1/discounts/holders. Set the percent off (100–5000 bps) holders of a collection get in your store (the key’s store, else the default); one per collection.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.update_web3_holder_perk_response import UpdateWeb3HolderPerkResponse
from crossly.model.common.error import Error
from crossly.model.web3.update_web3_holder_perk_request import UpdateWeb3HolderPerkRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    update_web3_holder_perk_request = UpdateWeb3HolderPerkRequest(
        chain="ethereum",
        contract="contract_example",
        percent_off_bps=3.14,
        active=True,
    ) # UpdateWeb3HolderPerkRequest | 

    # example passing only required values which don't have defaults set
    try:
        # DEPRECATED: use /api/v1/discounts/holders. Set the percent off (100–5000 bps) holders of a collection get in your store (the key’s store, else the default); one per collection.
        api_response = api_instance.update_web3_holder_perk(update_web3_holder_perk_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->update_web3_holder_perk: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_web3_holder_perk_request** | **UpdateWeb3HolderPerkRequest**|  |

### Return type

**UpdateWeb3HolderPerkResponse**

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

# **update_web3_launch**
> UpdateWeb3LaunchResponse update_web3_launch(id)

Edit a launch draft (or a failed deploy) before it deploys: any creation field except chain and owner. The schedule is re-checked; 409 once live.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.update_web3_launch_response import UpdateWeb3LaunchResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Edit a launch draft (or a failed deploy) before it deploys: any creation field except chain and owner. The schedule is re-checked; 409 once live.
        api_response = api_instance.update_web3_launch(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->update_web3_launch: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**UpdateWeb3LaunchResponse**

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

# **update_web3_launch_allowlist**
> UpdateWeb3LaunchAllowlistResponse update_web3_launch_allowlist(id)

Replace the early-phase allowlist (up to 10,000 wallets). EVM live launches get back `rootTx`, the setAllowlistRoot transaction for the owner wallet.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.update_web3_launch_allowlist_response import UpdateWeb3LaunchAllowlistResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Replace the early-phase allowlist (up to 10,000 wallets). EVM live launches get back `rootTx`, the setAllowlistRoot transaction for the owner wallet.
        api_response = api_instance.update_web3_launch_allowlist(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->update_web3_launch_allowlist: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**UpdateWeb3LaunchAllowlistResponse**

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

# **update_web3_launch_perk**
> ListWeb3LaunchPerksResponse update_web3_launch_perk(id)

Replace a launch’s collection perks: `{ perks: [{ config: { type, ... }, active }] }`, one per type; a type left out is removed.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.list_web3_launch_perks_response import ListWeb3LaunchPerksResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Replace a launch’s collection perks: `{ perks: [{ config: { type, ... }, active }] }`, one per type; a type left out is removed.
        api_response = api_instance.update_web3_launch_perk(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->update_web3_launch_perk: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**ListWeb3LaunchPerksResponse**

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

# **update_web3_marketplace_key**
> ListWeb3MarketplaceKeysItem update_web3_marketplace_key(marketplace, update_web3_marketplace_key_request)

Save your own API key for a marketplace (checked against the marketplace first where it can be); stored encrypted.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.update_web3_marketplace_key_request import UpdateWeb3MarketplaceKeyRequest
from crossly.model.web3.list_web3_marketplace_keys_item import ListWeb3MarketplaceKeysItem
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    marketplace = "opensea" # str | 
    update_web3_marketplace_key_request = UpdateWeb3MarketplaceKeyRequest(
        api_key="api_key_example",
    ) # UpdateWeb3MarketplaceKeyRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Save your own API key for a marketplace (checked against the marketplace first where it can be); stored encrypted.
        api_response = api_instance.update_web3_marketplace_key(marketplace, update_web3_marketplace_key_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->update_web3_marketplace_key: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **marketplace** | **str**|  |
 **update_web3_marketplace_key_request** | **UpdateWeb3MarketplaceKeyRequest**|  |

### Return type

**ListWeb3MarketplaceKeysItem**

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

# **update_web3_store_wallet**
> UpdateWeb3StoreWalletResponse update_web3_store_wallet(wallet_id, update_web3_store_wallet_request)

Turn on or off whether syncing this store wallet adds new NFTs to the store’s inventory (X-Storefront-Id).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.update_web3_store_wallet_response import UpdateWeb3StoreWalletResponse
from crossly.model.common.error import Error
from crossly.model.web3.update_web3_store_wallet_request import UpdateWeb3StoreWalletRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    wallet_id = "walletId_example" # str | 
    update_web3_store_wallet_request = UpdateWeb3StoreWalletRequest(
        auto_import=True,
    ) # UpdateWeb3StoreWalletRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Turn on or off whether syncing this store wallet adds new NFTs to the store’s inventory (X-Storefront-Id).
        api_response = api_instance.update_web3_store_wallet(wallet_id, update_web3_store_wallet_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->update_web3_store_wallet: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **wallet_id** | **str**|  |
 **update_web3_store_wallet_request** | **UpdateWeb3StoreWalletRequest**|  |

### Return type

**UpdateWeb3StoreWalletResponse**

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

# **update_web3_store_wallet_default**
> ListWeb3StoreWalletsResponse update_web3_store_wallet_default(wallet_id)

Make a linked wallet the store's default selling wallet on its network (EVM or Solana).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.common.error import Error
from crossly.model.web3.list_web3_store_wallets_response import ListWeb3StoreWalletsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    wallet_id = "walletId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Make a linked wallet the store's default selling wallet on its network (EVM or Solana).
        api_response = api_instance.update_web3_store_wallet_default(wallet_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->update_web3_store_wallet_default: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **wallet_id** | **str**|  |

### Return type

**ListWeb3StoreWalletsResponse**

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

# **update_web3_store_wallet_marketplace**
> UpdateWeb3StoreWalletResponse update_web3_store_wallet_marketplace(wallet_id, marketplace, enabled_request)

Switch one NFT marketplace (opensea, rarible on EVM; magic_eden, tensor on Solana) on or off for a store wallet: `{ enabled }`.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.update_web3_store_wallet_response import UpdateWeb3StoreWalletResponse
from crossly.model.common.error import Error
from crossly.model.common.enabled_request import EnabledRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = web3_api.Web3Api(api_client)
    wallet_id = "walletId_example" # str | 
    marketplace = "opensea" # str | 
    enabled_request = EnabledRequest(
        enabled=True,
    ) # EnabledRequest | 

    # example passing only required values which don't have defaults set
    try:
        # Switch one NFT marketplace (opensea, rarible on EVM; magic_eden, tensor on Solana) on or off for a store wallet: `{ enabled }`.
        api_response = api_instance.update_web3_store_wallet_marketplace(wallet_id, marketplace, enabled_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->update_web3_store_wallet_marketplace: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **wallet_id** | **str**|  |
 **marketplace** | **str**|  |
 **enabled_request** | **EnabledRequest**|  |

### Return type

**UpdateWeb3StoreWalletResponse**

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

# **update_web3_wallet**
> UpdateWeb3WalletResponse update_web3_wallet(id)

Change a linked wallet: `autoImport` (a sync adds new NFTs to inventory; off, it only refreshes the ones there) and `label`.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import web3_api
from crossly.model.web3.update_web3_wallet_response import UpdateWeb3WalletResponse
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
    api_instance = web3_api.Web3Api(api_client)
    id = "id_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Change a linked wallet: `autoImport` (a sync adds new NFTs to inventory; off, it only refreshes the ones there) and `label`.
        api_response = api_instance.update_web3_wallet(id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling Web3Api->update_web3_wallet: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  |

### Return type

**UpdateWeb3WalletResponse**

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

