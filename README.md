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

## Каталог ИИ-провайдеров

AI Connect предоставляет один общий интерфейс `AIConnect` для всех перечисленных сервисов. Для большинства используется OpenAI-compatible API; Gemini и Claude имеют отдельные адаптеры.

| № | Провайдер / платформа | ID в AI Connect |
|---:|---|---|
| 1 | OpenAI (GPT) | `openai` |
| 2 | DeepSeek | `deepseek` |
| 3 | Google Gemini | `gemini` |
| 4 | Anthropic Claude | `claude` |
| 5 | Groq | `groq` |
| 6 | Mistral AI | `mistral` |
| 7 | Ollama (локальные модели) | `ollama` |
| 8 | OpenRouter | `openrouter` |
| 9 | xAI (Grok) | `xai` |
| 10 | Together AI | `together` |
| 11 | Fireworks AI | `fireworks` |
| 12 | Cerebras | `cerebras` |
| 13 | Perplexity | `perplexity` |
| 14 | DeepInfra | `deepinfra` |
| 15 | Novita AI | `novita` |
| 16 | SiliconFlow | `siliconflow` |
| 17 | SambaNova | `sambanova` |
| 18 | NVIDIA NIM | `nvidia` |
| 19 | Hyperbolic | `hyperbolic` |
| 20 | Nebius AI Studio | `nebius` |
| 21 | Moonshot AI (Kimi) | `moonshot` |
| 22 | Zhipu AI (GLM) | `zhipu` |
| 23 | Alibaba Cloud DashScope (Qwen) | `dashscope` |
| 24 | 01.AI (Yi) | `01ai` |
| 25 | Baichuan | `baichuan` |

**Важно:** это каталог интеграционных профилей, а не гарантия доступности каждой модели для каждого аккаунта. Провайдеры меняют модели, URL и региональные условия. Перед использованием проверьте актуальную модель в кабинете сервиса; при необходимости задайте `model` или `base_url` вручную.

### Подключение 2–4 ИИ одновременно

Каждый провайдер использует отдельный клиент и свой API-ключ. Этот пример отправляет один запрос трём сервисам параллельно:

```python
import asyncio
import os
from ai_connect import AIConnect

async def ask(provider, key_name, question):
    async with AIConnect(provider, api_key=os.environ[key_name]) as ai:
        return provider, await ai.chat(question)

async def main():
    question = "Кратко объясни, что такое Python."
    results = await asyncio.gather(
        ask("openai", "OPENAI_API_KEY", question),
        ask("deepseek", "DEEPSEEK_API_KEY", question),
        ask("gemini", "GEMINI_API_KEY", question),
    )
    for provider, answer in results:
        print(f"--- {provider} ---")
        print(answer)

asyncio.run(main())
```

Чтобы подключить четвёртый ИИ, добавьте ещё один вызов `ask(...)` с его ID и переменной окружения.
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
