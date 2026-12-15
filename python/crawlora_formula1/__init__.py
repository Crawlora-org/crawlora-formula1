"""Typed Formula 1 client for the Crawlora hosted API."""

from .platform import Formula1Client, AsyncFormula1Client
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = Formula1Client
AsyncClient = AsyncFormula1Client
__version__ = '0.1.0'
DISPLAY_NAME = 'Formula 1'
PLATFORM = 'formula1'
CONTRACT_REVISION = 'sha256:f7b7659bb51614dce289ac3497a0ef5f093c93fcf55f88e3d0df531874fb362a'

__all__ = [
    "Formula1Client", "AsyncFormula1Client", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
