# Crawlora Substack API client for Ruby (`crawlora-substack`)

This Ruby gem calls Crawlora's hosted Substack API at `https://api.crawlora.net/api/v1`. It exposes 19 endpoints covering public publications, posts, author profiles, notes, and category leaderboards; it does not call or scrape Substack directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=substack-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=substack-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=substack-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=substack-ruby-pricing)

## Install

```ruby
gem "crawlora-substack"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=substack-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=substack-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/substack"

client = Crawlora::Substack::Client.new
result = client.request("substack-publication", JSON.parse("{\"publication\": \"platformer\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 19 API operations.

```ruby
client = Crawlora::Substack::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Substack API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-substack/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=substack-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=substack-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-substack) for account setup, the API operation reference, and release history.
