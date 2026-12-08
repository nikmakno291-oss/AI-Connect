"""Исполнитель команд: вызывает подключённые модели и объединяет результаты."""
from __future__ import annotations
import asyncio
from collections import Counter
from typing import Any

from ai_connect import AIConnect

SUPPORTED_ROUTES = {"openai", "claude", "gemini", "deepseek", "xai", "mistral", "zhipu", "moonshot", "01ai", "baichuan", "ollama", "groq"}

async def _ask(member: dict[str, Any], prompt: str, api_keys: dict[str, str], *, system: str | None, temperature: float, max_tokens: int) -> dict[str, Any]:
    route = member["route"]
    if route not in SUPPORTED_ROUTES:
        raise NotImplementedError(f"Для {member['name']} пока нет прямого адаптера AI Connect (маршрут: {route}).")
    key = api_keys.get(route)
    async with AIConnect(route, api_key=key, model=member.get("model")) as client:
        answer = await client.chat(prompt, system=system, temperature=temperature, max_tokens=max_tokens)
    return {"id": member["id"], "name": member["name"], "answer": answer}

async def run_team(team: dict[str, Any], prompt: str, *, api_keys: dict[str, str] | None = None, strategy: str | None = None, temperature: float = 0.4, max_tokens: int = 1200, max_parallel: int = 5) -> dict[str, Any]:
    """Запустить команду ИИ. api_keys индексируется ID провайдера/маршрута.

    Возвращает структурированный результат. Неуспешные участники попадают в errors;
    реальные API-запросы выполняются только для реализованных маршрутов.
    """
    if not isinstance(prompt, str) or not prompt.strip():
        raise ValueError("prompt не должен быть пустым")
    members = team.get("members")
    if not isinstance(members, list) or not members:
        raise ValueError("В team должен быть непустой список members")
    selected = strategy or team.get("strategy", "parallel")
    allowed = {"parallel", "pipeline", "debate", "review", "majority_vote", "synthesis"}
    if selected not in allowed:
        raise ValueError(f"Неизвестная стратегия: {selected}")
    if max_parallel < 1:
        raise ValueError("max_parallel должен быть не меньше 1")
    keys = api_keys or {}
    semaphore = asyncio.Semaphore(max_parallel)

    async def call(member: dict[str, Any], task: str, system: str | None = None) -> dict[str, Any]:
        async with semaphore:
            try:
                return await _ask(member, task, keys, system=system, temperature=temperature, max_tokens=max_tokens)
            except Exception as exc:
                return {"id": member.get("id", "unknown"), "name": member.get("name", "Unknown"), "error": str(exc)}

    if selected == "pipeline":
        current = prompt
        results = []
        for member in members:
            result = await call(member, current, "Выполни свою часть задачи. Улучши входной результат и передай его следующему участнику.")
            results.append(result)
            if "answer" in result:
                current = result["answer"]
        final = current if results and "answer" in results[-1] else None
    else:
        system = None
        if selected == "debate":
            system = "Предложи самостоятельное решение. Учитывай, что другие модели предложат альтернативы. Обоснуй вывод."
        elif selected == "review":
            system = "Независимо реши задачу, затем внимательно проверь возможные ошибки и ограничения."
        tasks = [call(member, prompt, system) for member in members]
        results = await asyncio.gather(*tasks)
        successful = [item for item in results if "answer" in item]
        final = None
        if selected == "majority_vote" and successful:
            counts = Counter(" ".join(item["answer"].lower().split()) for item in successful)
            winning_text, votes = counts.most_common(1)[0]
            final = {"most_common_exact_answer": winning_text, "votes": votes, "note": "Это сравнение точных текстовых совпадений, а не семантическое голосование."}
        elif selected == "synthesis" and successful:
            final = "\n\n".join(f"{item['name']}: {item['answer']}" for item in successful)
        elif selected == "review" and successful:
            final = "\n\n".join(f"{item['name']} — решение/проверка:\n{item['answer']}" for item in successful)
        elif selected == "debate" and successful:
            final = "\n\n".join(f"{item['name']} — позиция:\n{item['answer']}" for item in successful)
    return {"team_id": team.get("id"), "strategy": selected, "results": results, "final": final, "success_count": sum("answer" in item for item in results), "error_count": sum("error" in item for item in results)}
