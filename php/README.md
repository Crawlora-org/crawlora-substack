# Crawlora Substack API client for PHP (`crawlora/substack`)

This PHP package calls Crawlora's hosted Substack API at `https://api.crawlora.net/api/v1`. It exposes 19 endpoints covering public publications, posts, author profiles, notes, and category leaderboards. It does not call or scrape Substack directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=substack-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=substack-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=substack-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=substack-php-pricing)

## Install

```sh
composer require crawlora/substack
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=substack-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=substack-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Substack\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("substack-publication", ['publication' => 'platformer']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 19 API operations.

## Supported Substack API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-substack/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=substack-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=substack-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-substack). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-substack/blob/main/docs/usage.md).
