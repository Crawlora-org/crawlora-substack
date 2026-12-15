# Substack API endpoint reference and client usage

This reference lists all 19 public Substack API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/substack`, `crawlora-substack`, and `crawlora-substack` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Substack locally; Crawlora is independent from and not endorsed by Substack or its owners.

The package tracks the public API contract revision `sha256:3b773394bb86abdaa43da5af1546f40f9c80d2b18b306024969c1d50a2a79c86` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `substack`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `categories` | `categories` | `substack.categories` | `GET /substack/categories` | — | List Substack categories |
| `category` | `category` | `substack.category` | `GET /substack/category` | `category_id` (query, required), `type` (query, optional; values: `paid`, `free`), `page` (query, optional) | List the publications ranked in one Substack category |
| `explore` | `explore` | `substack.explore` | `GET /substack/explore` | `tab` (query, optional), `type` (query, optional; values: `base`, `secondary`, `category`), `cursor` (query, optional) | Browse the public Substack Explore surface |
| `leaderboard` | `leaderboard` | `substack.leaderboard` | `GET /substack/leaderboard` | `category_id` (query, required), `type` (query, optional; values: `trending`, `paid`, `all`), `page` (query, optional) | List a Substack category's bestseller leaderboard |
| `note` | `note` | `substack.note` | `GET /substack/note` | `note_id` (query, required) | Get one public Substack Note |
| `noteReplies` | `note_replies` | `substack.note_replies` | `GET /substack/note/replies` | `note_id` (query, required), `cursor` (query, optional) | List replies to a Substack Note |
| `noteRestacks` | `note_restacks` | `substack.note_restacks` | `GET /substack/note/restacks` | `note_id` (query, required), `cursor` (query, optional) | List the Notes that restacked a Substack Note |
| `notes` | `notes` | `substack.notes` | `GET /substack/notes` | `tab` (query, optional), `type` (query, optional; values: `base`, `secondary`, `category`), `cursor` (query, optional) | Browse the public Substack Notes feed |
| `notesTabs` | `notes_tabs` | `substack.notes_tabs` | `GET /substack/notes/tabs` | `surface` (query, optional; values: `feed`, `explore`) | List the Substack feed tabs |
| `post` | `post` | `substack.post` | `GET /substack/post` | `publication` (query, required), `slug` (query, required) | Get one public Substack post |
| `publication` | `publication` | `substack.publication` | `GET /substack/publication` | `publication` (query, optional), `publication_id` (query, optional) | Get a Substack publication and its subscription offering |
| `publicationContributors` | `publication_contributors` | `substack.publication_contributors` | `GET /substack/publication/contributors` | `publication` (query, required), `page` (query, optional) | List a Substack publication's public contributors |
| `publicationPosts` | `publication_posts` | `substack.publication_posts` | `GET /substack/publication/posts` | `publication` (query, required), `search` (query, optional), `sort` (query, optional; values: `new`, `top`, `community`), `offset` (query, optional), `limit` (query, optional) | List a Substack publication's public post archive |
| `publicationRecommendations` | `publication_recommendations` | `substack.publication_recommendations` | `GET /substack/publication/recommendations` | `publication_id` (query, required) | List the publications one Substack publication recommends |
| `search` | `search` | `substack.search` | `GET /substack/search` | `query` (query, required), `page` (query, optional), `focus_publication_id` (query, optional), `focus_limit` (query, optional) | Search posts and publications across Substack |
| `user` | `user` | `substack.user` | `GET /substack/user` | `handle` (query, required) | Get a public Substack writer profile |
| `userActivity` | `user_activity` | `substack.user_activity` | `GET /substack/user/activity` | `user_id` (query, required), `types` (query, optional), `cursor` (query, optional) | List a Substack user's public activity |
| `userConnections` | `user_connections` | `substack.user_connections` | `GET /substack/user/connections` | `user_id` (query, required), `list` (query, optional; values: `followers`, `following`, `subscribers`) | List a Substack user's followers, following, or subscribers |
| `userSearch` | `user_search` | `substack.user_search` | `GET /substack/user/search` | `query` (query, required), `page` (query, optional) | Search public Substack writer profiles |

## Client forms

- JavaScript: import `SubstackClient` (also exported as `Client`) from `@crawlora-org/substack`; use `new SubstackClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `SubstackClient` (also exported as `Client`) from `crawlora_substack`; use `with SubstackClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncSubstackClient`, used with `async with` and `await`.
- Rust: add `crawlora-substack` with Cargo; import `Client` and the generated operation parameter struct, then call `client.substack.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-substack/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
