# Совместные комбинации реальных ИИ

Перечислены семейства моделей и их создатели, а не приложения-агрегаторы: GPT (OpenAI), Claude (Anthropic), Gemini (Google), DeepSeek, Grok (xAI), Llama (Meta), Mistral, Qwen, GLM, Kimi, Yi, Baichuan, MiniMax, Hunyuan, ERNIE, Command, Jamba, Granite, Nova, Phi и Nemotron.

## Комбинации генерируются автоматически

Не нужно создавать миллионы папок и файлов вручную. Для 21 семейства доступно 210 уникальных пар, 1 330 троек, 5 985 команд по 4 ИИ и 20 349 команд по 5 ИИ. Количество быстро растёт. При учёте порядка GPT → Claude отличается от Claude → GPT.

```python
from совместные import generate_combinations, count_combinations
print("Пар:", count_combinations(2))
for team in generate_combinations(size=3, strategy="debate", limit=20):
    print(team["id"], [m["name"] for m in team["members"]])
```

## Стратегии

- `parallel` — независимые ответы;
- `pipeline` — передача ответа по цепочке;
- `debate` — обсуждение разных решений;
- `review` — взаимная проверка;
- `majority_vote` — голосование;
- `synthesis` — объединение ответов в итог.

Модуль создаёт описания команд, но не притворяется, что все модели уже подключены. Для реального запуска нужны действующий API/локальный сервер, ключи и реализованные адаптеры. Маршрут и model ID нужно проверять у провайдера: они меняются.

## Реальный запуск команды

Функция `run_team` вызывает модели через существующие адаптеры AI Connect. Передай ключи в словаре по ID маршрута. Пример ниже использует GPT, Claude и Gemini:

```python
import asyncio
from совместные import generate_combinations, run_team

async def main():
    team = next(
        item for item in generate_combinations(size=3, limit=1000)
        if {member["id"] for member in item["members"]} == {"openai", "anthropic", "google"}
    )
    result = await run_team(
        team,
        "Предложите план изучения Python для новичка.",
        api_keys={
            "openai": "ключ OpenAI",
            "claude": "ключ Anthropic",
            "gemini": "ключ Google",
        },
        strategy="synthesis",
    )
    print(result["final"])
    print("Ошибок:", result["error_count"])

asyncio.run(main())
```

Не вставляй настоящие ключи в публичный код или GitHub. В реальном проекте передавай их из переменных окружения. `run_team` поддерживает ограничение параллелизма и возвращает ошибки отдельно по каждому участнику.

Некоторые семейства из каталога пока не имеют прямого адаптера в текущем клиенте. Для них генератор создаёт конфигурацию, но исполнитель вернёт понятную ошибку вместо имитации успешного подключения.
