import os

from crawlora_substack import SubstackClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with SubstackClient(api_key=api_key) as client:
    publication = client.publication(publication='platformer')
    print('publication', publication)
    publication_posts = client.publication_posts(publication='platformer', limit=3)
    print('publication_posts', publication_posts)
