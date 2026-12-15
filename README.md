# Substack clients for Crawlora

Official Crawlora client packages for the hosted Substack API. Access 19 API endpoints covering public publications, posts, author profiles, notes, and category leaderboards from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Substack locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Substack or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=substack-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=substack-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=substack-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=substack-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/substack`](javascript/README.md)
- Python: [`crawlora-substack`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-substack`](go.mod)
- Ruby: [`crawlora-substack`](ruby/README.md)
- Java: [`net.crawlora:crawlora-substack:0.1.0`](java/README.md)
- PHP: [`crawlora/substack`](php/README.md)
- Rust: [`crawlora-substack`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=substack-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=substack-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=substack-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 19 selected public Substack API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/substack/categories` | `substack-categories` | List Substack categories |
| `GET` | `/substack/category` | `substack-category` | List the publications ranked in one Substack category |
| `GET` | `/substack/explore` | `substack-explore` | Browse the public Substack Explore surface |
| `GET` | `/substack/leaderboard` | `substack-leaderboard` | List a Substack category's bestseller leaderboard |
| `GET` | `/substack/note` | `substack-note` | Get one public Substack Note |
| `GET` | `/substack/note/replies` | `substack-note-replies` | List replies to a Substack Note |
| `GET` | `/substack/note/restacks` | `substack-note-restacks` | List the Notes that restacked a Substack Note |
| `GET` | `/substack/notes` | `substack-notes` | Browse the public Substack Notes feed |
| `GET` | `/substack/notes/tabs` | `substack-notes-tabs` | List the Substack feed tabs |
| `GET` | `/substack/post` | `substack-post` | Get one public Substack post |
| `GET` | `/substack/publication` | `substack-publication` | Get a Substack publication and its subscription offering |
| `GET` | `/substack/publication/contributors` | `substack-publication-contributors` | List a Substack publication's public contributors |
| `GET` | `/substack/publication/posts` | `substack-publication-posts` | List a Substack publication's public post archive |
| `GET` | `/substack/publication/recommendations` | `substack-publication-recommendations` | List the publications one Substack publication recommends |
| `GET` | `/substack/search` | `substack-search` | Search posts and publications across Substack |
| `GET` | `/substack/user` | `substack-user` | Get a public Substack writer profile |
| `GET` | `/substack/user/activity` | `substack-user-activity` | List a Substack user's public activity |
| `GET` | `/substack/user/connections` | `substack-user-connections` | List a Substack user's followers, following, or subscribers |
| `GET` | `/substack/user/search` | `substack-user-search` | Search public Substack writer profiles |

## License

MIT. See [LICENSE](LICENSE).
