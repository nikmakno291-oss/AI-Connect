"""Пример простого запроса к DeepSeek."""

import asyncio
import os

from ai_connect import AIConnect


async def main() -> None:
    api_key = os.getenv("DEEPSEEK_API_KEY")
    if not api_key:
        raise RuntimeError(
            "Установите переменную окружения DEEPSEEK_API_KEY."
        )

    async with AIConnect(
        provider="deepseek",
        api_key=api_key,
    ) as ai:
        answer = await ai.chat(
            "Привет! Кратко расскажи, что ты умеешь.",
            system="Ты полезный помощник. Отвечай на русском языке.",
        )
        print(answer)


if __name__ == "__main__":
    asyncio.run(main())
