# Crawlora Substack Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `19`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| substack | `substack.categories` | `substack-categories` | `GET /substack/categories` | none | `ApiKeyAuth` | `SubstackCategoriesResponse` |  |
| substack | `substack.category` | `substack-category` | `GET /substack/category` | `category_id` (query String required)<br>`type` (query String enum{paid, free})<br>`page` (query i64) | `ApiKeyAuth` | `SubstackCategoryResponse` |  |
| substack | `substack.explore` | `substack-explore` | `GET /substack/explore` | `tab` (query String)<br>`type` (query String enum{base, secondary, category})<br>`cursor` (query String) | `ApiKeyAuth` | `SubstackExploreResponse` |  |
| substack | `substack.leaderboard` | `substack-leaderboard` | `GET /substack/leaderboard` | `category_id` (query String required)<br>`type` (query String enum{trending, paid, all})<br>`page` (query i64) | `ApiKeyAuth` | `SubstackLeaderboardResponse` |  |
| substack | `substack.note` | `substack-note` | `GET /substack/note` | `note_id` (query i64 required) | `ApiKeyAuth` | `SubstackNoteResponse` |  |
| substack | `substack.note_replies` | `substack-note-replies` | `GET /substack/note/replies` | `note_id` (query i64 required)<br>`cursor` (query String) | `ApiKeyAuth` | `SubstackNoteRepliesResponse` |  |
| substack | `substack.note_restacks` | `substack-note-restacks` | `GET /substack/note/restacks` | `note_id` (query i64 required)<br>`cursor` (query String) | `ApiKeyAuth` | `SubstackNoteRestacksResponse` |  |
| substack | `substack.notes` | `substack-notes` | `GET /substack/notes` | `tab` (query String)<br>`type` (query String enum{base, secondary, category})<br>`cursor` (query String) | `ApiKeyAuth` | `SubstackNotesResponse` |  |
| substack | `substack.notes_tabs` | `substack-notes-tabs` | `GET /substack/notes/tabs` | `surface` (query String enum{feed, explore}) | `ApiKeyAuth` | `SubstackNotesTabsResponse` |  |
| substack | `substack.post` | `substack-post` | `GET /substack/post` | `publication` (query String required)<br>`slug` (query String required) | `ApiKeyAuth` | `SubstackPostResponse` |  |
| substack | `substack.publication` | `substack-publication` | `GET /substack/publication` | `publication` (query String)<br>`publication_id` (query i64) | `ApiKeyAuth` | `SubstackPublicationResponse` |  |
| substack | `substack.publication_contributors` | `substack-publication-contributors` | `GET /substack/publication/contributors` | `publication` (query String required)<br>`page` (query i64) | `ApiKeyAuth` | `SubstackPublicationContributorsResponse` |  |
| substack | `substack.publication_posts` | `substack-publication-posts` | `GET /substack/publication/posts` | `publication` (query String required)<br>`search` (query String)<br>`sort` (query String enum{new, top, community})<br>`offset` (query i64)<br>`limit` (query i64) | `ApiKeyAuth` | `SubstackPublicationPostsResponse` |  |
| substack | `substack.publication_recommendations` | `substack-publication-recommendations` | `GET /substack/publication/recommendations` | `publication_id` (query i64 required) | `ApiKeyAuth` | `SubstackPublicationRecommendationsResponse` |  |
| substack | `substack.search` | `substack-search` | `GET /substack/search` | `query` (query String required)<br>`page` (query i64)<br>`focus_publication_id` (query i64)<br>`focus_limit` (query i64) | `ApiKeyAuth` | `SubstackSearchResponse` |  |
| substack | `substack.user` | `substack-user` | `GET /substack/user` | `handle` (query String required) | `ApiKeyAuth` | `SubstackUserResponse` |  |
| substack | `substack.user_activity` | `substack-user-activity` | `GET /substack/user/activity` | `user_id` (query i64 required)<br>`types` (query String)<br>`cursor` (query String) | `ApiKeyAuth` | `SubstackUserActivityResponse` |  |
| substack | `substack.user_connections` | `substack-user-connections` | `GET /substack/user/connections` | `user_id` (query i64 required)<br>`list` (query String enum{followers, following, subscribers}) | `ApiKeyAuth` | `SubstackUserConnectionsResponse` |  |
| substack | `substack.user_search` | `substack-user-search` | `GET /substack/user/search` | `query` (query String required)<br>`page` (query i64) | `ApiKeyAuth` | `SubstackUserSearchResponse` |  |
