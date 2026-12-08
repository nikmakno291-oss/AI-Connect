"""Подключение OpenAI (GPT)."""

from ..client import AIConnect


def OpenAI(api_key: str, model: str | None = None, **kwargs) -> AIConnect:
    """Создать клиент OpenAI. Можно передать model и timeout."""
    return AIConnect("openai", api_key=api_key, model=model, **kwargs)
