# crossly.WorldsApi

All URIs are relative to *https://crossly.net/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_world_experience**](WorldsApi.md#create_world_experience) | **POST** /v1/worlds/experiences | Create an experience with a start place (no version yet). Counts against the plan&#39;s experience limit.
[**create_world_experience_access**](WorldsApi.md#create_world_experience_access) | **POST** /v1/worlds/experiences/{experienceId}/access | Who can play: private, friends, unlisted or public (public/unlisted need a reviewed publish).
[**create_world_experience_alert_ack**](WorldsApi.md#create_world_experience_alert_ack) | **POST** /v1/worlds/experiences/{experienceId}/alerts/{alertId}/ack | Acknowledge an alert.
[**create_world_experience_analytic_query**](WorldsApi.md#create_world_experience_analytic_query) | **POST** /v1/worlds/experiences/{experienceId}/analytics/query | Query one custom event over ≤ 31 days: count, sum, avg or players, by day or hour, optionally grouped by a field. Groups under 50 players are suppressed.
[**create_world_experience_archive**](WorldsApi.md#create_world_experience_archive) | **POST** /v1/worlds/experiences/{experienceId}/archive | Archive: closes it, drains its servers, frees its plan slot; data is kept.
[**create_world_experience_ban**](WorldsApi.md#create_world_experience_ban) | **POST** /v1/worlds/experiences/{experienceId}/bans | Ban a player from your experience: { sub, duration (seconds, null &#x3D; permanent), reason, displayReason?, applyToAlts? }. Enforced at join and on every running server.
[**create_world_experience_close**](WorldsApi.md#create_world_experience_close) | **POST** /v1/worlds/experiences/{experienceId}/close | Make the experience private again (owner-only joins).
[**create_world_experience_config_rollback**](WorldsApi.md#create_world_experience_config_rollback) | **POST** /v1/worlds/experiences/{experienceId}/configs/rollback | Instant rollback: an earlier version becomes the newest one.
[**create_world_experience_event**](WorldsApi.md#create_world_experience_event) | **POST** /v1/worlds/experiences/{experienceId}/events | Schedule a live event: start and end, config values while live, an optional Messaging topic the platform publishes to at start and end.
[**create_world_experience_event_cancel**](WorldsApi.md#create_world_experience_event_cancel) | **POST** /v1/worlds/experiences/{experienceId}/events/{eventId}/cancel | Cancel a scheduled event, or end a live one now.
[**create_world_experience_experiment**](WorldsApi.md#create_world_experience_experiment) | **POST** /v1/worlds/experiences/{experienceId}/experiments | Create a draft experiment: 2–5 variants of config values with traffic weights (+ holdout &#x3D; 100), targeting, a primary metric and guardrails, minimum 7 days.
[**create_world_experience_experiment_ship**](WorldsApi.md#create_world_experience_experiment_ship) | **POST** /v1/worlds/experiences/{experienceId}/experiments/{experimentId}/ship | Ship a variant: its values become the base config for everyone and the experiment ends.
[**create_world_experience_experiment_start**](WorldsApi.md#create_world_experience_experiment_start) | **POST** /v1/worlds/experiences/{experienceId}/experiments/{experimentId}/start | Start: running servers begin assigning players by their per-experience id.
[**create_world_experience_experiment_stop**](WorldsApi.md#create_world_experience_experiment_stop) | **POST** /v1/worlds/experiences/{experienceId}/experiments/{experimentId}/stop | Stop: every player sees the base config again.
[**create_world_experience_join**](WorldsApi.md#create_world_experience_join) | **POST** /v1/worlds/experiences/{experienceId}/join | Join as the token&#39;s owner: a server and a 60-second single-use ticket for wss …/v1/realtime/worlds/{serverId}. 202 while a new server boots.
[**create_world_experience_localization_import**](WorldsApi.md#create_world_experience_localization_import) | **POST** /v1/worlds/experiences/{experienceId}/localization/import | Import a sheet: { csv } with a \&quot;key\&quot; column then one column per language code; rows @name and @description carry the game listing. { dryRun: true } previews (issues with line and column) without saving; an error refuses the whole import.
[**create_world_experience_moderation_appeal**](WorldsApi.md#create_world_experience_moderation_appeal) | **POST** /v1/worlds/experiences/{experienceId}/moderation/appeals | Appeal a moderation decision on your game within 6 months (183 days): { kind: action | game | version | asset, targetId (from GET …/moderation/appeals targets), reason (20-4000 characters), evidence?: up to 5 https links }. The older shape { actionId, statement } still appeals an action. One open appeal per decision; a different reviewer answers and you are notified.
[**create_world_experience_open**](WorldsApi.md#create_world_experience_open) | **POST** /v1/worlds/experiences/{experienceId}/open | Open the experience to players (needs a published start place).
[**create_world_experience_place**](WorldsApi.md#create_world_experience_place) | **POST** /v1/worlds/experiences/{experienceId}/places | Add a place (at most 10 per experience in P1).
[**create_world_experience_place_check**](WorldsApi.md#create_world_experience_place_check) | **POST** /v1/worlds/experiences/{experienceId}/places/{placeId}/checks | Run the publish checks (script lint, budgets, shop-object listings) on a project. Writes nothing.
[**create_world_experience_place_publish**](WorldsApi.md#create_world_experience_place_publish) | **POST** /v1/worlds/experiences/{experienceId}/places/{placeId}/publishes | Step 1: run checks and freeze a version (the saved draft, or an uploaded versionId). Blocking problems answer 400 with the list.
[**create_world_experience_place_start**](WorldsApi.md#create_world_experience_place_start) | **POST** /v1/worlds/experiences/{experienceId}/places/{placeId}/start | Make this the start place (where a plain join lands).
[**create_world_experience_place_test**](WorldsApi.md#create_world_experience_place_test) | **POST** /v1/worlds/experiences/{experienceId}/places/{placeId}/test | Cloud playtest: a private test version from the saved draft, joined on a fleet server (owner only, never live). 202 while it boots.
[**create_world_experience_place_version**](WorldsApi.md#create_world_experience_place_version) | **POST** /v1/worlds/experiences/{experienceId}/places/{placeId}/versions | Upload a version bundle (crossly-worlds-project/1). Not live until published.
[**create_world_experience_place_version_publish**](WorldsApi.md#create_world_experience_place_version_publish) | **POST** /v1/worlds/experiences/{experienceId}/places/{placeId}/versions/{versionId}/publish | Make a version current (publish or roll back). New joins land on it; older servers drain as they empty.
[**create_world_experience_place_version_rollback**](WorldsApi.md#create_world_experience_place_version_rollback) | **POST** /v1/worlds/experiences/{experienceId}/places/{placeId}/versions/{versionId}/rollback | Make an earlier reviewed version current again. Unreviewed versions go through …/publishes.
[**create_world_experience_playtester**](WorldsApi.md#create_world_experience_playtester) | **POST** /v1/worlds/experiences/{experienceId}/playtesters | Add a playtester by Crossly handle (max 200 per game).
[**create_world_experience_publish_cancel**](WorldsApi.md#create_world_experience_publish_cancel) | **POST** /v1/worlds/experiences/{experienceId}/publishes/{requestId}/cancel | Give up a publish that is not live.
[**create_world_experience_publish_halt**](WorldsApi.md#create_world_experience_publish_halt) | **POST** /v1/worlds/experiences/{experienceId}/publishes/{requestId}/halt | Stop a rollout: new joins go back to the current version.
[**create_world_experience_publish_rollout**](WorldsApi.md#create_world_experience_publish_rollout) | **POST** /v1/worlds/experiences/{experienceId}/publishes/{requestId}/rollout | Step 7: serve the approved version to percent (1–100) of new joins; 100 makes it current. Crash-heavy rollouts halt automatically.
[**create_world_experience_publish_submit**](WorldsApi.md#create_world_experience_publish_submit) | **POST** /v1/worlds/experiences/{experienceId}/publishes/{requestId}/submit | Step 6: moderation. First publishes and script changes go to a person (24 h SLA); layout-only and private publishes are approved automatically.
[**create_world_experience_reserved_server**](WorldsApi.md#create_world_experience_reserved_server) | **POST** /v1/worlds/experiences/{experienceId}/reserved-servers | An access code for a reserved server of a place (teleports, matches, tournaments). The code is shown once.
[**create_world_experience_restore**](WorldsApi.md#create_world_experience_restore) | **POST** /v1/worlds/experiences/{experienceId}/restore | Restore an archived game, or a deleted one within 30 days; it comes back private.
[**create_world_experience_server_shutdown**](WorldsApi.md#create_world_experience_server_shutdown) | **POST** /v1/worlds/experiences/{experienceId}/servers/shutdown | Shut down servers: mode soft (default) teleports players to fresh servers of the current version first; hard stops now. scope all | outdated (only servers not on a served version).
[**create_world_experience_transfer_request**](WorldsApi.md#create_world_experience_transfer_request) | **POST** /v1/worlds/experiences/{experienceId}/transfer-requests | Ask another Crossly account (handle or email) to take over a 3D game you own. One waiting request per game; it expires after 14 days.
[**create_world_mature_verify**](WorldsApi.md#create_world_mature_verify) | **POST** /v1/worlds/mature/verify | Start the ID check Mature needs (Stripe Identity: photo ID + selfie; the date of birth is read off the ID). Returns a hosted URL and client secret, or alreadyVerified.
[**create_world_parental_accept**](WorldsApi.md#create_world_parental_accept) | **POST** /v1/worlds/parental/accept | Accept a child&#39;s invite as the parent: { code, pin }. The parent must be an ID-verified adult (18+ by the date of birth on the ID). The PIN protects every later change.
[**create_world_parental_children_pin**](WorldsApi.md#create_world_parental_children_pin) | **POST** /v1/worlds/parental/children/{childId}/pin | Change the parent PIN: { pin, newPin } (4-8 digits). Five wrong PINs lock changes for 15 minutes.
[**create_world_parental_children_unlink**](WorldsApi.md#create_world_parental_children_unlink) | **POST** /v1/worlds/parental/children/{childId}/unlink | Remove the parent link (and its limits) with your PIN: { pin }.
[**create_world_parental_invite**](WorldsApi.md#create_world_parental_invite) | **POST** /v1/worlds/parental/invite | An under-18 account asks for a parent: a one-time code (72 hours) the parent enters while signed in to their own account. Replaces any pending code.
[**create_world_rating_compute**](WorldsApi.md#create_world_rating_compute) | **POST** /v1/worlds/rating/compute | Rate a set of questionnaire answers exactly as publishing does: { answers } → rating (null when refused), reasons, content descriptors, interactive notices and refusals.
[**create_world_report**](WorldsApi.md#create_world_report) | **POST** /v1/worlds/reports | Report a player (targetSub), the experience, an object (targetInstanceId) or a chat line (chatLineId). Crossly attaches the server, place version and its own chat log; you send ids only.
[**create_world_transfer_request_accept**](WorldsApi.md#create_world_transfer_request_accept) | **POST** /v1/worlds/transfer-requests/{requestId}/accept | Accept a transfer asked of you: the game becomes yours now. Earnings already credited stay with the previous owner; new sales pay you.
[**create_world_transfer_request_cancel**](WorldsApi.md#create_world_transfer_request_cancel) | **POST** /v1/worlds/transfer-requests/{requestId}/cancel | Cancel a transfer request you sent while it waits.
[**create_world_transfer_request_decline**](WorldsApi.md#create_world_transfer_request_decline) | **POST** /v1/worlds/transfer-requests/{requestId}/decline | Decline a transfer asked of you; nothing changes.
[**delete_world_experience**](WorldsApi.md#delete_world_experience) | **DELETE** /v1/worlds/experiences/{experienceId} | Delete a game (a tombstone, restorable for 30 days). Body { confirmName } &#x3D; the game&#39;s name.
[**delete_world_experience_ban**](WorldsApi.md#delete_world_experience_ban) | **DELETE** /v1/worlds/experiences/{experienceId}/bans/{sub} | Lift your experience&#39;s ban on a player. Bans placed by Crossly safety are lifted only by appeal.
[**delete_world_experience_localization**](WorldsApi.md#delete_world_experience_localization) | **DELETE** /v1/worlds/experiences/{experienceId}/localization/{locale} | Remove one language (its name, description and strings).
[**delete_world_experience_playtester**](WorldsApi.md#delete_world_experience_playtester) | **DELETE** /v1/worlds/experiences/{experienceId}/playtesters/{userId} | Remove a playtester.
[**delete_world_parental_invite**](WorldsApi.md#delete_world_parental_invite) | **DELETE** /v1/worlds/parental/invite | Withdraw a pending parent invite.
[**get_world_chart**](WorldsApi.md#get_world_chart) | **GET** /v1/worlds/charts/{chart} | A chart: top-playing (players now), trending (this week vs last, retention-weighted), top-rated (Wilson lower bound of thumbs up, 10+ votes), new-rising, friends, most-favorited; ?genre&#x3D; cuts it to one genre. Organic only: nothing paid.
[**get_world_discover_experience**](WorldsApi.md#get_world_discover_experience) | **GET** /v1/worlds/discover/experiences/{key} | An experience&#39;s thumbs up/down, favourites, your vote and favourite, and whether you have played enough to vote (10 minutes). key: worlds:&lt;id&gt;, classic:&lt;id&gt;, tcg:&lt;game&gt;, cards:&lt;game&gt;.
[**get_world_discover_row**](WorldsApi.md#get_world_discover_row) | **GET** /v1/worlds/discover/rows | The Play hub&#39;s rows for you: Continue playing, Friends are playing, Recommended for you, Featured (editorial, first-party capped), Top Playing, Trending, New &amp; Rising, Top Rated, Made in Carnival Studio, Shop the world, card games, Classic games and genre rows. At most one tile is paid, always labelled \&quot;Sponsored\&quot;, never in the first two rows or a row&#39;s first two places.
[**get_world_experience**](WorldsApi.md#get_world_experience) | **GET** /v1/worlds/experiences/{experienceId} | One of your experiences with its places, live CCU and server count.
[**get_world_experience_access_limit**](WorldsApi.md#get_world_experience_access_limit) | **GET** /v1/worlds/experiences/{experienceId}/access-limits | The game&#39;s crew-only and country limits, and the owner&#39;s crew.
[**get_world_experience_alert_setting**](WorldsApi.md#get_world_experience_alert_setting) | **GET** /v1/worlds/experiences/{experienceId}/alerts/settings | Alert rules (threshold, on/off, inbox, webhook) and quiet hours.
[**get_world_experience_analytic**](WorldsApi.md#get_world_experience_analytic) | **GET** /v1/worlds/experiences/{experienceId}/analytics/{report} | An analytics report: overview, engagement, retention, monetization, funnels, economy, performance, custom or costs (fleet CPU-minutes, egress, estimated cost). ?from&#x3D;&amp;to&#x3D; (YYYY-MM-DD), retention ?segment&#x3D;, funnels ?funnel&#x3D;, economy ?currency&#x3D;.
[**get_world_experience_ban**](WorldsApi.md#get_world_experience_ban) | **GET** /v1/worlds/experiences/{experienceId}/bans/{sub} | The live ban on one player, or 404.
[**get_world_experience_chat_setting**](WorldsApi.md#get_world_experience_chat_setting) | **GET** /v1/worlds/experiences/{experienceId}/chat-settings | The game&#39;s text chat setting and filter level.
[**get_world_experience_config**](WorldsApi.md#get_world_experience_config) | **GET** /v1/worlds/experiences/{experienceId}/configs | The remote config document ({ values, rules }) and its version.
[**get_world_experience_experiment**](WorldsApi.md#get_world_experience_experiment) | **GET** /v1/worlds/experiences/{experienceId}/experiments/{experimentId} | Results per variant: n, mean, lift, fixed and always-valid 95% intervals, the verdict and a sample-size estimate.
[**get_world_experience_localization**](WorldsApi.md#get_world_experience_localization) | **GET** /v1/worlds/experiences/{experienceId}/localization | A game&#39;s translations: per language its name, description and in-game strings (key -&gt; text), the English source (the game&#39;s Details and string table) and what each language still misses.
[**get_world_experience_localization_export**](WorldsApi.md#get_world_experience_localization_export) | **GET** /v1/worlds/experiences/{experienceId}/localization/export | The game&#39;s translations as one CSV sheet (key, en, then each language; ?locales&#x3D;es,fr picks the columns).
[**get_world_experience_maturity**](WorldsApi.md#get_world_experience_maturity) | **GET** /v1/worlds/experiences/{experienceId}/maturity | The content maturity questionnaire: questions, answers, the published rating and any rating waiting for the next publish.
[**get_world_experience_moderation**](WorldsApi.md#get_world_experience_moderation) | **GET** /v1/worlds/experiences/{experienceId}/moderation | Moderation status of your experience: holds (unlisted / taken down), the latest review, the automated scan, strikes, trusted-lane status, open reports and live bans.
[**get_world_experience_moderation_appeal**](WorldsApi.md#get_world_experience_moderation_appeal) | **GET** /v1/worlds/experiences/{experienceId}/moderation/appeals | What you can appeal on your game and every appeal of it: data.targets (Crossly&#39;s actions, a moderation hold, rejected versions, blocked assets; each with appealableUntil and its latest appeal) and data.appeals (newest first: kind, status open | upheld | overturned, reason, evidence, the reviewer&#39;s note).
[**get_world_experience_place_draft**](WorldsApi.md#get_world_experience_place_draft) | **GET** /v1/worlds/experiences/{experienceId}/places/{placeId}/draft | The Studio draft of a place ({ world, place }, revision). Falls back to the current version, or an empty place.
[**get_world_experience_publish**](WorldsApi.md#get_world_experience_publish) | **GET** /v1/worlds/experiences/{experienceId}/publishes/{requestId} | One publish with its review state and rollout.
[**get_world_experience_shop**](WorldsApi.md#get_world_experience_shop) | **GET** /v1/worlds/experiences/{experienceId}/shop | An open experience&#39;s way back to commerce: its creator&#39;s shop and how many live listings it has.
[**get_world_experience_showcase**](WorldsApi.md#get_world_experience_showcase) | **GET** /v1/worlds/experiences/{experienceId}/showcase | The listings the game&#39;s page showcases, and the owner&#39;s live Crossly listings that can be picked.
[**get_world_friend_playing**](WorldsApi.md#get_world_friend_playing) | **GET** /v1/worlds/friends/playing | Your friends (mutual follows) and where each is playing right now, with the link that joins them.
[**get_world_game_by_game**](WorldsApi.md#get_world_game_by_game) | **GET** /v1/worlds/games/{game} | A game&#39;s page, as the /games launcher shows it: the tile (players now, thumbs-up %, friends inside), description, tags, creator (Crossly for its own), rating with its content descriptors, visits, created and updated, release notes, gallery, what it sells (bought through Crossly checkout) and the Crossly World app link. :game is a Worlds experience id or any experience key.
[**get_world_game_mine**](WorldsApi.md#get_world_game_mine) | **GET** /v1/worlds/games/mine/{gameId} | A game&#39;s summary: status, timeline, the sub-pages you may open, health and next steps.
[**get_world_game_mine_assets_used**](WorldsApi.md#get_world_game_mine_assets_used) | **GET** /v1/worlds/games/mine/{gameId}/assets-used | Everything a game&#39;s published build ships (Assets used): models, sounds, images, scripts, Toolbox assets and other files, each with the places that ship it. A 3D world reads each place&#39;s current version; a Classic game its latest reviewed package version.
[**get_world_game_server**](WorldsApi.md#get_world_game_server) | **GET** /v1/worlds/games/{game}/servers | A Crossly Carnival game&#39;s public servers that are up: players, max, whether a stranger still fits, your friends on each (friends&#39; servers first, then the fullest with room); and the private servers you pay for. Join one with POST /v1/worlds/experiences/:id/join { serverId }.
[**get_world_link_card_game**](WorldsApi.md#get_world_link_card_game) | **GET** /v1/worlds/links/card-game/{game} | Where to play a card game: Crossly&#39;s own game, its Commons tables, and creator worlds that tag it.
[**get_world_link_listing**](WorldsApi.md#get_world_link_listing) | **GET** /v1/worlds/links/listing/{slug} | \&quot;Try it in Crossly Carnival\&quot;: open games whose live version shows this Crossly listing (its shop slug), then other games by the same seller. Links only: a sale is attributed to a game only through in-world touches its server reports.
[**get_world_link_seller**](WorldsApi.md#get_world_link_seller) | **GET** /v1/worlds/links/seller/{username} | \&quot;Games by this seller\&quot;: the seller&#39;s open games, best first.
[**get_world_mature**](WorldsApi.md#get_world_mature) | **GET** /v1/worlds/mature | Mature (17+) for this account: eligible or not, the steps still to take in order (birth month, ID check, opt-in; region, parental controls and safety holds are final), and the ID age check status.
[**get_world_me_pref**](WorldsApi.md#get_world_me_pref) | **GET** /v1/worlds/me/prefs | Your Crossly Carnival choices (whether games may see your Crossly wallet address).
[**get_world_parental_children**](WorldsApi.md#get_world_parental_children) | **GET** /v1/worlds/parental/children/{childId} | One linked account with ?days&#x3D; (1-90) of playtime per experience.
[**get_world_parental_me**](WorldsApi.md#get_world_parental_me) | **GET** /v1/worlds/parental/me | This account&#39;s parent link: none, pending (an invite is out) or active (the parent&#39;s name and the limits they set).
[**get_world_plaza**](WorldsApi.md#get_world_plaza) | **GET** /v1/worlds/plaza | The Carnival Plaza district: the twelve-portal ring (a sponsored portal can only take the last slot, labelled), the new &amp; rising row, the featured stage&#39;s editorial pick and four chart boards, with players now and friends inside.
[**get_world_policy_me**](WorldsApi.md#get_world_policy_me) | **GET** /v1/worlds/policy/me | What this account may do in experiences, by age and region: chat level, purchases, paid random items, trading, links, ads, contests, rating ceiling — with the reason for each \&quot;no\&quot;.
[**get_world_rating_questionnaire**](WorldsApi.md#get_world_rating_questionnaire) | **GET** /v1/worlds/rating/questionnaire | The content-rating questionnaire (IARC-aligned): every question and choice, the three ratings (Everyone, Teen 13+, Mature 17+), what is never allowed, and the regions where Mature is restricted.
[**get_world_search**](WorldsApi.md#get_world_search) | **GET** /v1/worlds/search | Search experiences by title, creator, tags and genre (typo-tolerant, synonyms such as obby / obstacle). Filters: genre, rating (everyone keeps to Everyone), device, players (one server holds at least N), minThumbs (percent), live, friends. No results suggests a chart.
[**get_world_transfer_request**](WorldsApi.md#get_world_transfer_request) | **GET** /v1/worlds/transfer-requests/{requestId} | One ownership transfer request (only its two people can read it), with the actions you may take.
[**get_world_transparency**](WorldsApi.md#get_world_transparency) | **GET** /v1/worlds/transparency/{month} | One month&#39;s transparency report (YYYY-MM): reports by reason and source, decisions and median time to decide, actions by kind and issuer, appeals and overturn rate, publish reviews, second reviews of creator bans.
[**list_world_appeals**](WorldsApi.md#list_world_appeals) | **GET** /v1/worlds/appeals | Your appeals and their decisions.
[**list_world_experience_alerts**](WorldsApi.md#list_world_experience_alerts) | **GET** /v1/worlds/experiences/{experienceId}/alerts | Alerts that fired, newest first.
[**list_world_experience_audit**](WorldsApi.md#list_world_experience_audit) | **GET** /v1/worlds/experiences/{experienceId}/audit | The live-ops audit log: every config, experiment, event and alert change, who made it, when.
[**list_world_experience_bans**](WorldsApi.md#list_world_experience_bans) | **GET** /v1/worlds/experiences/{experienceId}/bans | Players banned from your experience (by pairwise sub), oldest first (cursor).
[**list_world_experience_config_versions**](WorldsApi.md#list_world_experience_config_versions) | **GET** /v1/worlds/experiences/{experienceId}/configs/versions | Config history, newest first: who changed which keys, when.
[**list_world_experience_events**](WorldsApi.md#list_world_experience_events) | **GET** /v1/worlds/experiences/{experienceId}/events | Scheduled and live events (?includeEnded&#x3D;true for history).
[**list_world_experience_experiments**](WorldsApi.md#list_world_experience_experiments) | **GET** /v1/worlds/experiences/{experienceId}/experiments | A/B experiments, newest first, with their live verdict.
[**list_world_experience_moderation_reports**](WorldsApi.md#list_world_experience_moderation_reports) | **GET** /v1/worlds/experiences/{experienceId}/moderation/reports | Reports about your experience, newest first (cursor). Reporter identity, account ids and other players&#39; words are removed.
[**list_world_experience_place_publishes**](WorldsApi.md#list_world_experience_place_publishes) | **GET** /v1/worlds/experiences/{experienceId}/places/{placeId}/publishes | Publishes of a place, newest first: state, checks, rating, access, review, rollout.
[**list_world_experience_place_versions**](WorldsApi.md#list_world_experience_place_versions) | **GET** /v1/worlds/experiences/{experienceId}/places/{placeId}/versions | Version history of a place, newest first; &#x60;current&#x60; marks the live one.
[**list_world_experience_places**](WorldsApi.md#list_world_experience_places) | **GET** /v1/worlds/experiences/{experienceId}/places | The places of an experience, start place first.
[**list_world_experience_playtesters**](WorldsApi.md#list_world_experience_playtesters) | **GET** /v1/worlds/experiences/{experienceId}/playtesters | People who may join while the game is private.
[**list_world_experience_servers**](WorldsApi.md#list_world_experience_servers) | **GET** /v1/worlds/experiences/{experienceId}/servers | Live servers: place, version, region, players, health.
[**list_world_experiences**](WorldsApi.md#list_world_experiences) | **GET** /v1/worlds/experiences | Your experiences, newest first; cursor-paged (?cursor&#x3D;&amp;limit&#x3D;).
[**list_world_favorites**](WorldsApi.md#list_world_favorites) | **GET** /v1/worlds/favorites | Your favourite experiences that are still open, newest first.
[**list_world_game_mine**](WorldsApi.md#list_world_game_mine) | **GET** /v1/worlds/games/mine | Every game you own or collaborate on, 3D worlds and Classic, filtered (?q&amp;status&amp;engine&amp;genre&amp;template&amp;owner&amp;flag&amp;sort; sort&#x3D;revenue &#x3D; highest earning first). Each row carries revenueCents: your creator-ledger earnings from it in USD cents (null for Classic).
[**list_world_parental_children**](WorldsApi.md#list_world_parental_children) | **GET** /v1/worlds/parental/children | Accounts you are the linked parent of: limits (max rating, chat, monthly spend), spend this month, and the last 7 days of playtime per experience.
[**list_world_recent**](WorldsApi.md#list_world_recent) | **GET** /v1/worlds/recent | Continue playing: what you played in the last 90 days that is still open, newest first (from what the servers recorded).
[**list_world_regions**](WorldsApi.md#list_world_regions) | **GET** /v1/worlds/regions | Live server regions with a probe URL each: GET it a few times, send the round trips as &#x60;pings&#x60; with the join to land in the nearest region.
[**list_world_shop_listings**](WorldsApi.md#list_world_shop_listings) | **GET** /v1/worlds/shop-listings | Your live Crossly listings a game can show and sell (shop objects bind to their id).
[**list_world_transfer_requests**](WorldsApi.md#list_world_transfer_requests) | **GET** /v1/worlds/transfer-requests | Ownership transfer requests you were asked (incoming) or sent (outgoing), newest first (?direction&amp;status&amp;experienceId).
[**list_world_transparency**](WorldsApi.md#list_world_transparency) | **GET** /v1/worlds/transparency | Published monthly transparency reports, newest first: reports received and actions taken, by type (counts only).
[**update_world_experience**](WorldsApi.md#update_world_experience) | **PATCH** /v1/worlds/experiences/{experienceId} | Edit name, description, genre, rating or icon.
[**update_world_experience_access_limit**](WorldsApi.md#update_world_experience_access_limit) | **PUT** /v1/worlds/experiences/{experienceId}/access-limits | Limit who can play: { crewOnly } (only members of the owner&#39;s crew), { countryMode: all|allow|block, countries: [&#39;US&#39;, ...] }. The owner and team are never limited.
[**update_world_experience_alert_setting**](WorldsApi.md#update_world_experience_alert_setting) | **PUT** /v1/worlds/experiences/{experienceId}/alerts/settings | Change alert rules and quiet hours.
[**update_world_experience_chat_setting**](WorldsApi.md#update_world_experience_chat_setting) | **PUT** /v1/worlds/experiences/{experienceId}/chat-settings | Turn text chat off or use the strict filter for everyone (never looser than the platform).
[**update_world_experience_config**](WorldsApi.md#update_world_experience_config) | **PUT** /v1/worlds/experiences/{experienceId}/configs | Save the whole config document. Running servers get it within seconds (ConfigService.Changed). baseVersion guards against overwriting a newer save (409).
[**update_world_experience_config_value**](WorldsApi.md#update_world_experience_config_value) | **PATCH** /v1/worlds/experiences/{experienceId}/configs/values | Set and/or remove individual config keys.
[**update_world_experience_event**](WorldsApi.md#update_world_experience_event) | **PATCH** /v1/worlds/experiences/{experienceId}/events/{eventId} | Reschedule or change a scheduled event; a live event may only move its end.
[**update_world_experience_experiment**](WorldsApi.md#update_world_experience_experiment) | **PATCH** /v1/worlds/experiences/{experienceId}/experiments/{experimentId} | Edit a draft (a running experiment may only rename or reword).
[**update_world_experience_localization**](WorldsApi.md#update_world_experience_localization) | **PUT** /v1/worlds/experiences/{experienceId}/localization | Save languages: { locales: { es: { name, description, strings: { \&quot;shop.title\&quot;: \&quot;Tienda\&quot; } } } }. Each language sent replaces that language; the rest stay. English holds the source string table (its name and description are the Details).
[**update_world_experience_maturity**](WorldsApi.md#update_world_experience_maturity) | **PUT** /v1/worlds/experiences/{experienceId}/maturity | Answer the questionnaire: { answers }. A stricter rating applies now; a looser or first Mature rating waits for the next reviewed publish (takesEffect).
[**update_world_experience_place**](WorldsApi.md#update_world_experience_place) | **PATCH** /v1/worlds/experiences/{experienceId}/places/{placeId} | Place settings: name, max players (1-50), fill target, social slots, empty shutdown.
[**update_world_experience_place_draft**](WorldsApi.md#update_world_experience_place_draft) | **PUT** /v1/worlds/experiences/{experienceId}/places/{placeId}/draft | Save the draft. baseRevision is the revision you loaded (0 for none); a newer save elsewhere answers 409 draft_conflict.
[**update_world_experience_place_version_note**](WorldsApi.md#update_world_experience_place_version_note) | **PUT** /v1/worlds/experiences/{experienceId}/places/{placeId}/versions/{versionId}/notes | Edit a release version&#39;s changelog (the game page&#39;s What&#39;s new): { notes } up to 2000 characters.
[**update_world_experience_publish**](WorldsApi.md#update_world_experience_publish) | **PATCH** /v1/worlds/experiences/{experienceId}/publishes/{requestId} | Steps 2–5: details, rating questionnaire answers, access (private | friends | unlisted | public), money review acknowledgement.
[**update_world_experience_showcase**](WorldsApi.md#update_world_experience_showcase) | **PUT** /v1/worlds/experiences/{experienceId}/showcase | Set the showcased listings: { listingIds } (Crossly shop slugs of the owner&#39;s live listings, max 12, in order).
[**update_world_favorite**](WorldsApi.md#update_world_favorite) | **PUT** /v1/worlds/favorites | Favourite or un-favourite an experience (idempotent).
[**update_world_mature**](WorldsApi.md#update_world_mature) | **PUT** /v1/worlds/mature | Switch \&quot;Show Mature experiences\&quot; on or off: { showMature }. On is refused while a final step blocks (too young, region, parental controls, safety hold); it never skips the ID check.
[**update_world_me_pref**](WorldsApi.md#update_world_me_pref) | **PUT** /v1/worlds/me/prefs | Set your Crossly Carnival choices.
[**update_world_parental_children**](WorldsApi.md#update_world_parental_children) | **PATCH** /v1/worlds/parental/children/{childId} | Change a linked account&#39;s limits with your PIN: { pin, settings: { maxRating: everyone|teen, chat: on|friends|off, monthlySpendLimitCents (0 &#x3D; no purchases, null &#x3D; no limit) } }. Enforced server-side at join, chat, the purchase prompt and checkout.
[**update_world_vote**](WorldsApi.md#update_world_vote) | **PUT** /v1/worlds/votes | Thumbs up, down, or null to withdraw: one vote per player per experience, counted only after 10 minutes of play (403 vote_needs_playtime before). A light ranking signal.


# **create_world_experience**
> CreateWorldExperienceResponse create_world_experience()

Create an experience with a start place (no version yet). Counts against the plan's experience limit.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.create_world_experience_response import CreateWorldExperienceResponse
from crossly.model.common.error import Error
from crossly.model.world.create_world_experience_request import CreateWorldExperienceRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    create_world_experience_request = CreateWorldExperienceRequest(
        name="name_example",
        description="description_example",
        genre="genre_example",
        rating="everyone",
        icon_url="icon_url_example",
        tags=[
            "tags_example",
        ],
        devices=[
            "devices_example",
        ],
        languages=[
            "languages_example",
        ],
        social_links=[
            KindUrl(
                kind="kind_example",
                url="url_example",
            ),
        ],
        template="template_example",
    ) # CreateWorldExperienceRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Create an experience with a start place (no version yet). Counts against the plan's experience limit.
        api_response = api_instance.create_world_experience(create_world_experience_request=create_world_experience_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_world_experience_request** | **CreateWorldExperienceRequest**|  | [optional]

### Return type

**CreateWorldExperienceResponse**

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

# **create_world_experience_access**
> WorldExperienceResponse create_world_experience_access(experience_id)

Who can play: private, friends, unlisted or public (public/unlisted need a reviewed publish).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.common.world_experience_response import WorldExperienceResponse
from crossly.model.world.create_world_experience_access_request import CreateWorldExperienceAccessRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    create_world_experience_access_request = CreateWorldExperienceAccessRequest(
        visibility="unlisted",
    ) # CreateWorldExperienceAccessRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Who can play: private, friends, unlisted or public (public/unlisted need a reviewed publish).
        api_response = api_instance.create_world_experience_access(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_access: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Who can play: private, friends, unlisted or public (public/unlisted need a reviewed publish).
        api_response = api_instance.create_world_experience_access(experience_id, create_world_experience_access_request=create_world_experience_access_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_access: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **create_world_experience_access_request** | **CreateWorldExperienceAccessRequest**|  | [optional]

### Return type

**WorldExperienceResponse**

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

# **create_world_experience_alert_ack**
> CreateWorldExperienceAlertAckResponse create_world_experience_alert_ack(experience_id, alert_id)

Acknowledge an alert.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.create_world_experience_alert_ack_response import CreateWorldExperienceAlertAckResponse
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
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    alert_id = "alertId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Acknowledge an alert.
        api_response = api_instance.create_world_experience_alert_ack(experience_id, alert_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_alert_ack: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **alert_id** | **str**|  |

### Return type

**CreateWorldExperienceAlertAckResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_world_experience_analytic_query**
> CreateWorldExperienceAnalyticQueryResponse create_world_experience_analytic_query(experience_id)

Query one custom event over ≤ 31 days: count, sum, avg or players, by day or hour, optionally grouped by a field. Groups under 50 players are suppressed.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.create_world_experience_analytic_query_request import CreateWorldExperienceAnalyticQueryRequest
from crossly.model.common.error import Error
from crossly.model.world.create_world_experience_analytic_query_response import CreateWorldExperienceAnalyticQueryResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    create_world_experience_analytic_query_request = CreateWorldExperienceAnalyticQueryRequest(
        name="name_example",
        _from="_from_example",
        to="to_example",
        agg="count",
        group_by="group_by_example",
        interval="day",
    ) # CreateWorldExperienceAnalyticQueryRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Query one custom event over ≤ 31 days: count, sum, avg or players, by day or hour, optionally grouped by a field. Groups under 50 players are suppressed.
        api_response = api_instance.create_world_experience_analytic_query(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_analytic_query: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Query one custom event over ≤ 31 days: count, sum, avg or players, by day or hour, optionally grouped by a field. Groups under 50 players are suppressed.
        api_response = api_instance.create_world_experience_analytic_query(experience_id, create_world_experience_analytic_query_request=create_world_experience_analytic_query_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_analytic_query: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **create_world_experience_analytic_query_request** | **CreateWorldExperienceAnalyticQueryRequest**|  | [optional]

### Return type

**CreateWorldExperienceAnalyticQueryResponse**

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

# **create_world_experience_archive**
> WorldExperienceResponse create_world_experience_archive(experience_id)

Archive: closes it, drains its servers, frees its plan slot; data is kept.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.common.world_experience_response import WorldExperienceResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Archive: closes it, drains its servers, frees its plan slot; data is kept.
        api_response = api_instance.create_world_experience_archive(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_archive: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |

### Return type

**WorldExperienceResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_world_experience_ban**
> GetWorldExperienceBanResponse create_world_experience_ban(experience_id)

Ban a player from your experience: { sub, duration (seconds, null = permanent), reason, displayReason?, applyToAlts? }. Enforced at join and on every running server.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.create_world_experience_ban_request import CreateWorldExperienceBanRequest
from crossly.model.common.error import Error
from crossly.model.world.get_world_experience_ban_response import GetWorldExperienceBanResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    create_world_experience_ban_request = CreateWorldExperienceBanRequest(
        sub="sub_example",
        reason="reason_example",
        duration=None,
        display_reason="display_reason_example",
        apply_to_alts=True,
    ) # CreateWorldExperienceBanRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Ban a player from your experience: { sub, duration (seconds, null = permanent), reason, displayReason?, applyToAlts? }. Enforced at join and on every running server.
        api_response = api_instance.create_world_experience_ban(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_ban: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Ban a player from your experience: { sub, duration (seconds, null = permanent), reason, displayReason?, applyToAlts? }. Enforced at join and on every running server.
        api_response = api_instance.create_world_experience_ban(experience_id, create_world_experience_ban_request=create_world_experience_ban_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_ban: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **create_world_experience_ban_request** | **CreateWorldExperienceBanRequest**|  | [optional]

### Return type

**GetWorldExperienceBanResponse**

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

# **create_world_experience_close**
> WorldExperienceResponse create_world_experience_close(experience_id)

Make the experience private again (owner-only joins).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.common.world_experience_response import WorldExperienceResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Make the experience private again (owner-only joins).
        api_response = api_instance.create_world_experience_close(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_close: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |

### Return type

**WorldExperienceResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_world_experience_config_rollback**
> WorldExperienceConfigResponse create_world_experience_config_rollback(experience_id)

Instant rollback: an earlier version becomes the newest one.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.create_world_experience_config_rollback_request import CreateWorldExperienceConfigRollbackRequest
from crossly.model.common.error import Error
from crossly.model.common.world_experience_config_response import WorldExperienceConfigResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    create_world_experience_config_rollback_request = CreateWorldExperienceConfigRollbackRequest(
        version=3.14,
    ) # CreateWorldExperienceConfigRollbackRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Instant rollback: an earlier version becomes the newest one.
        api_response = api_instance.create_world_experience_config_rollback(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_config_rollback: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Instant rollback: an earlier version becomes the newest one.
        api_response = api_instance.create_world_experience_config_rollback(experience_id, create_world_experience_config_rollback_request=create_world_experience_config_rollback_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_config_rollback: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **create_world_experience_config_rollback_request** | **CreateWorldExperienceConfigRollbackRequest**|  | [optional]

### Return type

**WorldExperienceConfigResponse**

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

# **create_world_experience_event**
> WorldExperienceEventResponse create_world_experience_event(experience_id)

Schedule a live event: start and end, config values while live, an optional Messaging topic the platform publishes to at start and end.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.create_world_experience_event_request import CreateWorldExperienceEventRequest
from crossly.model.common.error import Error
from crossly.model.common.world_experience_event_response import WorldExperienceEventResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    create_world_experience_event_request = CreateWorldExperienceEventRequest(
        name="name_example",
        starts_at="starts_at_example",
        ends_at="ends_at_example",
        values={
            "key": None,
        },
        topic="topic_example",
    ) # CreateWorldExperienceEventRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Schedule a live event: start and end, config values while live, an optional Messaging topic the platform publishes to at start and end.
        api_response = api_instance.create_world_experience_event(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_event: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Schedule a live event: start and end, config values while live, an optional Messaging topic the platform publishes to at start and end.
        api_response = api_instance.create_world_experience_event(experience_id, create_world_experience_event_request=create_world_experience_event_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_event: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **create_world_experience_event_request** | **CreateWorldExperienceEventRequest**|  | [optional]

### Return type

**WorldExperienceEventResponse**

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

# **create_world_experience_event_cancel**
> WorldExperienceEventResponse create_world_experience_event_cancel(experience_id, event_id)

Cancel a scheduled event, or end a live one now.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.common.world_experience_event_response import WorldExperienceEventResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    event_id = "eventId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Cancel a scheduled event, or end a live one now.
        api_response = api_instance.create_world_experience_event_cancel(experience_id, event_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_event_cancel: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **event_id** | **str**|  |

### Return type

**WorldExperienceEventResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_world_experience_experiment**
> WorldExperienceExperimentResponse create_world_experience_experiment(experience_id)

Create a draft experiment: 2–5 variants of config values with traffic weights (+ holdout = 100), targeting, a primary metric and guardrails, minimum 7 days.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.world_experience_experiment_response import WorldExperienceExperimentResponse
from crossly.model.world.create_world_experience_experiment_request import CreateWorldExperienceExperimentRequest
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
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    create_world_experience_experiment_request = CreateWorldExperienceExperimentRequest(
        key="key_example",
        variants=[
            CreateWorldExperienceExperimentRequestVariants(
                name="name_example",
                weight=3.14,
                values={
                    "key": None,
                },
            ),
        ],
        name="name_example",
        hypothesis="hypothesis_example",
        holdout_pct=3.14,
        targeting={
            "key": None,
        },
        primary_metric="primary_metric_example",
        guardrails=[
            CreateWorldExperienceExperimentRequestGuardrails(
                metric="metric_example",
                tolerance=3.14,
            ),
        ],
        min_days=3.14,
    ) # CreateWorldExperienceExperimentRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Create a draft experiment: 2–5 variants of config values with traffic weights (+ holdout = 100), targeting, a primary metric and guardrails, minimum 7 days.
        api_response = api_instance.create_world_experience_experiment(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_experiment: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Create a draft experiment: 2–5 variants of config values with traffic weights (+ holdout = 100), targeting, a primary metric and guardrails, minimum 7 days.
        api_response = api_instance.create_world_experience_experiment(experience_id, create_world_experience_experiment_request=create_world_experience_experiment_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_experiment: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **create_world_experience_experiment_request** | **CreateWorldExperienceExperimentRequest**|  | [optional]

### Return type

**WorldExperienceExperimentResponse**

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

# **create_world_experience_experiment_ship**
> WorldExperienceExperimentResponse create_world_experience_experiment_ship(experience_id, experiment_id)

Ship a variant: its values become the base config for everyone and the experiment ends.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.world_experience_experiment_response import WorldExperienceExperimentResponse
from crossly.model.common.error import Error
from crossly.model.world.create_world_experience_experiment_ship_request import CreateWorldExperienceExperimentShipRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    experiment_id = "experimentId_example" # str | 
    create_world_experience_experiment_ship_request = CreateWorldExperienceExperimentShipRequest(
        variant="variant_example",
    ) # CreateWorldExperienceExperimentShipRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Ship a variant: its values become the base config for everyone and the experiment ends.
        api_response = api_instance.create_world_experience_experiment_ship(experience_id, experiment_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_experiment_ship: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Ship a variant: its values become the base config for everyone and the experiment ends.
        api_response = api_instance.create_world_experience_experiment_ship(experience_id, experiment_id, create_world_experience_experiment_ship_request=create_world_experience_experiment_ship_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_experiment_ship: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **experiment_id** | **str**|  |
 **create_world_experience_experiment_ship_request** | **CreateWorldExperienceExperimentShipRequest**|  | [optional]

### Return type

**WorldExperienceExperimentResponse**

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

# **create_world_experience_experiment_start**
> WorldExperienceExperimentResponse create_world_experience_experiment_start(experience_id, experiment_id)

Start: running servers begin assigning players by their per-experience id.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.world_experience_experiment_response import WorldExperienceExperimentResponse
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
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    experiment_id = "experimentId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Start: running servers begin assigning players by their per-experience id.
        api_response = api_instance.create_world_experience_experiment_start(experience_id, experiment_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_experiment_start: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **experiment_id** | **str**|  |

### Return type

**WorldExperienceExperimentResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_world_experience_experiment_stop**
> WorldExperienceExperimentResponse create_world_experience_experiment_stop(experience_id, experiment_id)

Stop: every player sees the base config again.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.world_experience_experiment_response import WorldExperienceExperimentResponse
from crossly.model.common.error import Error
from crossly.model.common.reason_request2 import ReasonRequest2
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    experiment_id = "experimentId_example" # str | 
    reason_request2 = ReasonRequest2(
        reason="reason_example",
    ) # ReasonRequest2 |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Stop: every player sees the base config again.
        api_response = api_instance.create_world_experience_experiment_stop(experience_id, experiment_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_experiment_stop: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Stop: every player sees the base config again.
        api_response = api_instance.create_world_experience_experiment_stop(experience_id, experiment_id, reason_request2=reason_request2)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_experiment_stop: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **experiment_id** | **str**|  |
 **reason_request2** | **ReasonRequest2**|  | [optional]

### Return type

**WorldExperienceExperimentResponse**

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

# **create_world_experience_join**
> CreateWorldExperienceJoinResponse create_world_experience_join(experience_id)

Join as the token's owner: a server and a 60-second single-use ticket for wss …/v1/realtime/worlds/{serverId}. 202 while a new server boots.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.create_world_experience_join_response import CreateWorldExperienceJoinResponse
from crossly.model.common.error import Error
from crossly.model.world.create_world_experience_join_request import CreateWorldExperienceJoinRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    create_world_experience_join_request = CreateWorldExperienceJoinRequest(
        place_id="place_id_example",
        follow_user_id="follow_user_id_example",
        reserved_code="reserved_code_example",
        test_version_id="test_version_id_example",
        server_id="server_id_example",
        platform="app",
        client_scripts=True,
        source="source_example",
        pings={
            "key": None,
        },
    ) # CreateWorldExperienceJoinRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Join as the token's owner: a server and a 60-second single-use ticket for wss …/v1/realtime/worlds/{serverId}. 202 while a new server boots.
        api_response = api_instance.create_world_experience_join(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_join: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Join as the token's owner: a server and a 60-second single-use ticket for wss …/v1/realtime/worlds/{serverId}. 202 while a new server boots.
        api_response = api_instance.create_world_experience_join(experience_id, create_world_experience_join_request=create_world_experience_join_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_join: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **create_world_experience_join_request** | **CreateWorldExperienceJoinRequest**|  | [optional]

### Return type

**CreateWorldExperienceJoinResponse**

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

# **create_world_experience_localization_import**
> CreateWorldExperienceLocalizationImportResponse create_world_experience_localization_import(experience_id)

Import a sheet: { csv } with a \"key\" column then one column per language code; rows @name and @description carry the game listing. { dryRun: true } previews (issues with line and column) without saving; an error refuses the whole import.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.inventory.create_inventory_csv_import_request import CreateInventoryCsvImportRequest
from crossly.model.world.create_world_experience_localization_import_response import CreateWorldExperienceLocalizationImportResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    create_inventory_csv_import_request = CreateInventoryCsvImportRequest(
        csv="csv_example",
        dry_run=True,
    ) # CreateInventoryCsvImportRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Import a sheet: { csv } with a \"key\" column then one column per language code; rows @name and @description carry the game listing. { dryRun: true } previews (issues with line and column) without saving; an error refuses the whole import.
        api_response = api_instance.create_world_experience_localization_import(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_localization_import: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Import a sheet: { csv } with a \"key\" column then one column per language code; rows @name and @description carry the game listing. { dryRun: true } previews (issues with line and column) without saving; an error refuses the whole import.
        api_response = api_instance.create_world_experience_localization_import(experience_id, create_inventory_csv_import_request=create_inventory_csv_import_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_localization_import: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **create_inventory_csv_import_request** | **CreateInventoryCsvImportRequest**|  | [optional]

### Return type

**CreateWorldExperienceLocalizationImportResponse**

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

# **create_world_experience_moderation_appeal**
> CreateWorldExperienceModerationAppealResponse create_world_experience_moderation_appeal(experience_id)

Appeal a moderation decision on your game within 6 months (183 days): { kind: action | game | version | asset, targetId (from GET …/moderation/appeals targets), reason (20-4000 characters), evidence?: up to 5 https links }. The older shape { actionId, statement } still appeals an action. One open appeal per decision; a different reviewer answers and you are notified.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.create_world_experience_moderation_appeal_response import CreateWorldExperienceModerationAppealResponse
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
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Appeal a moderation decision on your game within 6 months (183 days): { kind: action | game | version | asset, targetId (from GET …/moderation/appeals targets), reason (20-4000 characters), evidence?: up to 5 https links }. The older shape { actionId, statement } still appeals an action. One open appeal per decision; a different reviewer answers and you are notified.
        api_response = api_instance.create_world_experience_moderation_appeal(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_moderation_appeal: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |

### Return type

**CreateWorldExperienceModerationAppealResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_world_experience_open**
> WorldExperienceResponse create_world_experience_open(experience_id)

Open the experience to players (needs a published start place).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.common.world_experience_response import WorldExperienceResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Open the experience to players (needs a published start place).
        api_response = api_instance.create_world_experience_open(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_open: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |

### Return type

**WorldExperienceResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_world_experience_place**
> WorldExperiencePlaceResponse create_world_experience_place(experience_id)

Add a place (at most 10 per experience in P1).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.common.world_experience_place_response import WorldExperiencePlaceResponse
from crossly.model.world.create_world_experience_place_request import CreateWorldExperiencePlaceRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    create_world_experience_place_request = CreateWorldExperiencePlaceRequest(
        name="name_example",
        max_players=3.14,
        fill_target_pct=3.14,
        social_slots=3.14,
        empty_shutdown_s=3.14,
    ) # CreateWorldExperiencePlaceRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Add a place (at most 10 per experience in P1).
        api_response = api_instance.create_world_experience_place(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_place: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Add a place (at most 10 per experience in P1).
        api_response = api_instance.create_world_experience_place(experience_id, create_world_experience_place_request=create_world_experience_place_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_place: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **create_world_experience_place_request** | **CreateWorldExperiencePlaceRequest**|  | [optional]

### Return type

**WorldExperiencePlaceResponse**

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

# **create_world_experience_place_check**
> CreateWorldExperiencePlaceCheckResponse create_world_experience_place_check(experience_id, place_id)

Run the publish checks (script lint, budgets, shop-object listings) on a project. Writes nothing.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.create_world_experience_place_check_request import CreateWorldExperiencePlaceCheckRequest
from crossly.model.world.create_world_experience_place_check_response import CreateWorldExperiencePlaceCheckResponse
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
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    place_id = "placeId_example" # str | 
    create_world_experience_place_check_request = CreateWorldExperiencePlaceCheckRequest(
        project=None,
    ) # CreateWorldExperiencePlaceCheckRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Run the publish checks (script lint, budgets, shop-object listings) on a project. Writes nothing.
        api_response = api_instance.create_world_experience_place_check(experience_id, place_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_place_check: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Run the publish checks (script lint, budgets, shop-object listings) on a project. Writes nothing.
        api_response = api_instance.create_world_experience_place_check(experience_id, place_id, create_world_experience_place_check_request=create_world_experience_place_check_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_place_check: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **place_id** | **str**|  |
 **create_world_experience_place_check_request** | **CreateWorldExperiencePlaceCheckRequest**|  | [optional]

### Return type

**CreateWorldExperiencePlaceCheckResponse**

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

# **create_world_experience_place_publish**
> WorldExperienceResponse2 create_world_experience_place_publish(experience_id, place_id)

Step 1: run checks and freeze a version (the saved draft, or an uploaded versionId). Blocking problems answer 400 with the list.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.world_experience_response2 import WorldExperienceResponse2
from crossly.model.common.error import Error
from crossly.model.world.create_world_experience_place_publish_request import CreateWorldExperiencePlacePublishRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    place_id = "placeId_example" # str | 
    create_world_experience_place_publish_request = CreateWorldExperiencePlacePublishRequest(
        version_id="version_id_example",
        notes="notes_example",
    ) # CreateWorldExperiencePlacePublishRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Step 1: run checks and freeze a version (the saved draft, or an uploaded versionId). Blocking problems answer 400 with the list.
        api_response = api_instance.create_world_experience_place_publish(experience_id, place_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_place_publish: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Step 1: run checks and freeze a version (the saved draft, or an uploaded versionId). Blocking problems answer 400 with the list.
        api_response = api_instance.create_world_experience_place_publish(experience_id, place_id, create_world_experience_place_publish_request=create_world_experience_place_publish_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_place_publish: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **place_id** | **str**|  |
 **create_world_experience_place_publish_request** | **CreateWorldExperiencePlacePublishRequest**|  | [optional]

### Return type

**WorldExperienceResponse2**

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

# **create_world_experience_place_start**
> WorldExperiencePlaceResponse create_world_experience_place_start(experience_id, place_id)

Make this the start place (where a plain join lands).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.common.world_experience_place_response import WorldExperiencePlaceResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    place_id = "placeId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Make this the start place (where a plain join lands).
        api_response = api_instance.create_world_experience_place_start(experience_id, place_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_place_start: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **place_id** | **str**|  |

### Return type

**WorldExperiencePlaceResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_world_experience_place_test**
> CreateWorldExperiencePlaceTestResponse create_world_experience_place_test(experience_id, place_id)

Cloud playtest: a private test version from the saved draft, joined on a fleet server (owner only, never live). 202 while it boots.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.create_world_experience_place_test_response import CreateWorldExperiencePlaceTestResponse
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
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    place_id = "placeId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Cloud playtest: a private test version from the saved draft, joined on a fleet server (owner only, never live). 202 while it boots.
        api_response = api_instance.create_world_experience_place_test(experience_id, place_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_place_test: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **place_id** | **str**|  |

### Return type

**CreateWorldExperiencePlaceTestResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_world_experience_place_version**
> WorldExperiencePlaceVersionResponse create_world_experience_place_version(experience_id, place_id)

Upload a version bundle (crossly-worlds-project/1). Not live until published.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.world_experience_place_version_response import WorldExperiencePlaceVersionResponse
from crossly.model.common.error import Error
from crossly.model.world.create_world_experience_place_version_request import CreateWorldExperiencePlaceVersionRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    place_id = "placeId_example" # str | 
    create_world_experience_place_version_request = CreateWorldExperiencePlaceVersionRequest(
        bundle=None,
        notes="notes_example",
    ) # CreateWorldExperiencePlaceVersionRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Upload a version bundle (crossly-worlds-project/1). Not live until published.
        api_response = api_instance.create_world_experience_place_version(experience_id, place_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_place_version: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Upload a version bundle (crossly-worlds-project/1). Not live until published.
        api_response = api_instance.create_world_experience_place_version(experience_id, place_id, create_world_experience_place_version_request=create_world_experience_place_version_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_place_version: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **place_id** | **str**|  |
 **create_world_experience_place_version_request** | **CreateWorldExperiencePlaceVersionRequest**|  | [optional]

### Return type

**WorldExperiencePlaceVersionResponse**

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

# **create_world_experience_place_version_publish**
> WorldExperiencePlaceVersionResponse create_world_experience_place_version_publish(experience_id, place_id, version_id)

Make a version current (publish or roll back). New joins land on it; older servers drain as they empty.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.world_experience_place_version_response import WorldExperiencePlaceVersionResponse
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
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    place_id = "placeId_example" # str | 
    version_id = "versionId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Make a version current (publish or roll back). New joins land on it; older servers drain as they empty.
        api_response = api_instance.create_world_experience_place_version_publish(experience_id, place_id, version_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_place_version_publish: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **place_id** | **str**|  |
 **version_id** | **str**|  |

### Return type

**WorldExperiencePlaceVersionResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_world_experience_place_version_rollback**
> WorldExperiencePlaceVersionResponse create_world_experience_place_version_rollback(experience_id, place_id, version_id)

Make an earlier reviewed version current again. Unreviewed versions go through …/publishes.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.world_experience_place_version_response import WorldExperiencePlaceVersionResponse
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
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    place_id = "placeId_example" # str | 
    version_id = "versionId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Make an earlier reviewed version current again. Unreviewed versions go through …/publishes.
        api_response = api_instance.create_world_experience_place_version_rollback(experience_id, place_id, version_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_place_version_rollback: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **place_id** | **str**|  |
 **version_id** | **str**|  |

### Return type

**WorldExperiencePlaceVersionResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_world_experience_playtester**
> CreateWorldExperiencePlaytesterResponse create_world_experience_playtester(experience_id)

Add a playtester by Crossly handle (max 200 per game).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.create_world_experience_playtester_request import CreateWorldExperiencePlaytesterRequest
from crossly.model.common.error import Error
from crossly.model.world.create_world_experience_playtester_response import CreateWorldExperiencePlaytesterResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    create_world_experience_playtester_request = CreateWorldExperiencePlaytesterRequest(
        handle="handle_example",
    ) # CreateWorldExperiencePlaytesterRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Add a playtester by Crossly handle (max 200 per game).
        api_response = api_instance.create_world_experience_playtester(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_playtester: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Add a playtester by Crossly handle (max 200 per game).
        api_response = api_instance.create_world_experience_playtester(experience_id, create_world_experience_playtester_request=create_world_experience_playtester_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_playtester: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **create_world_experience_playtester_request** | **CreateWorldExperiencePlaytesterRequest**|  | [optional]

### Return type

**CreateWorldExperiencePlaytesterResponse**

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

# **create_world_experience_publish_cancel**
> WorldExperienceResponse2 create_world_experience_publish_cancel(experience_id, request_id)

Give up a publish that is not live.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.world_experience_response2 import WorldExperienceResponse2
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
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    request_id = "requestId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Give up a publish that is not live.
        api_response = api_instance.create_world_experience_publish_cancel(experience_id, request_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_publish_cancel: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **request_id** | **str**|  |

### Return type

**WorldExperienceResponse2**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_world_experience_publish_halt**
> WorldExperienceResponse2 create_world_experience_publish_halt(experience_id, request_id)

Stop a rollout: new joins go back to the current version.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.world_experience_response2 import WorldExperienceResponse2
from crossly.model.common.error import Error
from crossly.model.common.reason_request2 import ReasonRequest2
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    request_id = "requestId_example" # str | 
    reason_request2 = ReasonRequest2(
        reason="reason_example",
    ) # ReasonRequest2 |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Stop a rollout: new joins go back to the current version.
        api_response = api_instance.create_world_experience_publish_halt(experience_id, request_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_publish_halt: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Stop a rollout: new joins go back to the current version.
        api_response = api_instance.create_world_experience_publish_halt(experience_id, request_id, reason_request2=reason_request2)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_publish_halt: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **request_id** | **str**|  |
 **reason_request2** | **ReasonRequest2**|  | [optional]

### Return type

**WorldExperienceResponse2**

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

# **create_world_experience_publish_rollout**
> WorldExperienceResponse2 create_world_experience_publish_rollout(experience_id, request_id)

Step 7: serve the approved version to percent (1–100) of new joins; 100 makes it current. Crash-heavy rollouts halt automatically.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.world_experience_response2 import WorldExperienceResponse2
from crossly.model.common.error import Error
from crossly.model.world.create_world_experience_publish_rollout_request import CreateWorldExperiencePublishRolloutRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    request_id = "requestId_example" # str | 
    create_world_experience_publish_rollout_request = CreateWorldExperiencePublishRolloutRequest(
        percent=3.14,
    ) # CreateWorldExperiencePublishRolloutRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Step 7: serve the approved version to percent (1–100) of new joins; 100 makes it current. Crash-heavy rollouts halt automatically.
        api_response = api_instance.create_world_experience_publish_rollout(experience_id, request_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_publish_rollout: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Step 7: serve the approved version to percent (1–100) of new joins; 100 makes it current. Crash-heavy rollouts halt automatically.
        api_response = api_instance.create_world_experience_publish_rollout(experience_id, request_id, create_world_experience_publish_rollout_request=create_world_experience_publish_rollout_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_publish_rollout: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **request_id** | **str**|  |
 **create_world_experience_publish_rollout_request** | **CreateWorldExperiencePublishRolloutRequest**|  | [optional]

### Return type

**WorldExperienceResponse2**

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

# **create_world_experience_publish_submit**
> WorldExperienceResponse2 create_world_experience_publish_submit(experience_id, request_id)

Step 6: moderation. First publishes and script changes go to a person (24 h SLA); layout-only and private publishes are approved automatically.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.world_experience_response2 import WorldExperienceResponse2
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
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    request_id = "requestId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Step 6: moderation. First publishes and script changes go to a person (24 h SLA); layout-only and private publishes are approved automatically.
        api_response = api_instance.create_world_experience_publish_submit(experience_id, request_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_publish_submit: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **request_id** | **str**|  |

### Return type

**WorldExperienceResponse2**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_world_experience_reserved_server**
> CreateWorldExperienceReservedServerResponse create_world_experience_reserved_server(experience_id)

An access code for a reserved server of a place (teleports, matches, tournaments). The code is shown once.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.create_world_experience_reserved_server_request import CreateWorldExperienceReservedServerRequest
from crossly.model.common.error import Error
from crossly.model.world.create_world_experience_reserved_server_response import CreateWorldExperienceReservedServerResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    create_world_experience_reserved_server_request = CreateWorldExperienceReservedServerRequest(
        place_id="place_id_example",
        label="label_example",
        ttl_hours=3.14,
    ) # CreateWorldExperienceReservedServerRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # An access code for a reserved server of a place (teleports, matches, tournaments). The code is shown once.
        api_response = api_instance.create_world_experience_reserved_server(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_reserved_server: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # An access code for a reserved server of a place (teleports, matches, tournaments). The code is shown once.
        api_response = api_instance.create_world_experience_reserved_server(experience_id, create_world_experience_reserved_server_request=create_world_experience_reserved_server_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_reserved_server: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **create_world_experience_reserved_server_request** | **CreateWorldExperienceReservedServerRequest**|  | [optional]

### Return type

**CreateWorldExperienceReservedServerResponse**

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

# **create_world_experience_restore**
> WorldExperienceResponse create_world_experience_restore(experience_id)

Restore an archived game, or a deleted one within 30 days; it comes back private.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.common.world_experience_response import WorldExperienceResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Restore an archived game, or a deleted one within 30 days; it comes back private.
        api_response = api_instance.create_world_experience_restore(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_restore: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |

### Return type

**WorldExperienceResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_world_experience_server_shutdown**
> CreateWorldExperienceServerShutdownResponse create_world_experience_server_shutdown(experience_id)

Shut down servers: mode soft (default) teleports players to fresh servers of the current version first; hard stops now. scope all | outdated (only servers not on a served version).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.create_world_experience_server_shutdown_response import CreateWorldExperienceServerShutdownResponse
from crossly.model.common.error import Error
from crossly.model.world.create_world_experience_server_shutdown_request import CreateWorldExperienceServerShutdownRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    create_world_experience_server_shutdown_request = CreateWorldExperienceServerShutdownRequest(
        mode="soft",
        scope="all",
        place_id="place_id_example",
        deadline_s=3.14,
        reason="reason_example",
    ) # CreateWorldExperienceServerShutdownRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Shut down servers: mode soft (default) teleports players to fresh servers of the current version first; hard stops now. scope all | outdated (only servers not on a served version).
        api_response = api_instance.create_world_experience_server_shutdown(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_server_shutdown: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Shut down servers: mode soft (default) teleports players to fresh servers of the current version first; hard stops now. scope all | outdated (only servers not on a served version).
        api_response = api_instance.create_world_experience_server_shutdown(experience_id, create_world_experience_server_shutdown_request=create_world_experience_server_shutdown_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_server_shutdown: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **create_world_experience_server_shutdown_request** | **CreateWorldExperienceServerShutdownRequest**|  | [optional]

### Return type

**CreateWorldExperienceServerShutdownResponse**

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

# **create_world_experience_transfer_request**
> WorldResponse2 create_world_experience_transfer_request(experience_id)

Ask another Crossly account (handle or email) to take over a 3D game you own. One waiting request per game; it expires after 14 days.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.world_response2 import WorldResponse2
from crossly.model.common.error import Error
from crossly.model.world.create_world_experience_transfer_request_request import CreateWorldExperienceTransferRequestRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    create_world_experience_transfer_request_request = CreateWorldExperienceTransferRequestRequest(
        to="to_example",
        note="note_example",
    ) # CreateWorldExperienceTransferRequestRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Ask another Crossly account (handle or email) to take over a 3D game you own. One waiting request per game; it expires after 14 days.
        api_response = api_instance.create_world_experience_transfer_request(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_transfer_request: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Ask another Crossly account (handle or email) to take over a 3D game you own. One waiting request per game; it expires after 14 days.
        api_response = api_instance.create_world_experience_transfer_request(experience_id, create_world_experience_transfer_request_request=create_world_experience_transfer_request_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_experience_transfer_request: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **create_world_experience_transfer_request_request** | **CreateWorldExperienceTransferRequestRequest**|  | [optional]

### Return type

**WorldResponse2**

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

# **create_world_mature_verify**
> CreateWorldMatureVerifyResponse create_world_mature_verify()

Start the ID check Mature needs (Stripe Identity: photo ID + selfie; the date of birth is read off the ID). Returns a hosted URL and client secret, or alreadyVerified.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.create_world_mature_verify_request import CreateWorldMatureVerifyRequest
from crossly.model.common.error import Error
from crossly.model.world.create_world_mature_verify_response import CreateWorldMatureVerifyResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    create_world_mature_verify_request = CreateWorldMatureVerifyRequest(
        return_path="return_path_example",
    ) # CreateWorldMatureVerifyRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Start the ID check Mature needs (Stripe Identity: photo ID + selfie; the date of birth is read off the ID). Returns a hosted URL and client secret, or alreadyVerified.
        api_response = api_instance.create_world_mature_verify(create_world_mature_verify_request=create_world_mature_verify_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_mature_verify: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_world_mature_verify_request** | **CreateWorldMatureVerifyRequest**|  | [optional]

### Return type

**CreateWorldMatureVerifyResponse**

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

# **create_world_parental_accept**
> WorldParentalResponse create_world_parental_accept()

Accept a child's invite as the parent: { code, pin }. The parent must be an ID-verified adult (18+ by the date of birth on the ID). The PIN protects every later change.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.common.world_parental_response import WorldParentalResponse
from crossly.model.world.create_world_parental_accept_request import CreateWorldParentalAcceptRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    create_world_parental_accept_request = CreateWorldParentalAcceptRequest(
        code="code_example",
        pin="pin_example",
    ) # CreateWorldParentalAcceptRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Accept a child's invite as the parent: { code, pin }. The parent must be an ID-verified adult (18+ by the date of birth on the ID). The PIN protects every later change.
        api_response = api_instance.create_world_parental_accept(create_world_parental_accept_request=create_world_parental_accept_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_parental_accept: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_world_parental_accept_request** | **CreateWorldParentalAcceptRequest**|  | [optional]

### Return type

**WorldParentalResponse**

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

# **create_world_parental_children_pin**
> CreateWorldParentalChildrenPinResponse create_world_parental_children_pin(child_id)

Change the parent PIN: { pin, newPin } (4-8 digits). Five wrong PINs lock changes for 15 minutes.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.create_world_parental_children_pin_response import CreateWorldParentalChildrenPinResponse
from crossly.model.common.error import Error
from crossly.model.world.create_world_parental_children_pin_request import CreateWorldParentalChildrenPinRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    child_id = "childId_example" # str | 
    create_world_parental_children_pin_request = CreateWorldParentalChildrenPinRequest(
        pin="pin_example",
        new_pin="new_pin_example",
    ) # CreateWorldParentalChildrenPinRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Change the parent PIN: { pin, newPin } (4-8 digits). Five wrong PINs lock changes for 15 minutes.
        api_response = api_instance.create_world_parental_children_pin(child_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_parental_children_pin: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Change the parent PIN: { pin, newPin } (4-8 digits). Five wrong PINs lock changes for 15 minutes.
        api_response = api_instance.create_world_parental_children_pin(child_id, create_world_parental_children_pin_request=create_world_parental_children_pin_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_parental_children_pin: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **child_id** | **str**|  |
 **create_world_parental_children_pin_request** | **CreateWorldParentalChildrenPinRequest**|  | [optional]

### Return type

**CreateWorldParentalChildrenPinResponse**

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

# **create_world_parental_children_unlink**
> CreateWorldParentalChildrenUnlinkResponse create_world_parental_children_unlink(child_id)

Remove the parent link (and its limits) with your PIN: { pin }.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.world.create_world_parental_children_unlink_response import CreateWorldParentalChildrenUnlinkResponse
from crossly.model.world.create_world_parental_children_unlink_request import CreateWorldParentalChildrenUnlinkRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    child_id = "childId_example" # str | 
    create_world_parental_children_unlink_request = CreateWorldParentalChildrenUnlinkRequest(
        pin="pin_example",
    ) # CreateWorldParentalChildrenUnlinkRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Remove the parent link (and its limits) with your PIN: { pin }.
        api_response = api_instance.create_world_parental_children_unlink(child_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_parental_children_unlink: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Remove the parent link (and its limits) with your PIN: { pin }.
        api_response = api_instance.create_world_parental_children_unlink(child_id, create_world_parental_children_unlink_request=create_world_parental_children_unlink_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_parental_children_unlink: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **child_id** | **str**|  |
 **create_world_parental_children_unlink_request** | **CreateWorldParentalChildrenUnlinkRequest**|  | [optional]

### Return type

**CreateWorldParentalChildrenUnlinkResponse**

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

# **create_world_parental_invite**
> CreateWorldParentalInviteResponse create_world_parental_invite()

An under-18 account asks for a parent: a one-time code (72 hours) the parent enters while signed in to their own account. Replaces any pending code.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.create_world_parental_invite_response import CreateWorldParentalInviteResponse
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
    api_instance = worlds_api.WorldsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # An under-18 account asks for a parent: a one-time code (72 hours) the parent enters while signed in to their own account. Replaces any pending code.
        api_response = api_instance.create_world_parental_invite()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_parental_invite: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**CreateWorldParentalInviteResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_world_rating_compute**
> CreateWorldRatingComputeResponse create_world_rating_compute()

Rate a set of questionnaire answers exactly as publishing does: { answers } → rating (null when refused), reasons, content descriptors, interactive notices and refusals.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.create_world_rating_compute_request import CreateWorldRatingComputeRequest
from crossly.model.common.error import Error
from crossly.model.world.create_world_rating_compute_response import CreateWorldRatingComputeResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    create_world_rating_compute_request = CreateWorldRatingComputeRequest(
        answers={
            "key": None,
        },
    ) # CreateWorldRatingComputeRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Rate a set of questionnaire answers exactly as publishing does: { answers } → rating (null when refused), reasons, content descriptors, interactive notices and refusals.
        api_response = api_instance.create_world_rating_compute(create_world_rating_compute_request=create_world_rating_compute_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_rating_compute: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_world_rating_compute_request** | **CreateWorldRatingComputeRequest**|  | [optional]

### Return type

**CreateWorldRatingComputeResponse**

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

# **create_world_report**
> CreateWorldReportResponse create_world_report()

Report a player (targetSub), the experience, an object (targetInstanceId) or a chat line (chatLineId). Crossly attaches the server, place version and its own chat log; you send ids only.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.world.create_world_report_response import CreateWorldReportResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Report a player (targetSub), the experience, an object (targetInstanceId) or a chat line (chatLineId). Crossly attaches the server, place version and its own chat log; you send ids only.
        api_response = api_instance.create_world_report()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_report: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**CreateWorldReportResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_world_transfer_request_accept**
> WorldResponse2 create_world_transfer_request_accept(request_id)

Accept a transfer asked of you: the game becomes yours now. Earnings already credited stay with the previous owner; new sales pay you.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.world_response2 import WorldResponse2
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
    api_instance = worlds_api.WorldsApi(api_client)
    request_id = "requestId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Accept a transfer asked of you: the game becomes yours now. Earnings already credited stay with the previous owner; new sales pay you.
        api_response = api_instance.create_world_transfer_request_accept(request_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_transfer_request_accept: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **request_id** | **str**|  |

### Return type

**WorldResponse2**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_world_transfer_request_cancel**
> WorldResponse2 create_world_transfer_request_cancel(request_id)

Cancel a transfer request you sent while it waits.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.world_response2 import WorldResponse2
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
    api_instance = worlds_api.WorldsApi(api_client)
    request_id = "requestId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Cancel a transfer request you sent while it waits.
        api_response = api_instance.create_world_transfer_request_cancel(request_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_transfer_request_cancel: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **request_id** | **str**|  |

### Return type

**WorldResponse2**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **create_world_transfer_request_decline**
> WorldResponse2 create_world_transfer_request_decline(request_id)

Decline a transfer asked of you; nothing changes.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.world_response2 import WorldResponse2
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
    api_instance = worlds_api.WorldsApi(api_client)
    request_id = "requestId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Decline a transfer asked of you; nothing changes.
        api_response = api_instance.create_world_transfer_request_decline(request_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->create_world_transfer_request_decline: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **request_id** | **str**|  |

### Return type

**WorldResponse2**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **delete_world_experience**
> DeleteWorldExperienceResponse delete_world_experience(experience_id)

Delete a game (a tombstone, restorable for 30 days). Body { confirmName } = the game's name.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.delete_world_experience_request import DeleteWorldExperienceRequest
from crossly.model.common.error import Error
from crossly.model.world.delete_world_experience_response import DeleteWorldExperienceResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    delete_world_experience_request = DeleteWorldExperienceRequest(
        confirm_name="confirm_name_example",
    ) # DeleteWorldExperienceRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Delete a game (a tombstone, restorable for 30 days). Body { confirmName } = the game's name.
        api_response = api_instance.delete_world_experience(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->delete_world_experience: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Delete a game (a tombstone, restorable for 30 days). Body { confirmName } = the game's name.
        api_response = api_instance.delete_world_experience(experience_id, delete_world_experience_request=delete_world_experience_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->delete_world_experience: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **delete_world_experience_request** | **DeleteWorldExperienceRequest**|  | [optional]

### Return type

**DeleteWorldExperienceResponse**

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

# **delete_world_experience_ban**
> DeleteWorldExperienceBanResponse delete_world_experience_ban(experience_id, sub)

Lift your experience's ban on a player. Bans placed by Crossly safety are lifted only by appeal.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.world.delete_world_experience_ban_response import DeleteWorldExperienceBanResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    sub = "sub_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Lift your experience's ban on a player. Bans placed by Crossly safety are lifted only by appeal.
        api_response = api_instance.delete_world_experience_ban(experience_id, sub)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->delete_world_experience_ban: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **sub** | **str**|  |

### Return type

**DeleteWorldExperienceBanResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **delete_world_experience_localization**
> WorldExperienceLocalizationResponse delete_world_experience_localization(experience_id, locale)

Remove one language (its name, description and strings).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.common.world_experience_localization_response import WorldExperienceLocalizationResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    locale = "locale_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Remove one language (its name, description and strings).
        api_response = api_instance.delete_world_experience_localization(experience_id, locale)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->delete_world_experience_localization: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **locale** | **str**|  |

### Return type

**WorldExperienceLocalizationResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **delete_world_experience_playtester**
> DeleteSpatialSceneGrantResponse delete_world_experience_playtester(experience_id, user_id)

Remove a playtester.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.spatial.delete_spatial_scene_grant_response import DeleteSpatialSceneGrantResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    user_id = "userId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Remove a playtester.
        api_response = api_instance.delete_world_experience_playtester(experience_id, user_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->delete_world_experience_playtester: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **user_id** | **str**|  |

### Return type

**DeleteSpatialSceneGrantResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **delete_world_parental_invite**
> DeleteDaoProposalResponse delete_world_parental_invite()

Withdraw a pending parent invite.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.dao.delete_dao_proposal_response import DeleteDaoProposalResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Withdraw a pending parent invite.
        api_response = api_instance.delete_world_parental_invite()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->delete_world_parental_invite: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**DeleteDaoProposalResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_world_chart**
> GetWorldChartResponse get_world_chart(chart)

A chart: top-playing (players now), trending (this week vs last, retention-weighted), top-rated (Wilson lower bound of thumbs up, 10+ votes), new-rising, friends, most-favorited; ?genre= cuts it to one genre. Organic only: nothing paid.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.get_world_chart_response import GetWorldChartResponse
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
    api_instance = worlds_api.WorldsApi(api_client)
    chart = "chart_example" # str | 
    genre = "shopping" # str |  (optional)
    limit = 3.14 # float |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # A chart: top-playing (players now), trending (this week vs last, retention-weighted), top-rated (Wilson lower bound of thumbs up, 10+ votes), new-rising, friends, most-favorited; ?genre= cuts it to one genre. Organic only: nothing paid.
        api_response = api_instance.get_world_chart(chart)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_chart: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # A chart: top-playing (players now), trending (this week vs last, retention-weighted), top-rated (Wilson lower bound of thumbs up, 10+ votes), new-rising, friends, most-favorited; ?genre= cuts it to one genre. Organic only: nothing paid.
        api_response = api_instance.get_world_chart(chart, genre=genre, limit=limit)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_chart: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chart** | **str**|  |
 **genre** | **str**|  | [optional]
 **limit** | **float**|  | [optional]

### Return type

**GetWorldChartResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_world_discover_experience**
> WorldResponse3 get_world_discover_experience(key)

An experience's thumbs up/down, favourites, your vote and favourite, and whether you have played enough to vote (10 minutes). key: worlds:<id>, classic:<id>, tcg:<game>, cards:<game>.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.world_response3 import WorldResponse3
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
    api_instance = worlds_api.WorldsApi(api_client)
    key = "key_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # An experience's thumbs up/down, favourites, your vote and favourite, and whether you have played enough to vote (10 minutes). key: worlds:<id>, classic:<id>, tcg:<game>, cards:<game>.
        api_response = api_instance.get_world_discover_experience(key)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_discover_experience: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **key** | **str**|  |

### Return type

**WorldResponse3**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_world_discover_row**
> GetWorldDiscoverRowResponse get_world_discover_row()

The Play hub's rows for you: Continue playing, Friends are playing, Recommended for you, Featured (editorial, first-party capped), Top Playing, Trending, New & Rising, Top Rated, Made in Carnival Studio, Shop the world, card games, Classic games and genre rows. At most one tile is paid, always labelled \"Sponsored\", never in the first two rows or a row's first two places.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.get_world_discover_row_response import GetWorldDiscoverRowResponse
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
    api_instance = worlds_api.WorldsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # The Play hub's rows for you: Continue playing, Friends are playing, Recommended for you, Featured (editorial, first-party capped), Top Playing, Trending, New & Rising, Top Rated, Made in Carnival Studio, Shop the world, card games, Classic games and genre rows. At most one tile is paid, always labelled \"Sponsored\", never in the first two rows or a row's first two places.
        api_response = api_instance.get_world_discover_row()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_discover_row: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetWorldDiscoverRowResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_world_experience**
> GetWorldExperienceResponse get_world_experience(experience_id)

One of your experiences with its places, live CCU and server count.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.get_world_experience_response import GetWorldExperienceResponse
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
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # One of your experiences with its places, live CCU and server count.
        api_response = api_instance.get_world_experience(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_experience: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |

### Return type

**GetWorldExperienceResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_world_experience_access_limit**
> GetWorldExperienceAccessLimitResponse get_world_experience_access_limit(experience_id)

The game's crew-only and country limits, and the owner's crew.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.get_world_experience_access_limit_response import GetWorldExperienceAccessLimitResponse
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
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # The game's crew-only and country limits, and the owner's crew.
        api_response = api_instance.get_world_experience_access_limit(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_experience_access_limit: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |

### Return type

**GetWorldExperienceAccessLimitResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_world_experience_alert_setting**
> GetWorldExperienceAlertSettingResponse get_world_experience_alert_setting(experience_id)

Alert rules (threshold, on/off, inbox, webhook) and quiet hours.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.world.get_world_experience_alert_setting_response import GetWorldExperienceAlertSettingResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Alert rules (threshold, on/off, inbox, webhook) and quiet hours.
        api_response = api_instance.get_world_experience_alert_setting(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_experience_alert_setting: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |

### Return type

**GetWorldExperienceAlertSettingResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_world_experience_analytic**
> GetWorldExperienceAnalyticResponse get_world_experience_analytic(experience_id, report)

An analytics report: overview, engagement, retention, monetization, funnels, economy, performance, custom or costs (fleet CPU-minutes, egress, estimated cost). ?from=&to= (YYYY-MM-DD), retention ?segment=, funnels ?funnel=, economy ?currency=.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.get_world_experience_analytic_response import GetWorldExperienceAnalyticResponse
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
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    report = "report_example" # str | 
    _from = "from_example" # str |  (optional)
    to = "to_example" # str |  (optional)
    segment = "segment_example" # str |  (optional)
    funnel = "funnel_example" # str |  (optional)
    currency = "currency_example" # str |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # An analytics report: overview, engagement, retention, monetization, funnels, economy, performance, custom or costs (fleet CPU-minutes, egress, estimated cost). ?from=&to= (YYYY-MM-DD), retention ?segment=, funnels ?funnel=, economy ?currency=.
        api_response = api_instance.get_world_experience_analytic(experience_id, report)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_experience_analytic: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # An analytics report: overview, engagement, retention, monetization, funnels, economy, performance, custom or costs (fleet CPU-minutes, egress, estimated cost). ?from=&to= (YYYY-MM-DD), retention ?segment=, funnels ?funnel=, economy ?currency=.
        api_response = api_instance.get_world_experience_analytic(experience_id, report, _from=_from, to=to, segment=segment, funnel=funnel, currency=currency)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_experience_analytic: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **report** | **str**|  |
 **_from** | **str**|  | [optional]
 **to** | **str**|  | [optional]
 **segment** | **str**|  | [optional]
 **funnel** | **str**|  | [optional]
 **currency** | **str**|  | [optional]

### Return type

**GetWorldExperienceAnalyticResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_world_experience_ban**
> GetWorldExperienceBanResponse get_world_experience_ban(experience_id, sub)

The live ban on one player, or 404.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.world.get_world_experience_ban_response import GetWorldExperienceBanResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    sub = "sub_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # The live ban on one player, or 404.
        api_response = api_instance.get_world_experience_ban(experience_id, sub)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_experience_ban: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **sub** | **str**|  |

### Return type

**GetWorldExperienceBanResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_world_experience_chat_setting**
> GetWorldExperienceChatSettingResponse get_world_experience_chat_setting(experience_id)

The game's text chat setting and filter level.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.get_world_experience_chat_setting_response import GetWorldExperienceChatSettingResponse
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
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # The game's text chat setting and filter level.
        api_response = api_instance.get_world_experience_chat_setting(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_experience_chat_setting: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |

### Return type

**GetWorldExperienceChatSettingResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_world_experience_config**
> WorldExperienceConfigResponse get_world_experience_config(experience_id)

The remote config document ({ values, rules }) and its version.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.common.world_experience_config_response import WorldExperienceConfigResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # The remote config document ({ values, rules }) and its version.
        api_response = api_instance.get_world_experience_config(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_experience_config: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |

### Return type

**WorldExperienceConfigResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_world_experience_experiment**
> GetWorldExperienceExperimentResponse get_world_experience_experiment(experience_id, experiment_id)

Results per variant: n, mean, lift, fixed and always-valid 95% intervals, the verdict and a sample-size estimate.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.get_world_experience_experiment_response import GetWorldExperienceExperimentResponse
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
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    experiment_id = "experimentId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Results per variant: n, mean, lift, fixed and always-valid 95% intervals, the verdict and a sample-size estimate.
        api_response = api_instance.get_world_experience_experiment(experience_id, experiment_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_experience_experiment: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **experiment_id** | **str**|  |

### Return type

**GetWorldExperienceExperimentResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_world_experience_localization**
> WorldExperienceLocalizationResponse get_world_experience_localization(experience_id)

A game's translations: per language its name, description and in-game strings (key -> text), the English source (the game's Details and string table) and what each language still misses.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.common.world_experience_localization_response import WorldExperienceLocalizationResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # A game's translations: per language its name, description and in-game strings (key -> text), the English source (the game's Details and string table) and what each language still misses.
        api_response = api_instance.get_world_experience_localization(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_experience_localization: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |

### Return type

**WorldExperienceLocalizationResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_world_experience_localization_export**
> str get_world_experience_localization_export(experience_id)

The game's translations as one CSV sheet (key, en, then each language; ?locales=es,fr picks the columns).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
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
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    locales = "locales_example" # str |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # The game's translations as one CSV sheet (key, en, then each language; ?locales=es,fr picks the columns).
        api_response = api_instance.get_world_experience_localization_export(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_experience_localization_export: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # The game's translations as one CSV sheet (key, en, then each language; ?locales=es,fr picks the columns).
        api_response = api_instance.get_world_experience_localization_export(experience_id, locales=locales)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_experience_localization_export: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **locales** | **str**|  | [optional]

### Return type

**str**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_world_experience_maturity**
> GetWorldExperienceMaturityResponse get_world_experience_maturity(experience_id)

The content maturity questionnaire: questions, answers, the published rating and any rating waiting for the next publish.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.get_world_experience_maturity_response import GetWorldExperienceMaturityResponse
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
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # The content maturity questionnaire: questions, answers, the published rating and any rating waiting for the next publish.
        api_response = api_instance.get_world_experience_maturity(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_experience_maturity: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |

### Return type

**GetWorldExperienceMaturityResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_world_experience_moderation**
> GetWorldExperienceModerationResponse get_world_experience_moderation(experience_id)

Moderation status of your experience: holds (unlisted / taken down), the latest review, the automated scan, strikes, trusted-lane status, open reports and live bans.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.world.get_world_experience_moderation_response import GetWorldExperienceModerationResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Moderation status of your experience: holds (unlisted / taken down), the latest review, the automated scan, strikes, trusted-lane status, open reports and live bans.
        api_response = api_instance.get_world_experience_moderation(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_experience_moderation: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |

### Return type

**GetWorldExperienceModerationResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_world_experience_moderation_appeal**
> GetWorldExperienceModerationAppealResponse get_world_experience_moderation_appeal(experience_id)

What you can appeal on your game and every appeal of it: data.targets (Crossly's actions, a moderation hold, rejected versions, blocked assets; each with appealableUntil and its latest appeal) and data.appeals (newest first: kind, status open | upheld | overturned, reason, evidence, the reviewer's note).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.world.get_world_experience_moderation_appeal_response import GetWorldExperienceModerationAppealResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # What you can appeal on your game and every appeal of it: data.targets (Crossly's actions, a moderation hold, rejected versions, blocked assets; each with appealableUntil and its latest appeal) and data.appeals (newest first: kind, status open | upheld | overturned, reason, evidence, the reviewer's note).
        api_response = api_instance.get_world_experience_moderation_appeal(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_experience_moderation_appeal: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |

### Return type

**GetWorldExperienceModerationAppealResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_world_experience_place_draft**
> GetWorldExperiencePlaceDraftResponse get_world_experience_place_draft(experience_id, place_id)

The Studio draft of a place ({ world, place }, revision). Falls back to the current version, or an empty place.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.get_world_experience_place_draft_response import GetWorldExperiencePlaceDraftResponse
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
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    place_id = "placeId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # The Studio draft of a place ({ world, place }, revision). Falls back to the current version, or an empty place.
        api_response = api_instance.get_world_experience_place_draft(experience_id, place_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_experience_place_draft: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **place_id** | **str**|  |

### Return type

**GetWorldExperiencePlaceDraftResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_world_experience_publish**
> WorldExperienceResponse2 get_world_experience_publish(experience_id, request_id)

One publish with its review state and rollout.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.world_experience_response2 import WorldExperienceResponse2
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
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    request_id = "requestId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # One publish with its review state and rollout.
        api_response = api_instance.get_world_experience_publish(experience_id, request_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_experience_publish: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **request_id** | **str**|  |

### Return type

**WorldExperienceResponse2**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_world_experience_shop**
> GetWorldExperienceShopResponse get_world_experience_shop(experience_id)

An open experience's way back to commerce: its creator's shop and how many live listings it has.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.world.get_world_experience_shop_response import GetWorldExperienceShopResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # An open experience's way back to commerce: its creator's shop and how many live listings it has.
        api_response = api_instance.get_world_experience_shop(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_experience_shop: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |

### Return type

**GetWorldExperienceShopResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_world_experience_showcase**
> GetWorldExperienceShowcaseResponse get_world_experience_showcase(experience_id)

The listings the game's page showcases, and the owner's live Crossly listings that can be picked.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.get_world_experience_showcase_response import GetWorldExperienceShowcaseResponse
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
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # The listings the game's page showcases, and the owner's live Crossly listings that can be picked.
        api_response = api_instance.get_world_experience_showcase(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_experience_showcase: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |

### Return type

**GetWorldExperienceShowcaseResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_world_friend_playing**
> GetWorldFriendPlayingResponse get_world_friend_playing()

Your friends (mutual follows) and where each is playing right now, with the link that joins them.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.world.get_world_friend_playing_response import GetWorldFriendPlayingResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your friends (mutual follows) and where each is playing right now, with the link that joins them.
        api_response = api_instance.get_world_friend_playing()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_friend_playing: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetWorldFriendPlayingResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_world_game_by_game**
> GetWorldGameByGameResponse get_world_game_by_game(game)

A game's page, as the /games launcher shows it: the tile (players now, thumbs-up %, friends inside), description, tags, creator (Crossly for its own), rating with its content descriptors, visits, created and updated, release notes, gallery, what it sells (bought through Crossly checkout) and the Crossly World app link. :game is a Worlds experience id or any experience key.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.world.get_world_game_by_game_response import GetWorldGameByGameResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    game = "game_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # A game's page, as the /games launcher shows it: the tile (players now, thumbs-up %, friends inside), description, tags, creator (Crossly for its own), rating with its content descriptors, visits, created and updated, release notes, gallery, what it sells (bought through Crossly checkout) and the Crossly World app link. :game is a Worlds experience id or any experience key.
        api_response = api_instance.get_world_game_by_game(game)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_game_by_game: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **game** | **str**|  |

### Return type

**GetWorldGameByGameResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_world_game_mine**
> GetWorldGameMineResponse get_world_game_mine(game_id)

A game's summary: status, timeline, the sub-pages you may open, health and next steps.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.world.get_world_game_mine_response import GetWorldGameMineResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    game_id = "gameId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # A game's summary: status, timeline, the sub-pages you may open, health and next steps.
        api_response = api_instance.get_world_game_mine(game_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_game_mine: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **game_id** | **str**|  |

### Return type

**GetWorldGameMineResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_world_game_mine_assets_used**
> GetWorldGameMineAssetsUsedResponse get_world_game_mine_assets_used(game_id)

Everything a game's published build ships (Assets used): models, sounds, images, scripts, Toolbox assets and other files, each with the places that ship it. A 3D world reads each place's current version; a Classic game its latest reviewed package version.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.get_world_game_mine_assets_used_response import GetWorldGameMineAssetsUsedResponse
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
    api_instance = worlds_api.WorldsApi(api_client)
    game_id = "gameId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Everything a game's published build ships (Assets used): models, sounds, images, scripts, Toolbox assets and other files, each with the places that ship it. A 3D world reads each place's current version; a Classic game its latest reviewed package version.
        api_response = api_instance.get_world_game_mine_assets_used(game_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_game_mine_assets_used: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **game_id** | **str**|  |

### Return type

**GetWorldGameMineAssetsUsedResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_world_game_server**
> GetWorldGameServerResponse get_world_game_server(game)

A Crossly Carnival game's public servers that are up: players, max, whether a stranger still fits, your friends on each (friends' servers first, then the fullest with room); and the private servers you pay for. Join one with POST /v1/worlds/experiences/:id/join { serverId }.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.get_world_game_server_response import GetWorldGameServerResponse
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
    api_instance = worlds_api.WorldsApi(api_client)
    game = "game_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # A Crossly Carnival game's public servers that are up: players, max, whether a stranger still fits, your friends on each (friends' servers first, then the fullest with room); and the private servers you pay for. Join one with POST /v1/worlds/experiences/:id/join { serverId }.
        api_response = api_instance.get_world_game_server(game)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_game_server: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **game** | **str**|  |

### Return type

**GetWorldGameServerResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_world_link_card_game**
> WorldLinkResponse get_world_link_card_game(game)

Where to play a card game: Crossly's own game, its Commons tables, and creator worlds that tag it.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.common.world_link_response import WorldLinkResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    game = "game_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Where to play a card game: Crossly's own game, its Commons tables, and creator worlds that tag it.
        api_response = api_instance.get_world_link_card_game(game)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_link_card_game: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **game** | **str**|  |

### Return type

**WorldLinkResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_world_link_listing**
> WorldLinkResponse get_world_link_listing(slug)

\"Try it in Crossly Carnival\": open games whose live version shows this Crossly listing (its shop slug), then other games by the same seller. Links only: a sale is attributed to a game only through in-world touches its server reports.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.common.world_link_response import WorldLinkResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    slug = "slug_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # \"Try it in Crossly Carnival\": open games whose live version shows this Crossly listing (its shop slug), then other games by the same seller. Links only: a sale is attributed to a game only through in-world touches its server reports.
        api_response = api_instance.get_world_link_listing(slug)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_link_listing: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **slug** | **str**|  |

### Return type

**WorldLinkResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_world_link_seller**
> WorldLinkResponse get_world_link_seller(username)

\"Games by this seller\": the seller's open games, best first.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.common.world_link_response import WorldLinkResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    username = "username_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # \"Games by this seller\": the seller's open games, best first.
        api_response = api_instance.get_world_link_seller(username)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_link_seller: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **username** | **str**|  |

### Return type

**WorldLinkResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_world_mature**
> GetWorldMatureResponse get_world_mature()

Mature (17+) for this account: eligible or not, the steps still to take in order (birth month, ID check, opt-in; region, parental controls and safety holds are final), and the ID age check status.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.get_world_mature_response import GetWorldMatureResponse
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
    api_instance = worlds_api.WorldsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Mature (17+) for this account: eligible or not, the steps still to take in order (birth month, ID check, opt-in; region, parental controls and safety holds are final), and the ID age check status.
        api_response = api_instance.get_world_mature()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_mature: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetWorldMatureResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_world_me_pref**
> GetWorldMePrefResponse get_world_me_pref()

Your Crossly Carnival choices (whether games may see your Crossly wallet address).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.world.get_world_me_pref_response import GetWorldMePrefResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your Crossly Carnival choices (whether games may see your Crossly wallet address).
        api_response = api_instance.get_world_me_pref()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_me_pref: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetWorldMePrefResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_world_parental_children**
> WorldParentalResponse get_world_parental_children(child_id)

One linked account with ?days= (1-90) of playtime per experience.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.common.world_parental_response import WorldParentalResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    child_id = "childId_example" # str | 
    days = 3.14 # float |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # One linked account with ?days= (1-90) of playtime per experience.
        api_response = api_instance.get_world_parental_children(child_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_parental_children: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # One linked account with ?days= (1-90) of playtime per experience.
        api_response = api_instance.get_world_parental_children(child_id, days=days)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_parental_children: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **child_id** | **str**|  |
 **days** | **float**|  | [optional]

### Return type

**WorldParentalResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_world_parental_me**
> GetWorldParentalMeResponse get_world_parental_me()

This account's parent link: none, pending (an invite is out) or active (the parent's name and the limits they set).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.world.get_world_parental_me_response import GetWorldParentalMeResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # This account's parent link: none, pending (an invite is out) or active (the parent's name and the limits they set).
        api_response = api_instance.get_world_parental_me()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_parental_me: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetWorldParentalMeResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_world_plaza**
> GetWorldPlazaResponse get_world_plaza()

The Carnival Plaza district: the twelve-portal ring (a sponsored portal can only take the last slot, labelled), the new & rising row, the featured stage's editorial pick and four chart boards, with players now and friends inside.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.world.get_world_plaza_response import GetWorldPlazaResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # The Carnival Plaza district: the twelve-portal ring (a sponsored portal can only take the last slot, labelled), the new & rising row, the featured stage's editorial pick and four chart boards, with players now and friends inside.
        api_response = api_instance.get_world_plaza()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_plaza: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetWorldPlazaResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_world_policy_me**
> GetWorldPolicyMeResponse get_world_policy_me()

What this account may do in experiences, by age and region: chat level, purchases, paid random items, trading, links, ads, contests, rating ceiling — with the reason for each \"no\".

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.world.get_world_policy_me_response import GetWorldPolicyMeResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # What this account may do in experiences, by age and region: chat level, purchases, paid random items, trading, links, ads, contests, rating ceiling — with the reason for each \"no\".
        api_response = api_instance.get_world_policy_me()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_policy_me: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetWorldPolicyMeResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_world_rating_questionnaire**
> GetWorldRatingQuestionnaireResponse get_world_rating_questionnaire()

The content-rating questionnaire (IARC-aligned): every question and choice, the three ratings (Everyone, Teen 13+, Mature 17+), what is never allowed, and the regions where Mature is restricted.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.world.get_world_rating_questionnaire_response import GetWorldRatingQuestionnaireResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # The content-rating questionnaire (IARC-aligned): every question and choice, the three ratings (Everyone, Teen 13+, Mature 17+), what is never allowed, and the regions where Mature is restricted.
        api_response = api_instance.get_world_rating_questionnaire()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_rating_questionnaire: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**GetWorldRatingQuestionnaireResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_world_search**
> GetWorldSearchResponse get_world_search()

Search experiences by title, creator, tags and genre (typo-tolerant, synonyms such as obby / obstacle). Filters: genre, rating (everyone keeps to Everyone), device, players (one server holds at least N), minThumbs (percent), live, friends. No results suggests a chart.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.get_world_search_response import GetWorldSearchResponse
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
    api_instance = worlds_api.WorldsApi(api_client)
    q = "q_example" # str |  (optional)
    genre = "shopping" # str |  (optional)
    rating = "everyone" # str |  (optional)
    device = "desktop" # str |  (optional)
    players = 3.14 # float |  (optional)
    min_thumbs = 3.14 # float |  (optional)
    live = "0" # str |  (optional)
    friends = "0" # str |  (optional)
    limit = 3.14 # float |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Search experiences by title, creator, tags and genre (typo-tolerant, synonyms such as obby / obstacle). Filters: genre, rating (everyone keeps to Everyone), device, players (one server holds at least N), minThumbs (percent), live, friends. No results suggests a chart.
        api_response = api_instance.get_world_search(q=q, genre=genre, rating=rating, device=device, players=players, min_thumbs=min_thumbs, live=live, friends=friends, limit=limit)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_search: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **q** | **str**|  | [optional]
 **genre** | **str**|  | [optional]
 **rating** | **str**|  | [optional]
 **device** | **str**|  | [optional]
 **players** | **float**|  | [optional]
 **min_thumbs** | **float**|  | [optional]
 **live** | **str**|  | [optional]
 **friends** | **str**|  | [optional]
 **limit** | **float**|  | [optional]

### Return type

**GetWorldSearchResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_world_transfer_request**
> WorldResponse2 get_world_transfer_request(request_id)

One ownership transfer request (only its two people can read it), with the actions you may take.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.world_response2 import WorldResponse2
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
    api_instance = worlds_api.WorldsApi(api_client)
    request_id = "requestId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # One ownership transfer request (only its two people can read it), with the actions you may take.
        api_response = api_instance.get_world_transfer_request(request_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_transfer_request: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **request_id** | **str**|  |

### Return type

**WorldResponse2**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **get_world_transparency**
> GetWorldTransparencyResponse get_world_transparency(month)

One month's transparency report (YYYY-MM): reports by reason and source, decisions and median time to decide, actions by kind and issuer, appeals and overturn rate, publish reviews, second reviews of creator bans.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.get_world_transparency_response import GetWorldTransparencyResponse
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
    api_instance = worlds_api.WorldsApi(api_client)
    month = "month_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # One month's transparency report (YYYY-MM): reports by reason and source, decisions and median time to decide, actions by kind and issuer, appeals and overturn rate, publish reviews, second reviews of creator bans.
        api_response = api_instance.get_world_transparency(month)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->get_world_transparency: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **month** | **str**|  |

### Return type

**GetWorldTransparencyResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_world_appeals**
> ListWorldAppealsResponse list_world_appeals()

Your appeals and their decisions.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.list_world_appeals_response import ListWorldAppealsResponse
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
    api_instance = worlds_api.WorldsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your appeals and their decisions.
        api_response = api_instance.list_world_appeals()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->list_world_appeals: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListWorldAppealsResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_world_experience_alerts**
> ListWorldExperienceAlertsResponse list_world_experience_alerts(experience_id)

Alerts that fired, newest first.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.list_world_experience_alerts_response import ListWorldExperienceAlertsResponse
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
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    limit = 3.14 # float |  (optional)
    cursor = "cursor_example" # str |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Alerts that fired, newest first.
        api_response = api_instance.list_world_experience_alerts(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->list_world_experience_alerts: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Alerts that fired, newest first.
        api_response = api_instance.list_world_experience_alerts(experience_id, limit=limit, cursor=cursor)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->list_world_experience_alerts: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **limit** | **float**|  | [optional]
 **cursor** | **str**|  | [optional]

### Return type

**ListWorldExperienceAlertsResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_world_experience_audit**
> ListWorldExperienceAuditResponse list_world_experience_audit(experience_id)

The live-ops audit log: every config, experiment, event and alert change, who made it, when.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.list_world_experience_audit_response import ListWorldExperienceAuditResponse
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
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    limit = 3.14 # float |  (optional)
    cursor = "cursor_example" # str |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # The live-ops audit log: every config, experiment, event and alert change, who made it, when.
        api_response = api_instance.list_world_experience_audit(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->list_world_experience_audit: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # The live-ops audit log: every config, experiment, event and alert change, who made it, when.
        api_response = api_instance.list_world_experience_audit(experience_id, limit=limit, cursor=cursor)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->list_world_experience_audit: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **limit** | **float**|  | [optional]
 **cursor** | **str**|  | [optional]

### Return type

**ListWorldExperienceAuditResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_world_experience_bans**
> ListWorldExperienceBansResponse list_world_experience_bans(experience_id)

Players banned from your experience (by pairwise sub), oldest first (cursor).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.list_world_experience_bans_response import ListWorldExperienceBansResponse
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
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    cursor = "cursor_example" # str |  (optional)
    limit = 3.14 # float |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Players banned from your experience (by pairwise sub), oldest first (cursor).
        api_response = api_instance.list_world_experience_bans(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->list_world_experience_bans: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Players banned from your experience (by pairwise sub), oldest first (cursor).
        api_response = api_instance.list_world_experience_bans(experience_id, cursor=cursor, limit=limit)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->list_world_experience_bans: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **cursor** | **str**|  | [optional]
 **limit** | **float**|  | [optional]

### Return type

**ListWorldExperienceBansResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_world_experience_config_versions**
> ListWorldExperienceConfigVersionsResponse list_world_experience_config_versions(experience_id)

Config history, newest first: who changed which keys, when.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.world.list_world_experience_config_versions_response import ListWorldExperienceConfigVersionsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    limit = 3.14 # float |  (optional)
    cursor = "cursor_example" # str |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Config history, newest first: who changed which keys, when.
        api_response = api_instance.list_world_experience_config_versions(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->list_world_experience_config_versions: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Config history, newest first: who changed which keys, when.
        api_response = api_instance.list_world_experience_config_versions(experience_id, limit=limit, cursor=cursor)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->list_world_experience_config_versions: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **limit** | **float**|  | [optional]
 **cursor** | **str**|  | [optional]

### Return type

**ListWorldExperienceConfigVersionsResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_world_experience_events**
> ListWorldExperienceEventsResponse list_world_experience_events(experience_id)

Scheduled and live events (?includeEnded=true for history).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.list_world_experience_events_response import ListWorldExperienceEventsResponse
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
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    include_ended = "true" # str |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Scheduled and live events (?includeEnded=true for history).
        api_response = api_instance.list_world_experience_events(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->list_world_experience_events: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Scheduled and live events (?includeEnded=true for history).
        api_response = api_instance.list_world_experience_events(experience_id, include_ended=include_ended)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->list_world_experience_events: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **include_ended** | **str**|  | [optional]

### Return type

**ListWorldExperienceEventsResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_world_experience_experiments**
> ListWorldExperienceExperimentsResponse list_world_experience_experiments(experience_id)

A/B experiments, newest first, with their live verdict.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.list_world_experience_experiments_response import ListWorldExperienceExperimentsResponse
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
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # A/B experiments, newest first, with their live verdict.
        api_response = api_instance.list_world_experience_experiments(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->list_world_experience_experiments: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |

### Return type

**ListWorldExperienceExperimentsResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_world_experience_moderation_reports**
> ListWorldExperienceModerationReportsResponse list_world_experience_moderation_reports(experience_id)

Reports about your experience, newest first (cursor). Reporter identity, account ids and other players' words are removed.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.world.list_world_experience_moderation_reports_response import ListWorldExperienceModerationReportsResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    cursor = "cursor_example" # str |  (optional)
    limit = 3.14 # float |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Reports about your experience, newest first (cursor). Reporter identity, account ids and other players' words are removed.
        api_response = api_instance.list_world_experience_moderation_reports(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->list_world_experience_moderation_reports: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Reports about your experience, newest first (cursor). Reporter identity, account ids and other players' words are removed.
        api_response = api_instance.list_world_experience_moderation_reports(experience_id, cursor=cursor, limit=limit)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->list_world_experience_moderation_reports: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **cursor** | **str**|  | [optional]
 **limit** | **float**|  | [optional]

### Return type

**ListWorldExperienceModerationReportsResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_world_experience_place_publishes**
> ListWorldExperiencePlacePublishesResponse list_world_experience_place_publishes(experience_id, place_id)

Publishes of a place, newest first: state, checks, rating, access, review, rollout.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.list_world_experience_place_publishes_response import ListWorldExperiencePlacePublishesResponse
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
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    place_id = "placeId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Publishes of a place, newest first: state, checks, rating, access, review, rollout.
        api_response = api_instance.list_world_experience_place_publishes(experience_id, place_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->list_world_experience_place_publishes: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **place_id** | **str**|  |

### Return type

**ListWorldExperiencePlacePublishesResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_world_experience_place_versions**
> ListWorldExperiencePlaceVersionsResponse list_world_experience_place_versions(experience_id, place_id)

Version history of a place, newest first; `current` marks the live one.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.list_world_experience_place_versions_response import ListWorldExperiencePlaceVersionsResponse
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
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    place_id = "placeId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Version history of a place, newest first; `current` marks the live one.
        api_response = api_instance.list_world_experience_place_versions(experience_id, place_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->list_world_experience_place_versions: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **place_id** | **str**|  |

### Return type

**ListWorldExperiencePlaceVersionsResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_world_experience_places**
> ListWorldExperiencePlacesResponse list_world_experience_places(experience_id)

The places of an experience, start place first.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.world.list_world_experience_places_response import ListWorldExperiencePlacesResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # The places of an experience, start place first.
        api_response = api_instance.list_world_experience_places(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->list_world_experience_places: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |

### Return type

**ListWorldExperiencePlacesResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_world_experience_playtesters**
> ListWorldExperiencePlaytestersResponse list_world_experience_playtesters(experience_id)

People who may join while the game is private.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.world.list_world_experience_playtesters_response import ListWorldExperiencePlaytestersResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # People who may join while the game is private.
        api_response = api_instance.list_world_experience_playtesters(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->list_world_experience_playtesters: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |

### Return type

**ListWorldExperiencePlaytestersResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_world_experience_servers**
> ListWorldExperienceServersResponse list_world_experience_servers(experience_id)

Live servers: place, version, region, players, health.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.world.list_world_experience_servers_response import ListWorldExperienceServersResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 

    # example passing only required values which don't have defaults set
    try:
        # Live servers: place, version, region, players, health.
        api_response = api_instance.list_world_experience_servers(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->list_world_experience_servers: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |

### Return type

**ListWorldExperienceServersResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_world_experiences**
> ListWorldExperiencesResponse list_world_experiences()

Your experiences, newest first; cursor-paged (?cursor=&limit=).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.world.list_world_experiences_response import ListWorldExperiencesResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    cursor = "cursor_example" # str |  (optional)
    limit = 3.14 # float |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Your experiences, newest first; cursor-paged (?cursor=&limit=).
        api_response = api_instance.list_world_experiences(cursor=cursor, limit=limit)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->list_world_experiences: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **cursor** | **str**|  | [optional]
 **limit** | **float**|  | [optional]

### Return type

**ListWorldExperiencesResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_world_favorites**
> ListWorldRecentResponse list_world_favorites()

Your favourite experiences that are still open, newest first.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.list_world_recent_response import ListWorldRecentResponse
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
    api_instance = worlds_api.WorldsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Your favourite experiences that are still open, newest first.
        api_response = api_instance.list_world_favorites()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->list_world_favorites: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListWorldRecentResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_world_game_mine**
> ListWorldGameMineResponse list_world_game_mine()

Every game you own or collaborate on, 3D worlds and Classic, filtered (?q&status&engine&genre&template&owner&flag&sort; sort=revenue = highest earning first). Each row carries revenueCents: your creator-ledger earnings from it in USD cents (null for Classic).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.world.list_world_game_mine_response import ListWorldGameMineResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    q = "q_example" # str |  (optional)
    status = "active" # str |  (optional)
    engine = "all" # str |  (optional)
    genre = "genre_example" # str |  (optional)
    template = "template_example" # str |  (optional)
    owner = "all" # str |  (optional)
    flag = "all" # str |  (optional)
    sort = "name" # str |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Every game you own or collaborate on, 3D worlds and Classic, filtered (?q&status&engine&genre&template&owner&flag&sort; sort=revenue = highest earning first). Each row carries revenueCents: your creator-ledger earnings from it in USD cents (null for Classic).
        api_response = api_instance.list_world_game_mine(q=q, status=status, engine=engine, genre=genre, template=template, owner=owner, flag=flag, sort=sort)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->list_world_game_mine: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **q** | **str**|  | [optional]
 **status** | **str**|  | [optional]
 **engine** | **str**|  | [optional]
 **genre** | **str**|  | [optional]
 **template** | **str**|  | [optional]
 **owner** | **str**|  | [optional]
 **flag** | **str**|  | [optional]
 **sort** | **str**|  | [optional]

### Return type

**ListWorldGameMineResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_world_parental_children**
> ListWorldParentalChildrenResponse list_world_parental_children()

Accounts you are the linked parent of: limits (max rating, chat, monthly spend), spend this month, and the last 7 days of playtime per experience.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.list_world_parental_children_response import ListWorldParentalChildrenResponse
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
    api_instance = worlds_api.WorldsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Accounts you are the linked parent of: limits (max rating, chat, monthly spend), spend this month, and the last 7 days of playtime per experience.
        api_response = api_instance.list_world_parental_children()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->list_world_parental_children: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListWorldParentalChildrenResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_world_recent**
> ListWorldRecentResponse list_world_recent()

Continue playing: what you played in the last 90 days that is still open, newest first (from what the servers recorded).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.list_world_recent_response import ListWorldRecentResponse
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
    api_instance = worlds_api.WorldsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Continue playing: what you played in the last 90 days that is still open, newest first (from what the servers recorded).
        api_response = api_instance.list_world_recent()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->list_world_recent: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListWorldRecentResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_world_regions**
> ListWorldRegionsResponse list_world_regions()

Live server regions with a probe URL each: GET it a few times, send the round trips as `pings` with the join to land in the nearest region.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.list_world_regions_response import ListWorldRegionsResponse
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
    api_instance = worlds_api.WorldsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Live server regions with a probe URL each: GET it a few times, send the round trips as `pings` with the join to land in the nearest region.
        api_response = api_instance.list_world_regions()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->list_world_regions: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListWorldRegionsResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_world_shop_listings**
> ListWorldShopListingsResponse list_world_shop_listings()

Your live Crossly listings a game can show and sell (shop objects bind to their id).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.list_world_shop_listings_response import ListWorldShopListingsResponse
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
    api_instance = worlds_api.WorldsApi(api_client)
    q = "q_example" # str |  (optional)
    limit = 3.14 # float |  (optional)
    experience_id = "experienceId_example" # str |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Your live Crossly listings a game can show and sell (shop objects bind to their id).
        api_response = api_instance.list_world_shop_listings(q=q, limit=limit, experience_id=experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->list_world_shop_listings: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **q** | **str**|  | [optional]
 **limit** | **float**|  | [optional]
 **experience_id** | **str**|  | [optional]

### Return type

**ListWorldShopListingsResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_world_transfer_requests**
> ListWorldTransferRequestsResponse list_world_transfer_requests()

Ownership transfer requests you were asked (incoming) or sent (outgoing), newest first (?direction&status&experienceId).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.list_world_transfer_requests_response import ListWorldTransferRequestsResponse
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
    api_instance = worlds_api.WorldsApi(api_client)
    direction = "all" # str |  (optional)
    status = "all" # str |  (optional)
    experience_id = "experienceId_example" # str |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Ownership transfer requests you were asked (incoming) or sent (outgoing), newest first (?direction&status&experienceId).
        api_response = api_instance.list_world_transfer_requests(direction=direction, status=status, experience_id=experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->list_world_transfer_requests: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **direction** | **str**|  | [optional]
 **status** | **str**|  | [optional]
 **experience_id** | **str**|  | [optional]

### Return type

**ListWorldTransferRequestsResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **list_world_transparency**
> ListWorldTransparencyResponse list_world_transparency()

Published monthly transparency reports, newest first: reports received and actions taken, by type (counts only).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.list_world_transparency_response import ListWorldTransparencyResponse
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
    api_instance = worlds_api.WorldsApi(api_client)

    # example, this endpoint has no required or optional parameters
    try:
        # Published monthly transparency reports, newest first: reports received and actions taken, by type (counts only).
        api_response = api_instance.list_world_transparency()
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->list_world_transparency: %s\n" % e)
```


### Parameters
This endpoint does not need any parameter.

### Return type

**ListWorldTransparencyResponse**

### Authorization

[PersonalAccessToken](../README.md#PersonalAccessToken)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Error |  -  |
**401** | Error |  -  |
**403** | Error |  -  |
**404** | Error |  -  |
**429** | Error |  -  |
**500** | Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

# **update_world_experience**
> WorldExperienceResponse update_world_experience(experience_id)

Edit name, description, genre, rating or icon.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.world.update_world_experience_request import UpdateWorldExperienceRequest
from crossly.model.common.world_experience_response import WorldExperienceResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    update_world_experience_request = UpdateWorldExperienceRequest(
        name="name_example",
        description="description_example",
        genre="genre_example",
        rating="everyone",
        icon_url="icon_url_example",
        tags=[
            "tags_example",
        ],
        devices=[
            "devices_example",
        ],
        languages=[
            "languages_example",
        ],
        social_links=[
            KindUrl(
                kind="kind_example",
                url="url_example",
            ),
        ],
    ) # UpdateWorldExperienceRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Edit name, description, genre, rating or icon.
        api_response = api_instance.update_world_experience(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->update_world_experience: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Edit name, description, genre, rating or icon.
        api_response = api_instance.update_world_experience(experience_id, update_world_experience_request=update_world_experience_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->update_world_experience: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **update_world_experience_request** | **UpdateWorldExperienceRequest**|  | [optional]

### Return type

**WorldExperienceResponse**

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

# **update_world_experience_access_limit**
> GetWorldExperienceAccessLimitResponse update_world_experience_access_limit(experience_id)

Limit who can play: { crewOnly } (only members of the owner's crew), { countryMode: all|allow|block, countries: ['US', ...] }. The owner and team are never limited.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.update_world_experience_access_limit_request import UpdateWorldExperienceAccessLimitRequest
from crossly.model.world.get_world_experience_access_limit_response import GetWorldExperienceAccessLimitResponse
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
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    update_world_experience_access_limit_request = UpdateWorldExperienceAccessLimitRequest(
        crew_only=True,
        country_mode="allow",
        countries=[
            "countries_example",
        ],
    ) # UpdateWorldExperienceAccessLimitRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Limit who can play: { crewOnly } (only members of the owner's crew), { countryMode: all|allow|block, countries: ['US', ...] }. The owner and team are never limited.
        api_response = api_instance.update_world_experience_access_limit(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->update_world_experience_access_limit: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Limit who can play: { crewOnly } (only members of the owner's crew), { countryMode: all|allow|block, countries: ['US', ...] }. The owner and team are never limited.
        api_response = api_instance.update_world_experience_access_limit(experience_id, update_world_experience_access_limit_request=update_world_experience_access_limit_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->update_world_experience_access_limit: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **update_world_experience_access_limit_request** | **UpdateWorldExperienceAccessLimitRequest**|  | [optional]

### Return type

**GetWorldExperienceAccessLimitResponse**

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

# **update_world_experience_alert_setting**
> GetWorldExperienceAlertSettingResponse update_world_experience_alert_setting(experience_id)

Change alert rules and quiet hours.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.world.update_world_experience_alert_setting_request import UpdateWorldExperienceAlertSettingRequest
from crossly.model.world.get_world_experience_alert_setting_response import GetWorldExperienceAlertSettingResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    update_world_experience_alert_setting_request = UpdateWorldExperienceAlertSettingRequest(
        quiet_start=3.14,
        quiet_end=3.14,
        utc_offset_min=3.14,
        rules=[
            UpdateWorldExperienceAlertSettingRequestRules(
                kind="crash_spike",
                enabled=True,
                threshold=3.14,
                inbox=True,
                webhook=True,
            ),
        ],
    ) # UpdateWorldExperienceAlertSettingRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Change alert rules and quiet hours.
        api_response = api_instance.update_world_experience_alert_setting(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->update_world_experience_alert_setting: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Change alert rules and quiet hours.
        api_response = api_instance.update_world_experience_alert_setting(experience_id, update_world_experience_alert_setting_request=update_world_experience_alert_setting_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->update_world_experience_alert_setting: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **update_world_experience_alert_setting_request** | **UpdateWorldExperienceAlertSettingRequest**|  | [optional]

### Return type

**GetWorldExperienceAlertSettingResponse**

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

# **update_world_experience_chat_setting**
> GetWorldExperienceChatSettingResponse update_world_experience_chat_setting(experience_id)

Turn text chat off or use the strict filter for everyone (never looser than the platform).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.get_world_experience_chat_setting_response import GetWorldExperienceChatSettingResponse
from crossly.model.world.update_world_experience_chat_setting_request import UpdateWorldExperienceChatSettingRequest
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
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    update_world_experience_chat_setting_request = UpdateWorldExperienceChatSettingRequest(
        text_chat=True,
        filter="standard",
    ) # UpdateWorldExperienceChatSettingRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Turn text chat off or use the strict filter for everyone (never looser than the platform).
        api_response = api_instance.update_world_experience_chat_setting(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->update_world_experience_chat_setting: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Turn text chat off or use the strict filter for everyone (never looser than the platform).
        api_response = api_instance.update_world_experience_chat_setting(experience_id, update_world_experience_chat_setting_request=update_world_experience_chat_setting_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->update_world_experience_chat_setting: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **update_world_experience_chat_setting_request** | **UpdateWorldExperienceChatSettingRequest**|  | [optional]

### Return type

**GetWorldExperienceChatSettingResponse**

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

# **update_world_experience_config**
> WorldExperienceConfigResponse update_world_experience_config(experience_id)

Save the whole config document. Running servers get it within seconds (ConfigService.Changed). baseVersion guards against overwriting a newer save (409).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.update_world_experience_config_request import UpdateWorldExperienceConfigRequest
from crossly.model.common.error import Error
from crossly.model.common.world_experience_config_response import WorldExperienceConfigResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    update_world_experience_config_request = UpdateWorldExperienceConfigRequest(
        values={
            "key": None,
        },
        rules=[
            None,
        ],
        base_version=3.14,
        note="note_example",
    ) # UpdateWorldExperienceConfigRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Save the whole config document. Running servers get it within seconds (ConfigService.Changed). baseVersion guards against overwriting a newer save (409).
        api_response = api_instance.update_world_experience_config(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->update_world_experience_config: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Save the whole config document. Running servers get it within seconds (ConfigService.Changed). baseVersion guards against overwriting a newer save (409).
        api_response = api_instance.update_world_experience_config(experience_id, update_world_experience_config_request=update_world_experience_config_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->update_world_experience_config: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **update_world_experience_config_request** | **UpdateWorldExperienceConfigRequest**|  | [optional]

### Return type

**WorldExperienceConfigResponse**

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

# **update_world_experience_config_value**
> WorldExperienceConfigResponse update_world_experience_config_value(experience_id)

Set and/or remove individual config keys.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.update_world_experience_config_value_request import UpdateWorldExperienceConfigValueRequest
from crossly.model.common.error import Error
from crossly.model.common.world_experience_config_response import WorldExperienceConfigResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    update_world_experience_config_value_request = UpdateWorldExperienceConfigValueRequest(
        set={
            "key": None,
        },
        remove=[
            "remove_example",
        ],
        note="note_example",
    ) # UpdateWorldExperienceConfigValueRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Set and/or remove individual config keys.
        api_response = api_instance.update_world_experience_config_value(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->update_world_experience_config_value: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Set and/or remove individual config keys.
        api_response = api_instance.update_world_experience_config_value(experience_id, update_world_experience_config_value_request=update_world_experience_config_value_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->update_world_experience_config_value: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **update_world_experience_config_value_request** | **UpdateWorldExperienceConfigValueRequest**|  | [optional]

### Return type

**WorldExperienceConfigResponse**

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

# **update_world_experience_event**
> WorldExperienceEventResponse update_world_experience_event(experience_id, event_id)

Reschedule or change a scheduled event; a live event may only move its end.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.world.update_world_experience_event_request import UpdateWorldExperienceEventRequest
from crossly.model.common.world_experience_event_response import WorldExperienceEventResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    event_id = "eventId_example" # str | 
    update_world_experience_event_request = UpdateWorldExperienceEventRequest(
        name="name_example",
        starts_at="starts_at_example",
        ends_at="ends_at_example",
        values={
            "key": None,
        },
        topic="topic_example",
    ) # UpdateWorldExperienceEventRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Reschedule or change a scheduled event; a live event may only move its end.
        api_response = api_instance.update_world_experience_event(experience_id, event_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->update_world_experience_event: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Reschedule or change a scheduled event; a live event may only move its end.
        api_response = api_instance.update_world_experience_event(experience_id, event_id, update_world_experience_event_request=update_world_experience_event_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->update_world_experience_event: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **event_id** | **str**|  |
 **update_world_experience_event_request** | **UpdateWorldExperienceEventRequest**|  | [optional]

### Return type

**WorldExperienceEventResponse**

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

# **update_world_experience_experiment**
> WorldExperienceExperimentResponse update_world_experience_experiment(experience_id, experiment_id)

Edit a draft (a running experiment may only rename or reword).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.update_world_experience_experiment_request import UpdateWorldExperienceExperimentRequest
from crossly.model.common.world_experience_experiment_response import WorldExperienceExperimentResponse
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
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    experiment_id = "experimentId_example" # str | 
    update_world_experience_experiment_request = UpdateWorldExperienceExperimentRequest(
        name="name_example",
        primary_metric="primary_metric_example",
        variants=[
            CreateWorldExperienceExperimentRequestVariants(
                name="name_example",
                weight=3.14,
                values={
                    "key": None,
                },
            ),
        ],
        min_days=3.14,
        hypothesis="hypothesis_example",
        targeting={
            "key": None,
        },
        guardrails=[
            CreateWorldExperienceExperimentRequestGuardrails(
                metric="metric_example",
                tolerance=3.14,
            ),
        ],
        holdout_pct=3.14,
    ) # UpdateWorldExperienceExperimentRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Edit a draft (a running experiment may only rename or reword).
        api_response = api_instance.update_world_experience_experiment(experience_id, experiment_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->update_world_experience_experiment: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Edit a draft (a running experiment may only rename or reword).
        api_response = api_instance.update_world_experience_experiment(experience_id, experiment_id, update_world_experience_experiment_request=update_world_experience_experiment_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->update_world_experience_experiment: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **experiment_id** | **str**|  |
 **update_world_experience_experiment_request** | **UpdateWorldExperienceExperimentRequest**|  | [optional]

### Return type

**WorldExperienceExperimentResponse**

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

# **update_world_experience_localization**
> WorldExperienceLocalizationResponse update_world_experience_localization(experience_id)

Save languages: { locales: { es: { name, description, strings: { \"shop.title\": \"Tienda\" } } } }. Each language sent replaces that language; the rest stay. English holds the source string table (its name and description are the Details).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.update_world_experience_localization_request import UpdateWorldExperienceLocalizationRequest
from crossly.model.common.error import Error
from crossly.model.common.world_experience_localization_response import WorldExperienceLocalizationResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    update_world_experience_localization_request = UpdateWorldExperienceLocalizationRequest(
        locales={
            "key": None,
        },
    ) # UpdateWorldExperienceLocalizationRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Save languages: { locales: { es: { name, description, strings: { \"shop.title\": \"Tienda\" } } } }. Each language sent replaces that language; the rest stay. English holds the source string table (its name and description are the Details).
        api_response = api_instance.update_world_experience_localization(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->update_world_experience_localization: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Save languages: { locales: { es: { name, description, strings: { \"shop.title\": \"Tienda\" } } } }. Each language sent replaces that language; the rest stay. English holds the source string table (its name and description are the Details).
        api_response = api_instance.update_world_experience_localization(experience_id, update_world_experience_localization_request=update_world_experience_localization_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->update_world_experience_localization: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **update_world_experience_localization_request** | **UpdateWorldExperienceLocalizationRequest**|  | [optional]

### Return type

**WorldExperienceLocalizationResponse**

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

# **update_world_experience_maturity**
> UpdateWorldExperienceMaturityResponse update_world_experience_maturity(experience_id)

Answer the questionnaire: { answers }. A stricter rating applies now; a looser or first Mature rating waits for the next reviewed publish (takesEffect).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.create_world_rating_compute_request import CreateWorldRatingComputeRequest
from crossly.model.world.update_world_experience_maturity_response import UpdateWorldExperienceMaturityResponse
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
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    create_world_rating_compute_request = CreateWorldRatingComputeRequest(
        answers={
            "key": None,
        },
    ) # CreateWorldRatingComputeRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Answer the questionnaire: { answers }. A stricter rating applies now; a looser or first Mature rating waits for the next reviewed publish (takesEffect).
        api_response = api_instance.update_world_experience_maturity(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->update_world_experience_maturity: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Answer the questionnaire: { answers }. A stricter rating applies now; a looser or first Mature rating waits for the next reviewed publish (takesEffect).
        api_response = api_instance.update_world_experience_maturity(experience_id, create_world_rating_compute_request=create_world_rating_compute_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->update_world_experience_maturity: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **create_world_rating_compute_request** | **CreateWorldRatingComputeRequest**|  | [optional]

### Return type

**UpdateWorldExperienceMaturityResponse**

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

# **update_world_experience_place**
> WorldExperiencePlaceResponse update_world_experience_place(experience_id, place_id)

Place settings: name, max players (1-50), fill target, social slots, empty shutdown.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.error import Error
from crossly.model.common.world_experience_place_response import WorldExperiencePlaceResponse
from crossly.model.world.create_world_experience_place_request import CreateWorldExperiencePlaceRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    place_id = "placeId_example" # str | 
    create_world_experience_place_request = CreateWorldExperiencePlaceRequest(
        name="name_example",
        max_players=3.14,
        fill_target_pct=3.14,
        social_slots=3.14,
        empty_shutdown_s=3.14,
    ) # CreateWorldExperiencePlaceRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Place settings: name, max players (1-50), fill target, social slots, empty shutdown.
        api_response = api_instance.update_world_experience_place(experience_id, place_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->update_world_experience_place: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Place settings: name, max players (1-50), fill target, social slots, empty shutdown.
        api_response = api_instance.update_world_experience_place(experience_id, place_id, create_world_experience_place_request=create_world_experience_place_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->update_world_experience_place: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **place_id** | **str**|  |
 **create_world_experience_place_request** | **CreateWorldExperiencePlaceRequest**|  | [optional]

### Return type

**WorldExperiencePlaceResponse**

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

# **update_world_experience_place_draft**
> GetWorldExperiencePlaceDraftResponse update_world_experience_place_draft(experience_id, place_id)

Save the draft. baseRevision is the revision you loaded (0 for none); a newer save elsewhere answers 409 draft_conflict.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.get_world_experience_place_draft_response import GetWorldExperiencePlaceDraftResponse
from crossly.model.world.update_world_experience_place_draft_request import UpdateWorldExperiencePlaceDraftRequest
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
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    place_id = "placeId_example" # str | 
    update_world_experience_place_draft_request = UpdateWorldExperiencePlaceDraftRequest(
        project=None,
        base_revision=3.14,
    ) # UpdateWorldExperiencePlaceDraftRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Save the draft. baseRevision is the revision you loaded (0 for none); a newer save elsewhere answers 409 draft_conflict.
        api_response = api_instance.update_world_experience_place_draft(experience_id, place_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->update_world_experience_place_draft: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Save the draft. baseRevision is the revision you loaded (0 for none); a newer save elsewhere answers 409 draft_conflict.
        api_response = api_instance.update_world_experience_place_draft(experience_id, place_id, update_world_experience_place_draft_request=update_world_experience_place_draft_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->update_world_experience_place_draft: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **place_id** | **str**|  |
 **update_world_experience_place_draft_request** | **UpdateWorldExperiencePlaceDraftRequest**|  | [optional]

### Return type

**GetWorldExperiencePlaceDraftResponse**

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

# **update_world_experience_place_version_note**
> UpdateWorldExperiencePlaceVersionNoteResponse update_world_experience_place_version_note(experience_id, place_id, version_id)

Edit a release version's changelog (the game page's What's new): { notes } up to 2000 characters.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.update_world_experience_place_version_note_response import UpdateWorldExperiencePlaceVersionNoteResponse
from crossly.model.common.error import Error
from crossly.model.world.update_world_experience_place_version_note_request import UpdateWorldExperiencePlaceVersionNoteRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    place_id = "placeId_example" # str | 
    version_id = "versionId_example" # str | 
    update_world_experience_place_version_note_request = UpdateWorldExperiencePlaceVersionNoteRequest(
        notes="notes_example",
    ) # UpdateWorldExperiencePlaceVersionNoteRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Edit a release version's changelog (the game page's What's new): { notes } up to 2000 characters.
        api_response = api_instance.update_world_experience_place_version_note(experience_id, place_id, version_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->update_world_experience_place_version_note: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Edit a release version's changelog (the game page's What's new): { notes } up to 2000 characters.
        api_response = api_instance.update_world_experience_place_version_note(experience_id, place_id, version_id, update_world_experience_place_version_note_request=update_world_experience_place_version_note_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->update_world_experience_place_version_note: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **place_id** | **str**|  |
 **version_id** | **str**|  |
 **update_world_experience_place_version_note_request** | **UpdateWorldExperiencePlaceVersionNoteRequest**|  | [optional]

### Return type

**UpdateWorldExperiencePlaceVersionNoteResponse**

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

# **update_world_experience_publish**
> WorldExperienceResponse2 update_world_experience_publish(experience_id, request_id)

Steps 2–5: details, rating questionnaire answers, access (private | friends | unlisted | public), money review acknowledgement.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.world_experience_response2 import WorldExperienceResponse2
from crossly.model.common.error import Error
from crossly.model.world.update_world_experience_publish_request import UpdateWorldExperiencePublishRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    request_id = "requestId_example" # str | 
    update_world_experience_publish_request = UpdateWorldExperiencePublishRequest(
        details=UpdateWorldExperiencePublishRequestDetails(
            name="name_example",
            description="description_example",
            genre="genre_example",
            tags=[
                "tags_example",
            ],
            max_players=3.14,
            devices=[
                "devices_example",
            ],
            icon_url="icon_url_example",
            notes="notes_example",
        ),
        rating_answers={
            "key": None,
        },
        access="access_example",
        money_acknowledged=True,
    ) # UpdateWorldExperiencePublishRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Steps 2–5: details, rating questionnaire answers, access (private | friends | unlisted | public), money review acknowledgement.
        api_response = api_instance.update_world_experience_publish(experience_id, request_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->update_world_experience_publish: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Steps 2–5: details, rating questionnaire answers, access (private | friends | unlisted | public), money review acknowledgement.
        api_response = api_instance.update_world_experience_publish(experience_id, request_id, update_world_experience_publish_request=update_world_experience_publish_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->update_world_experience_publish: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **request_id** | **str**|  |
 **update_world_experience_publish_request** | **UpdateWorldExperiencePublishRequest**|  | [optional]

### Return type

**WorldExperienceResponse2**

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

# **update_world_experience_showcase**
> UpdateWorldExperienceShowcaseResponse update_world_experience_showcase(experience_id)

Set the showcased listings: { listingIds } (Crossly shop slugs of the owner's live listings, max 12, in order).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.brand.update_brand_drop_listing_request import UpdateBrandDropListingRequest
from crossly.model.world.update_world_experience_showcase_response import UpdateWorldExperienceShowcaseResponse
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
    api_instance = worlds_api.WorldsApi(api_client)
    experience_id = "experienceId_example" # str | 
    update_brand_drop_listing_request = UpdateBrandDropListingRequest(
        listing_ids=[
            "listing_ids_example",
        ],
    ) # UpdateBrandDropListingRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Set the showcased listings: { listingIds } (Crossly shop slugs of the owner's live listings, max 12, in order).
        api_response = api_instance.update_world_experience_showcase(experience_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->update_world_experience_showcase: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Set the showcased listings: { listingIds } (Crossly shop slugs of the owner's live listings, max 12, in order).
        api_response = api_instance.update_world_experience_showcase(experience_id, update_brand_drop_listing_request=update_brand_drop_listing_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->update_world_experience_showcase: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experience_id** | **str**|  |
 **update_brand_drop_listing_request** | **UpdateBrandDropListingRequest**|  | [optional]

### Return type

**UpdateWorldExperienceShowcaseResponse**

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

# **update_world_favorite**
> WorldResponse3 update_world_favorite()

Favourite or un-favourite an experience (idempotent).

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.world_response3 import WorldResponse3
from crossly.model.world.update_world_favorite_request import UpdateWorldFavoriteRequest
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
    api_instance = worlds_api.WorldsApi(api_client)
    update_world_favorite_request = UpdateWorldFavoriteRequest(
        key="key_example",
        favorite=True,
    ) # UpdateWorldFavoriteRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Favourite or un-favourite an experience (idempotent).
        api_response = api_instance.update_world_favorite(update_world_favorite_request=update_world_favorite_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->update_world_favorite: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_world_favorite_request** | **UpdateWorldFavoriteRequest**|  | [optional]

### Return type

**WorldResponse3**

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

# **update_world_mature**
> GetWorldMatureResponse update_world_mature()

Switch \"Show Mature experiences\" on or off: { showMature }. On is refused while a final step blocks (too young, region, parental controls, safety hold); it never skips the ID check.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.update_world_mature_request import UpdateWorldMatureRequest
from crossly.model.world.get_world_mature_response import GetWorldMatureResponse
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
    api_instance = worlds_api.WorldsApi(api_client)
    update_world_mature_request = UpdateWorldMatureRequest(
        show_mature=True,
    ) # UpdateWorldMatureRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Switch \"Show Mature experiences\" on or off: { showMature }. On is refused while a final step blocks (too young, region, parental controls, safety hold); it never skips the ID check.
        api_response = api_instance.update_world_mature(update_world_mature_request=update_world_mature_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->update_world_mature: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_world_mature_request** | **UpdateWorldMatureRequest**|  | [optional]

### Return type

**GetWorldMatureResponse**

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

# **update_world_me_pref**
> GetWorldMePrefResponse update_world_me_pref()

Set your Crossly Carnival choices.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.update_world_me_pref_request import UpdateWorldMePrefRequest
from crossly.model.common.error import Error
from crossly.model.world.get_world_me_pref_response import GetWorldMePrefResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    update_world_me_pref_request = UpdateWorldMePrefRequest(
        share_wallet_address=True,
    ) # UpdateWorldMePrefRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Set your Crossly Carnival choices.
        api_response = api_instance.update_world_me_pref(update_world_me_pref_request=update_world_me_pref_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->update_world_me_pref: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_world_me_pref_request** | **UpdateWorldMePrefRequest**|  | [optional]

### Return type

**GetWorldMePrefResponse**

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

# **update_world_parental_children**
> WorldParentalResponse update_world_parental_children(child_id)

Change a linked account's limits with your PIN: { pin, settings: { maxRating: everyone|teen, chat: on|friends|off, monthlySpendLimitCents (0 = no purchases, null = no limit) } }. Enforced server-side at join, chat, the purchase prompt and checkout.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.world.update_world_parental_children_request import UpdateWorldParentalChildrenRequest
from crossly.model.common.error import Error
from crossly.model.common.world_parental_response import WorldParentalResponse
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    child_id = "childId_example" # str | 
    update_world_parental_children_request = UpdateWorldParentalChildrenRequest(
        pin="pin_example",
        settings=UpdateWorldParentalChildrenRequestSettings(
            max_rating="everyone",
            chat="friends",
            monthly_spend_limit_cents=3.14,
        ),
    ) # UpdateWorldParentalChildrenRequest |  (optional)

    # example passing only required values which don't have defaults set
    try:
        # Change a linked account's limits with your PIN: { pin, settings: { maxRating: everyone|teen, chat: on|friends|off, monthlySpendLimitCents (0 = no purchases, null = no limit) } }. Enforced server-side at join, chat, the purchase prompt and checkout.
        api_response = api_instance.update_world_parental_children(child_id)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->update_world_parental_children: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Change a linked account's limits with your PIN: { pin, settings: { maxRating: everyone|teen, chat: on|friends|off, monthlySpendLimitCents (0 = no purchases, null = no limit) } }. Enforced server-side at join, chat, the purchase prompt and checkout.
        api_response = api_instance.update_world_parental_children(child_id, update_world_parental_children_request=update_world_parental_children_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->update_world_parental_children: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **child_id** | **str**|  |
 **update_world_parental_children_request** | **UpdateWorldParentalChildrenRequest**|  | [optional]

### Return type

**WorldParentalResponse**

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

# **update_world_vote**
> WorldResponse3 update_world_vote()

Thumbs up, down, or null to withdraw: one vote per player per experience, counted only after 10 minutes of play (403 vote_needs_playtime before). A light ranking signal.

### Example

* Bearer Authentication (PersonalAccessToken):

```python
import time
import crossly
from crossly.api import worlds_api
from crossly.model.common.world_response3 import WorldResponse3
from crossly.model.common.error import Error
from crossly.model.world.update_world_vote_request import UpdateWorldVoteRequest
from pprint import pprint
# Defining the host is optional and defaults to https://crossly.net/api
# See configuration.py for a list of all supported configuration parameters.
configuration = crossly.Configuration(
    host = "https://crossly.net/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: PersonalAccessToken
configuration = crossly.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Enter a context with an instance of the API client
with crossly.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = worlds_api.WorldsApi(api_client)
    update_world_vote_request = UpdateWorldVoteRequest(
        key="key_example",
        vote="up",
    ) # UpdateWorldVoteRequest |  (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Thumbs up, down, or null to withdraw: one vote per player per experience, counted only after 10 minutes of play (403 vote_needs_playtime before). A light ranking signal.
        api_response = api_instance.update_world_vote(update_world_vote_request=update_world_vote_request)
        pprint(api_response)
    except crossly.ApiException as e:
        print("Exception when calling WorldsApi->update_world_vote: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_world_vote_request** | **UpdateWorldVoteRequest**|  | [optional]

### Return type

**WorldResponse3**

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

