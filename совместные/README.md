# Совместная работа ИИ

Здесь находятся сценарии, в которых несколько разных ИИ работают над одной задачей.

Это отдельное направление проекта: провайдеры не просто перечислены рядом, а объединяются в общий рабочий процесс.

## Варианты совместной работы

- **Параллельно:** несколько ИИ независимо отвечают на один вопрос.
- **Проверка:** один ИИ готовит ответ, другой проверяет его.
- **Команда:** разные ИИ выполняют разные этапы задачи, а итог собирается в один результат.

## Пример

Файл `parallel.py` показывает параллельный запуск нескольких провайдеров. Для каждого ИИ нужен собственный API-ключ.

```python
import asyncio
import os

from ai_connect import AIConnect


async def ask(provider: str, key_name: str, question: str):
    async with AIConnect(provider, api_key=os.environ[key_name]) as ai:
        return provider, await ai.chat(question)


async def main():
    question = "Предложи три идеи полезного Python-проекта."
    tasks = [
        ask("openai", "OPENAI_API_KEY", question),
        ask("deepseek", "DEEPSEEK_API_KEY", question),
        ask("gemini", "GEMINI_API_KEY", question),
    ]

    for provider, answer in await asyncio.gather(*tasks):
        print(f"\n--- {provider} ---\n{answer}")


if __name__ == "__main__":
    asyncio.run(main())
```

## Важно

Совместная работа не означает, что модели автоматически обмениваются мыслями или имеют общий контекст. Передача ответов между этапами должна быть явно реализована в сценарии.
