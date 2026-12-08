"""Генератор комбинаций реальных семейств ИИ-моделей."""
from __future__ import annotations
from itertools import combinations, permutations
from typing import Any, Iterator

# Создатели и семейства моделей, не приложения-агрегаторы.
AI_FAMILIES: dict[str, dict[str, str]] = {
    "openai": {"name": "OpenAI GPT", "model": "gpt-4.1", "route": "openai"},
    "anthropic": {"name": "Anthropic Claude", "model": "claude-sonnet-4-20250514", "route": "claude"},
    "google": {"name": "Google Gemini", "model": "gemini-2.5-pro", "route": "gemini"},
    "deepseek": {"name": "DeepSeek", "model": "deepseek-chat", "route": "deepseek"},
    "xai": {"name": "xAI Grok", "model": "grok-3", "route": "xai"},
    "meta": {"name": "Meta Llama", "model": "Llama 3.3 70B Instruct", "route": "custom"},
    "mistral": {"name": "Mistral", "model": "mistral-large-latest", "route": "mistral"},
    "qwen": {"name": "Alibaba Qwen", "model": "qwen-max", "route": "dashscope"},
    "zhipu": {"name": "Zhipu GLM", "model": "glm-4-plus", "route": "zhipu"},
    "moonshot": {"name": "Moonshot Kimi", "model": "kimi-latest", "route": "moonshot"},
    "yi": {"name": "01.AI Yi", "model": "yi-large", "route": "01ai"},
    "baichuan": {"name": "Baichuan", "model": "Baichuan4", "route": "baichuan"},
    "minimax": {"name": "MiniMax", "model": "MiniMax-Text-01", "route": "custom"},
    "tencent": {"name": "Tencent Hunyuan", "model": "hunyuan-turbos-latest", "route": "custom"},
    "baidu": {"name": "Baidu ERNIE", "model": "ernie-4.0-8k", "route": "custom"},
    "cohere": {"name": "Cohere Command", "model": "command-r-plus", "route": "custom"},
    "ai21": {"name": "AI21 Jamba", "model": "jamba-1.5-large", "route": "custom"},
    "ibm": {"name": "IBM Granite", "model": "granite-3.3", "route": "custom"},
    "amazon": {"name": "Amazon Nova", "model": "nova-pro", "route": "custom"},
    "microsoft": {"name": "Microsoft Phi", "model": "Phi-4", "route": "custom"},
    "nvidia": {"name": "NVIDIA Nemotron", "model": "Nemotron", "route": "nvidia"},
}
STRATEGIES = ("parallel", "pipeline", "debate", "review", "majority_vote", "synthesis")

def count_combinations(size: int, *, family_count: int | None = None, ordered: bool = False) -> int:
    """Посчитать варианты команд, не создавая их."""
    total = len(AI_FAMILIES) if family_count is None else family_count
    if size < 1 or size > total:
        return 0
    result = 1
    for value in range(total - size + 1, total + 1):
        result *= value
    if not ordered:
        for value in range(2, size + 1):
            result //= value
    return result

def generate_combinations(size: int = 2, *, strategy: str = "parallel", ordered: bool = False, limit: int = 100, include_models: bool = True) -> Iterator[dict[str, Any]]:
    """Динамически сгенерировать до limit команд из разных семейств ИИ."""
    if strategy not in STRATEGIES:
        raise ValueError(f"Неизвестная стратегия: {strategy}")
    if limit < 0:
        raise ValueError("limit не может быть отрицательным")
    if size < 1 or size > len(AI_FAMILIES):
        raise ValueError(f"size должен быть от 1 до {len(AI_FAMILIES)}")
    source = permutations(AI_FAMILIES, size) if ordered else combinations(AI_FAMILIES, size)
    for index, keys in enumerate(source):
        if index >= limit:
            break
        members = []
        for key in keys:
            family = AI_FAMILIES[key]
            member = {"id": key, "name": family["name"], "route": family["route"]}
            if include_models:
                member["model"] = family["model"]
            members.append(member)
        yield {"id": f"{strategy}-{size}-{index + 1:06d}", "strategy": strategy, "members": members}

def generate_all_strategies(size: int = 3, *, limit_per_strategy: int = 50) -> Iterator[dict[str, Any]]:
    """Сгенерировать команды с разной логикой взаимодействия."""
    for strategy in STRATEGIES:
        yield from generate_combinations(size, strategy=strategy, limit=limit_per_strategy)
