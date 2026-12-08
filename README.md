# AI Connect

**AI Connect** — асинхронная Python-библиотека с единым интерфейсом для работы с несколькими ИИ-провайдерами.

> Версия: 0.2.0 · Python 3.11+

## Возможности

- Единый метод `chat()` для разных провайдеров.
- Справочник из 56 ИИ-платформ и локальных inference-серверов.
- Встроенные профили, пользовательские OpenAI-compatible endpoints и явная маркировка интеграций, которые пока только запланированы.
- Каталог примеров моделей с функциями `list_providers()` и `list_models()`.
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

В библиотеке есть справочный каталог из 50+ сервисов и примеры моделей. Статусы интеграции разделены: `direct` — готовый встроенный профиль; `custom` — OpenAI-compatible endpoint, для которого нужно указать URL и модель; `planned` — сервис пока только в справочнике и ещё не подключён встроенным адаптером. Получить список можно через `list_providers()` и `list_models("openai")`.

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
| 26 | Hugging Face Inference Providers | `huggingface` (custom) |
| 27 | GitHub Models | `github_models` (custom) |
| 28 | Microsoft Azure OpenAI | `azure_openai` (planned) |
| 29 | Google Vertex AI | `vertex_ai` (planned) |
| 30 | Amazon Bedrock | `bedrock` (planned) |
| 31 | Cloudflare Workers AI | `cloudflare` (planned) |
| 32 | IBM watsonx | `ibm_watsonx` (planned) |
| 33 | vLLM Server | `vllm` (custom) |
| 34 | LM Studio | `lm_studio` (custom) |
| 35 | llama.cpp Server | `llamacpp` (custom) |
| 36 | LocalAI | `localai` (custom) |
| 37 | Jan | `jan` (custom) |
| 38 | LiteLLM Proxy | `litellm` (custom) |
| 39 | Xinference | `xinference` (custom) |
| 40 | Hugging Face TGI | `tgi` (custom) |
| 41 | OVHcloud AI Endpoints | `ovhcloud` (planned) |
| 42 | Scaleway Generative APIs | `scaleway` (planned) |
| 43 | Azure AI Model Inference | `azure_ai` (planned) |
| 44 | Tencent Hunyuan | `tencent_hunyuan` (planned) |
| 45 | Baidu Qianfan | `baidu_qianfan` (planned) |
| 46 | MiniMax | `minimax` (planned) |
| 47 | StepFun | `stepfun` (planned) |
| 48 | ModelScope | `modelscope` (planned) |
| 49 | Gitee AI | `gitee_ai` (planned) |
| 50 | Huawei ModelArts | `huawei_modelarts` (planned) |
| 51 | Lepton AI | `lepton` (planned) |
| 52 | Replicate | `replicate` (planned) |
| 53 | Inference.net | `inference_net` (planned) |
| 54 | FriendliAI | `friendli` (planned) |
| 55 | Predibase | `predibase` (planned) |
| 56 | Anyscale Endpoints (legacy) | `anyscale` (planned/legacy) |
| 57 | Любой OpenAI-compatible API | `custom` (custom) |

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
### Каталог моделей в Python

```python
from ai_connect import list_providers, list_models

for item in list_providers():
    print(item["id"], item["name"], item["integration"])

print(list_models("openai"))
```

### Подключение совместимого endpoint

Для каталогов со статусом `custom` можно использовать общий OpenAI-compatible адаптер. Для произвольного совместимого сервера используйте ID `custom`. Укажите адрес API и точный ID модели из кабинета сервиса:

```python
async with AIConnect(
    "lm_studio",
    base_url="http://localhost:1234/v1",
    model="local-model",
) as ai:
    print(await ai.chat("Привет!"))
```

Для облачных custom-провайдеров передавайте API-ключ. Для локальных серверов из списка поддерживается работа без ключа, если сам сервер не требует авторизацию.

Сервисы со статусом `planned` пока представлены только в каталоге. Их наличие в справочнике **не означает**, что прямой вызов через `AIConnect` уже реализован.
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


## Gromat — локальный ИИ-интерфейс

В репозитории также развивается отдельный компонент **Gromat**. Он не заменяет библиотеку AI Connect и не требует внешнего API для локального сценария.

### Запуск интерфейса

Из корня репозитория:

```bash
python -m gromat.server
```

Откройте http://127.0.0.1:8765. Ядро и веб-интерфейс используют Python, HTML, CSS и JavaScript. В интерфейсе доступны анимации, настройки и языки: русский, английский, немецкий, французский и испанский.

Для включения генерации ответов через локальную GGUF-модель установите дополнительную зависимость:

```bash
python -m pip install -e ".[local-model]"
```

Затем укажите путь к GGUF-файлу в настройках Gromat. Сам файл модели в репозиторий не включён. Без него запускается демонстрационное базовое ядро, а не полноценная обученная LLM.

Подробная история версий доступна в [CHANGELOG.md](CHANGELOG.md) и в разделе «Что нового» приложения. Не путайте готовые функции с планами разработки.
