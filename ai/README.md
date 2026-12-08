# Отдельные ИИ

В этой папке собраны отдельные подключения к ИИ-провайдерам.

Каждый провайдер подключается своим способом: у него могут отличаться API endpoint, формат запроса, заголовки авторизации и формат ответа. Поэтому нельзя считать, что все ИИ работают через один и тот же API.

## Где находится реализация

Низкоуровневые адаптеры и единый клиент находятся в пакете `ai_connect/`. Отдельные удобные модули провайдеров находятся в `ai_connect/providers/`.

Сейчас предусмотрены отдельные модули:
- OpenAI
- DeepSeek
- Gemini
- Claude
- Groq
- Mistral
- Ollama

## Пример

```python
import asyncio
import os

from ai_connect.providers import DeepSeek


async def main():
    async with DeepSeek(api_key=os.environ["DEEPSEEK_API_KEY"]) as ai:
        answer = await ai.chat("Привет! Расскажи о себе.")
        print(answer)


if __name__ == "__main__":
    asyncio.run(main())
```

Для каждого провайдера используй его собственный API-ключ и официальные настройки доступа.
