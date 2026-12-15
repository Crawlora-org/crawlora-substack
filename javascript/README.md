# @crawlora-org/substack — Substack API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Substack API.
It exposes 19 API endpoints for public publications, posts, author profiles, notes, and category leaderboards through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=substack-javascript-homepage). It does not run a browser or scrape Substack locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Substack or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=substack-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=substack-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=substack-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=substack-javascript-pricing)

## Install

```sh
npm install @crawlora-org/substack
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=substack-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=substack-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { SubstackClient } from "@crawlora-org/substack";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new SubstackClient({ apiKey });
const result1 = await client.publication({ publication: "platformer" });
console.log(result1);
const result2 = await client.publicationPosts({ publication: "platformer", limit: 3 });
console.log(result2);
```

The client also exports `Client` as an alias for `SubstackClient`. Operation
methods are available directly in camelCase and through the `substack`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-substack/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-substack/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Substack API endpoints

This package exposes each route below as a direct method and through the `substack` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-substack/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
