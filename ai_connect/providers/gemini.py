"""Подключение Google Gemini."""

from ..client import AIConnect


def Gemini(api_key: str, model: str | None = None, **kwargs) -> AIConnect:
    """Создать клиент Gemini."""
    return AIConnect("gemini", api_key=api_key, model=model, **kwargs)
