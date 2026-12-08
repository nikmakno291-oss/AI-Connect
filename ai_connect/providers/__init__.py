"""Удобные отдельные точки подключения популярных ИИ.

Сетевые протоколы и обработка ответов реализованы в общем AIConnect-клиенте.
Каждый модуль здесь предоставляет понятный конструктор для конкретного сервиса.
"""

from .claude import Claude
from .deepseek import DeepSeek
from .gemini import Gemini
from .groq import Groq
from .mistral import Mistral
from .ollama import Ollama
from .openai import OpenAI

__all__ = ["OpenAI", "DeepSeek", "Gemini", "Claude", "Groq", "Mistral", "Ollama"]
