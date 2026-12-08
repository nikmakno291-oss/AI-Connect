"""Подключение Mistral AI."""

from ..client import AIConnect


def Mistral(api_key: str, model: str | None = None, **kwargs) -> AIConnect:
    """Создать клиент Mistral."""
    return AIConnect("mistral", api_key=api_key, model=model, **kwargs)
