"""Подключение Groq."""

from ..client import AIConnect


def Groq(api_key: str, model: str | None = None, **kwargs) -> AIConnect:
    """Создать клиент Groq."""
    return AIConnect("groq", api_key=api_key, model=model, **kwargs)
