"""Каталог провайдеров и примеров идентификаторов моделей AI Connect.

Список моделей справочный: доступность, алиасы и требования зависят от аккаунта
и могут изменяться на стороне провайдера.
"""

from __future__ import annotations

from typing import Any

# integration:
#   direct   — в AIConnect есть встроенный протокол и профиль;
#   custom   — подключение через совместимый endpoint и base_url;
#   planned  — сервис внесён в каталог, но встроенного адаптера пока нет.
PROVIDER_CATALOG: dict[str, dict[str, Any]] = {
    "custom": {"name": "Любой OpenAI-compatible API", "integration": "custom", "models": ["your-model-id"]},
    "openai": {"name": "OpenAI", "integration": "direct", "models": ["gpt-4.1", "gpt-4.1-mini", "gpt-4.1-nano", "o3", "o4-mini", "gpt-4o", "gpt-4o-mini"]},
    "deepseek": {"name": "DeepSeek", "integration": "direct", "models": ["deepseek-chat", "deepseek-reasoner"]},
    "gemini": {"name": "Google Gemini", "integration": "direct", "models": ["gemini-2.5-pro", "gemini-2.5-flash", "gemini-2.0-flash"]},
    "claude": {"name": "Anthropic Claude", "integration": "direct", "models": ["claude-sonnet-4-20250514", "claude-opus-4-20250514", "claude-3-7-sonnet-latest", "claude-3-5-haiku-latest"]},
    "groq": {"name": "Groq", "integration": "direct", "models": ["llama-3.3-70b-versatile", "llama-3.1-8b-instant", "qwen-qwq-32b", "deepseek-r1-distill-llama-70b"]},
    "mistral": {"name": "Mistral AI", "integration": "direct", "models": ["mistral-large-latest", "mistral-small-latest", "ministral-8b-latest", "codestral-latest", "open-mistral-nemo"]},
    "ollama": {"name": "Ollama", "integration": "direct", "models": ["llama3.2", "qwen2.5", "deepseek-r1", "gemma3", "mistral", "phi4", "command-r"]},
    "openrouter": {"name": "OpenRouter", "integration": "direct", "models": ["openai/gpt-4o-mini", "anthropic/claude-3.7-sonnet", "google/gemini-2.5-flash", "deepseek/deepseek-chat", "meta-llama/llama-3.3-70b-instruct"]},
    "xai": {"name": "xAI", "integration": "direct", "models": ["grok-3", "grok-3-mini", "grok-2"]},
    "together": {"name": "Together AI", "integration": "direct", "models": ["meta-llama/Llama-3.3-70B-Instruct-Turbo", "Qwen/Qwen2.5-72B-Instruct-Turbo", "deepseek-ai/DeepSeek-R1"]},
    "fireworks": {"name": "Fireworks AI", "integration": "direct", "models": ["accounts/fireworks/models/llama-v3p3-70b-instruct", "accounts/fireworks/models/deepseek-r1", "accounts/fireworks/models/qwen2p5-72b-instruct"]},
    "cerebras": {"name": "Cerebras", "integration": "direct", "models": ["llama-3.3-70b", "qwen-3-32b", "llama3.1-8b"]},
    "perplexity": {"name": "Perplexity", "integration": "direct", "models": ["sonar", "sonar-pro", "sonar-reasoning", "sonar-reasoning-pro"]},
    "deepinfra": {"name": "DeepInfra", "integration": "direct", "models": ["meta-llama/Meta-Llama-3.1-70B-Instruct", "deepseek-ai/DeepSeek-R1", "Qwen/Qwen2.5-72B-Instruct"]},
    "novita": {"name": "Novita AI", "integration": "direct", "models": ["meta-llama/llama-3.1-8b-instruct", "deepseek/deepseek-r1", "qwen/qwen2.5-72b-instruct"]},
    "siliconflow": {"name": "SiliconFlow", "integration": "direct", "models": ["Qwen/Qwen2.5-7B-Instruct", "deepseek-ai/DeepSeek-R1", "THUDM/glm-4-9b-chat"]},
    "sambanova": {"name": "SambaNova", "integration": "direct", "models": ["Meta-Llama-3.3-70B-Instruct", "DeepSeek-R1", "Qwen2.5-72B-Instruct"]},
    "nvidia": {"name": "NVIDIA NIM", "integration": "direct", "models": ["meta/llama-3.3-70b-instruct", "deepseek-ai/deepseek-r1", "mistralai/mistral-large-2-instruct"]},
    "hyperbolic": {"name": "Hyperbolic", "integration": "direct", "models": ["meta-llama/Meta-Llama-3.1-70B-Instruct", "deepseek-ai/DeepSeek-R1"]},
    "nebius": {"name": "Nebius AI Studio", "integration": "direct", "models": ["meta-llama/Meta-Llama-3.1-70B-Instruct", "Qwen/Qwen2.5-72B-Instruct", "deepseek-ai/DeepSeek-R1"]},
    "moonshot": {"name": "Moonshot AI (Kimi)", "integration": "direct", "models": ["moonshot-v1-8k", "moonshot-v1-32k", "moonshot-v1-128k", "kimi-latest"]},
    "zhipu": {"name": "Zhipu AI (GLM)", "integration": "direct", "models": ["glm-4-plus", "glm-4-flash", "glm-4-long", "glm-z1-air"]},
    "dashscope": {"name": "Alibaba Cloud DashScope (Qwen)", "integration": "direct", "models": ["qwen-plus", "qwen-max", "qwen-turbo", "qwen-long", "qwen2.5-72b-instruct"]},
    "01ai": {"name": "01.AI (Yi)", "integration": "direct", "models": ["yi-large", "yi-medium", "yi-spark"]},
    "baichuan": {"name": "Baichuan", "integration": "direct", "models": ["Baichuan4", "Baichuan3-Turbo"]},
    "huggingface": {"name": "Hugging Face Inference Providers", "integration": "custom", "models": ["meta-llama/Llama-3.3-70B-Instruct", "Qwen/Qwen2.5-72B-Instruct", "deepseek-ai/DeepSeek-R1"]},
    "github_models": {"name": "GitHub Models", "integration": "custom", "models": ["openai/gpt-4.1", "openai/gpt-4o-mini", "meta/Llama-4-Scout-17B-16E-Instruct", "deepseek/DeepSeek-R1"]},
    "azure_openai": {"name": "Microsoft Azure OpenAI", "integration": "planned", "models": ["gpt-4.1", "gpt-4o", "gpt-4o-mini", "o3-mini"]},
    "vertex_ai": {"name": "Google Vertex AI", "integration": "planned", "models": ["gemini-2.5-pro", "gemini-2.5-flash", "gemini-2.0-flash"]},
    "bedrock": {"name": "Amazon Bedrock", "integration": "planned", "models": ["anthropic.claude-3-7-sonnet", "amazon.nova-pro-v1:0", "meta.llama3-3-70b-instruct-v1:0"]},
    "cloudflare": {"name": "Cloudflare Workers AI", "integration": "planned", "models": ["@cf/meta/llama-3.3-70b-instruct-fp8-fast", "@cf/qwen/qwen1.5-14b-chat-awq"]},
    "ibm_watsonx": {"name": "IBM watsonx", "integration": "planned", "models": ["meta-llama/llama-3-3-70b-instruct", "ibm/granite-3-8b-instruct"]},
    "vllm": {"name": "vLLM Server", "integration": "custom", "models": ["served-model-name"]},
    "lm_studio": {"name": "LM Studio", "integration": "custom", "models": ["local-model"]},
    "llamacpp": {"name": "llama.cpp Server", "integration": "custom", "models": ["local-model"]},
    "localai": {"name": "LocalAI", "integration": "custom", "models": ["configured-model"]},
    "jan": {"name": "Jan", "integration": "custom", "models": ["local-model"]},
    "litellm": {"name": "LiteLLM Proxy", "integration": "custom", "models": ["configured-model"]},
    "xinference": {"name": "Xinference", "integration": "custom", "models": ["configured-model"]},
    "tgi": {"name": "Hugging Face Text Generation Inference", "integration": "custom", "models": ["deployed-model"]},
    "ovhcloud": {"name": "OVHcloud AI Endpoints", "integration": "planned", "models": ["provider-catalogue-model"]},
    "scaleway": {"name": "Scaleway Generative APIs", "integration": "planned", "models": ["provider-catalogue-model"]},
    "azure_ai": {"name": "Azure AI Model Inference", "integration": "planned", "models": ["provider-catalogue-model"]},
    "tencent_hunyuan": {"name": "Tencent Hunyuan", "integration": "planned", "models": ["hunyuan-turbos-latest", "hunyuan-large"]},
    "baidu_qianfan": {"name": "Baidu Qianfan", "integration": "planned", "models": ["ernie-4.0-8k", "ernie-speed-8k"]},
    "minimax": {"name": "MiniMax", "integration": "planned", "models": ["abab6.5s-chat", "MiniMax-Text-01"]},
    "stepfun": {"name": "StepFun", "integration": "planned", "models": ["step-2-16k", "step-1-8k"]},
    "modelscope": {"name": "ModelScope", "integration": "planned", "models": ["Qwen/Qwen2.5-72B-Instruct", "deepseek-ai/DeepSeek-R1"]},
    "gitee_ai": {"name": "Gitee AI", "integration": "planned", "models": ["Qwen/Qwen2.5-72B-Instruct"]},
    "huawei_modelarts": {"name": "Huawei ModelArts", "integration": "planned", "models": ["Pangu"]},
    "lepton": {"name": "Lepton AI", "integration": "planned", "models": ["provider-catalogue-model"]},
    "replicate": {"name": "Replicate", "integration": "planned", "models": ["meta/llama-3.3-70b-instruct"]},
    "inference_net": {"name": "Inference.net", "integration": "planned", "models": ["provider-catalogue-model"]},
    "friendli": {"name": "FriendliAI", "integration": "planned", "models": ["meta-llama-3.1-70b-instruct"]},
    "predibase": {"name": "Predibase", "integration": "planned", "models": ["deployed-model"]},
    "anyscale": {"name": "Anyscale Endpoints (legacy)", "integration": "planned", "models": ["legacy-endpoint"]},
}


def list_providers(integration: str | None = None) -> list[dict[str, Any]]:
    """Вернуть список провайдеров; при необходимости отфильтровать по статусу."""
    result = []
    for provider_id, details in PROVIDER_CATALOG.items():
        if integration is None or details["integration"] == integration:
            result.append({"id": provider_id, **details})
    return result


def list_models(provider: str) -> list[str]:
    """Вернуть справочные ID моделей для провайдера."""
    key = provider.strip().lower()
    if key not in PROVIDER_CATALOG:
        raise KeyError(f"Неизвестный провайдер: {provider}")
    return list(PROVIDER_CATALOG[key]["models"])
