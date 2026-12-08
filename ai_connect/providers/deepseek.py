"""Подключение DeepSeek."""

from ..client import AIConnect


def DeepSeek(api_key: str, model: str | None = None, **kwargs) -> AIConnect:
    """Создать клиент DeepSeek."""
    return AIConnect("deepseek", api_key=api_key, model=model, **kwargs)
