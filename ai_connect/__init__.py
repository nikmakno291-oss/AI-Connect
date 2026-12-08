"""Публичный интерфейс пакета AI Connect."""

from .catalog import PROVIDER_CATALOG, list_models, list_providers
from .client import AIConnect
from .exceptions import (
    AIConnectError,
    AuthenticationError,
    ProviderError,
    RateLimitError,
)

__version__ = "0.2.0"

__all__ = [
    "AIConnect",
    "PROVIDER_CATALOG",
    "list_providers",
    "list_models",
    "AIConnectError",
    "AuthenticationError",
    "RateLimitError",
    "ProviderError",
    "__version__",
]
