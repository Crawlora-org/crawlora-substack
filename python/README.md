# crawlora-substack — Substack API client for Python

Python client for Crawlora's hosted Substack API. It exposes 19 API endpoints covering public publications, posts, author profiles, notes, and category leaderboards. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=substack-python-homepage); the package does not run a browser or scrape
Substack locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Substack or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=substack-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=substack-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=substack-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=substack-python-pricing)

## Install

```sh
python -m pip install crawlora-substack
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=substack-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=substack-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_substack import SubstackClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with SubstackClient(api_key=api_key) as client:
    result_1 = client.publication(publication='platformer')
    print(result_1)
    result_2 = client.publication_posts(publication='platformer', limit=3)
    print(result_2)
```

The package also exports `Client` as an alias for `SubstackClient`. Operation
methods are available directly in snake_case and through the `substack`
group. The async package client is `AsyncSubstackClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-substack/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-substack/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_substack import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.publication(publication='platformer')
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-substack/blob/main/examples/python.py) for a complete usage example.

## Supported Substack API endpoints

This package exposes every route below through direct snake_case methods and the `substack` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-substack/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
