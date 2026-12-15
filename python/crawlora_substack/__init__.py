"""Typed Substack client for the Crawlora hosted API."""

from .platform import SubstackClient, AsyncSubstackClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = SubstackClient
AsyncClient = AsyncSubstackClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Substack'
PLATFORM = 'substack'
CONTRACT_REVISION = 'sha256:3b773394bb86abdaa43da5af1546f40f9c80d2b18b306024969c1d50a2a79c86'

__all__ = [
    "SubstackClient", "AsyncSubstackClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
