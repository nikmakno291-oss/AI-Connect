"""Подключение Anthropic Claude."""

from ..client import AIConnect


def Claude(api_key: str, model: str | None = None, **kwargs) -> AIConnect:
    """Создать клиент Claude."""
    return AIConnect("claude", api_key=api_key, model=model, **kwargs)
