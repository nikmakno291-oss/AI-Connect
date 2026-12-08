"""Публичный интерфейс пакета AI Connect."""

from .client import AIConnect
from .exceptions import (
    AIConnectError,
    AuthenticationError,
    ProviderError,
    RateLimitError,
)

__version__ = "0.1.0"

__all__ = [
    "AIConnect",
    "AIConnectError",
    "AuthenticationError",
    "RateLimitError",
    "ProviderError",
    "__version__",
]
