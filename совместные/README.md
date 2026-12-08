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
