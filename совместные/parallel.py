"""Один запрос одновременно отправляется нескольким ИИ."""

import asyncio
import os

from ai_connect import AIConnect


async def ask(provider: str, key_name: str, question: str) -> tuple[str, str]:
    async with AIConnect(provider, api_key=os.environ[key_name]) as ai:
        return provider, await ai.chat(question)


async def main() -> None:
    question = "Назови три способа использовать Python для автоматизации."

    tasks = [
        ask("openai", "OPENAI_API_KEY", question),
        ask("deepseek", "DEEPSEEK_API_KEY", question),
        ask("gemini", "GEMINI_API_KEY", question),
    ]

    results = await asyncio.gather(*tasks, return_exceptions=True)

    for result in results:
        if isinstance(result, Exception):
            print(f"Ошибка одного из ИИ: {result}")
        else:
            provider, answer = result
            print(f"\n--- {provider} ---\n{answer}")


if __name__ == "__main__":
    asyncio.run(main())
