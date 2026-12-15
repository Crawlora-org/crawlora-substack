# Crawlora Substack JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `19`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| substack | `substack.categories` | `substack-categories` | `GET /substack/categories` | none | `ApiKeyAuth` | `SubstackCategoriesResponse` |  |
| substack | `substack.category` | `substack-category` | `GET /substack/category` | `category_id` (query string required)<br>`type` (query "paid" \| "free")<br>`page` (query number) | `ApiKeyAuth` | `SubstackCategoryResponse` |  |
| substack | `substack.explore` | `substack-explore` | `GET /substack/explore` | `tab` (query string)<br>`type` (query "base" \| "secondary" \| "category")<br>`cursor` (query string) | `ApiKeyAuth` | `SubstackExploreResponse` |  |
| substack | `substack.leaderboard` | `substack-leaderboard` | `GET /substack/leaderboard` | `category_id` (query string required)<br>`type` (query "trending" \| "paid" \| "all")<br>`page` (query number) | `ApiKeyAuth` | `SubstackLeaderboardResponse` |  |
| substack | `substack.note` | `substack-note` | `GET /substack/note` | `note_id` (query number required) | `ApiKeyAuth` | `SubstackNoteResponse` |  |
| substack | `substack.noteReplies` | `substack-note-replies` | `GET /substack/note/replies` | `note_id` (query number required)<br>`cursor` (query string) | `ApiKeyAuth` | `SubstackNoteRepliesResponse` |  |
| substack | `substack.noteRestacks` | `substack-note-restacks` | `GET /substack/note/restacks` | `note_id` (query number required)<br>`cursor` (query string) | `ApiKeyAuth` | `SubstackNoteRestacksResponse` |  |
| substack | `substack.notes` | `substack-notes` | `GET /substack/notes` | `tab` (query string)<br>`type` (query "base" \| "secondary" \| "category")<br>`cursor` (query string) | `ApiKeyAuth` | `SubstackNotesResponse` |  |
| substack | `substack.notesTabs` | `substack-notes-tabs` | `GET /substack/notes/tabs` | `surface` (query "feed" \| "explore") | `ApiKeyAuth` | `SubstackNotesTabsResponse` |  |
| substack | `substack.post` | `substack-post` | `GET /substack/post` | `publication` (query string required)<br>`slug` (query string required) | `ApiKeyAuth` | `SubstackPostResponse` |  |
| substack | `substack.publication` | `substack-publication` | `GET /substack/publication` | `publication` (query string)<br>`publication_id` (query number) | `ApiKeyAuth` | `SubstackPublicationResponse` |  |
| substack | `substack.publicationContributors` | `substack-publication-contributors` | `GET /substack/publication/contributors` | `publication` (query string required)<br>`page` (query number) | `ApiKeyAuth` | `SubstackPublicationContributorsResponse` |  |
| substack | `substack.publicationPosts` | `substack-publication-posts` | `GET /substack/publication/posts` | `publication` (query string required)<br>`search` (query string)<br>`sort` (query "new" \| "top" \| "community")<br>`offset` (query number)<br>`limit` (query number) | `ApiKeyAuth` | `SubstackPublicationPostsResponse` |  |
| substack | `substack.publicationRecommendations` | `substack-publication-recommendations` | `GET /substack/publication/recommendations` | `publication_id` (query number required) | `ApiKeyAuth` | `SubstackPublicationRecommendationsResponse` |  |
| substack | `substack.search` | `substack-search` | `GET /substack/search` | `query` (query string required)<br>`page` (query number)<br>`focus_publication_id` (query number)<br>`focus_limit` (query number) | `ApiKeyAuth` | `SubstackSearchResponse` |  |
| substack | `substack.user` | `substack-user` | `GET /substack/user` | `handle` (query string required) | `ApiKeyAuth` | `SubstackUserResponse` |  |
| substack | `substack.userActivity` | `substack-user-activity` | `GET /substack/user/activity` | `user_id` (query number required)<br>`types` (query string)<br>`cursor` (query string) | `ApiKeyAuth` | `SubstackUserActivityResponse` |  |
| substack | `substack.userConnections` | `substack-user-connections` | `GET /substack/user/connections` | `user_id` (query number required)<br>`list` (query "followers" \| "following" \| "subscribers") | `ApiKeyAuth` | `SubstackUserConnectionsResponse` |  |
| substack | `substack.userSearch` | `substack-user-search` | `GET /substack/user/search` | `query` (query string required)<br>`page` (query number) | `ApiKeyAuth` | `SubstackUserSearchResponse` |  |
