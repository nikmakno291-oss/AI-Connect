# AI Connect

**AI Connect** — асинхронная Python-библиотека с единым интерфейсом для работы с несколькими ИИ-провайдерами.

> Версия: 0.1.0 · Python 3.11+

## Возможности

- Единый метод `chat()` для разных провайдеров.
- OpenAI, DeepSeek, Groq, Mistral и Ollama через OpenAI-compatible API.
- Отдельные адаптеры для Google Gemini и Anthropic Claude.
- Асинхронные HTTP-запросы на базе HTTPX.
- Понятные типы ошибок и контекстный менеджер для закрытия соединений.
- Можно передать собственную модель и URL совместимого API.

## Установка из исходников

```bash
python -m pip install -e .
```

## Быстрый старт

Задайте API-ключ в переменной окружения, например в Windows CMD:

```bat
set DEEPSEEK_API_KEY=ваш_ключ
```

Пример:

```python
import asyncio
import os
from ai_connect import AIConnect

async def main():
    async with AIConnect(
        provider="deepseek",
        api_key=os.environ["DEEPSEEK_API_KEY"],
    ) as ai:
        answer = await ai.chat(
            "Привет! Расскажи, что ты умеешь.",
            system="Отвечай на русском языке.",
        )
        print(answer)

asyncio.run(main())
```

## Поддерживаемые провайдеры

| Провайдер | Идентификатор | Тип API |
|---|---|---|
| OpenAI | `openai` | OpenAI-compatible |
| DeepSeek | `deepseek` | OpenAI-compatible |
| Groq | `groq` | OpenAI-compatible |
| Mistral | `mistral` | OpenAI-compatible |
| Ollama | `ollama` | OpenAI-compatible |
| Google Gemini | `gemini` | Gemini API |
| Anthropic Claude | `claude` | Messages API |

Названия моделей и доступность API зависят от провайдера и вашего аккаунта. Модель можно указать явно:

```python
AIConnect(
    provider="deepseek",
    api_key="...",
    model="имя-модели",
)
```

## История диалога

Историю можно передать самостоятельно:

```python
messages = [
    {"role": "user", "content": "Меня зовут Алекс."},
    {"role": "assistant", "content": "Приятно познакомиться!"},
    {"role": "user", "content": "Как меня зовут?"},
]

answer = await ai.chat(messages)
```

AI Connect не хранит историю автоматически: приложение управляет ею и решает, что отправлять провайдеру.

## Обработка ошибок

```python
from ai_connect import (
    AIConnect,
    AIConnectError,
    AuthenticationError,
    RateLimitError,
    ProviderError,
)

try:
    async with AIConnect("deepseek", api_key="...") as ai:
        print(await ai.chat("Привет!"))
except AuthenticationError:
    print("Проверьте API-ключ.")
except RateLimitError:
    print("Слишком много запросов. Попробуйте позже.")
except ProviderError as error:
    print(f"Ошибка провайдера: {error}")
except AIConnectError as error:
    print(f"Ошибка AI Connect: {error}")
```

## Безопасность API-ключей

- Не добавляйте реальные ключи в исходный код.
- Не публикуйте ключи в GitHub, README, примерах и скриншотах.
- Используйте переменные окружения или защищённое хранилище секретов.
- Если ключ случайно попал в публичный репозиторий, отзовите его у провайдера.

## Разработка

```bash
python -m pip install -e ".[dev]"
pytest
```

## Статус проекта

Проект находится в активной разработке. Перед использованием в production необходимо проверить совместимость выбранной модели и API-параметров у конкретного провайдера.

## Лицензия

MIT. Подробности — в файле [LICENSE](LICENSE).
