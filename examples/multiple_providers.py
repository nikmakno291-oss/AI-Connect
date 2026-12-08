"""Пример одновременного обращения к трём ИИ-провайдерам."""

import asyncio
import os
from ai_connect import AIConnect

async def ask(provider: str, key_name: str, question: str) -> tuple[str, str]:
    async with AIConnect(provider, api_key=os.environ[key_name]) as ai:
        return provider, await ai.chat(question)

async def main() -> None:
    question = "Назови три полезных применения Python."
    tasks = [
        ask("openai", "OPENAI_API_KEY", question),
        ask("deepseek", "DEEPSEEK_API_KEY", question),
        ask("gemini", "GEMINI_API_KEY", question),
    ]
    for provider, answer in await asyncio.gather(*tasks):
        print(f"--- {provider} ---")
        print(answer)

if __name__ == "__main__":
    asyncio.run(main())