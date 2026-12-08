"""Асинхронный клиент AI Connect."""

from __future__ import annotations

from typing import Any

import httpx

from .exceptions import (
    AuthenticationError,
    ProviderError,
    RateLimitError,
)


class AIConnect:
    """Единый асинхронный интерфейс для нескольких ИИ-провайдеров."""

    PROVIDERS: dict[str, dict[str, str]] = {
        "openai": {
            "base_url": "https://api.openai.com/v1",
            "model": "gpt-4.1-mini",
            "protocol": "openai",
        },
        "deepseek": {
            "base_url": "https://api.deepseek.com",
            "model": "deepseek-chat",
            "protocol": "openai",
        },
        "groq": {
            "base_url": "https://api.groq.com/openai/v1",
            "model": "llama-3.3-70b-versatile",
            "protocol": "openai",
        },
        "mistral": {
            "base_url": "https://api.mistral.ai/v1",
            "model": "mistral-small-latest",
            "protocol": "openai",
        },
        "ollama": {
            "base_url": "http://localhost:11434/v1",
            "model": "llama3.2",
            "protocol": "openai",
        },
        "gemini": {
            "base_url": "https://generativelanguage.googleapis.com/v1beta",
            "model": "gemini-2.5-flash",
            "protocol": "gemini",
        },
        "claude": {
            "base_url": "https://api.anthropic.com/v1",
            "model": "claude-sonnet-4-20250514",
            "protocol": "claude",
        },
    }

    def __init__(
        self,
        provider: str,
        api_key: str | None = None,
        model: str | None = None,
        base_url: str | None = None,
        timeout: float = 60.0,
    ) -> None:
        provider = provider.strip().lower()
        if provider not in self.PROVIDERS:
            available = ", ".join(sorted(self.PROVIDERS))
            raise ValueError(
                f"Неизвестный провайдер '{provider}'. Доступны: {available}"
            )

        if provider != "ollama" and not api_key:
            raise AuthenticationError(
                f"Для провайдера '{provider}' необходимо передать api_key."
            )
        if timeout <= 0:
            raise ValueError("timeout должен быть больше нуля.")

        config = self.PROVIDERS[provider]
        self.provider = provider
        self.api_key = api_key
        self.model = model or config["model"]
        self.base_url = (base_url or config["base_url"]).rstrip("/")
        self.protocol = config["protocol"]
        self._http = httpx.AsyncClient(timeout=timeout)

    async def chat(
        self,
        message: str | list[dict[str, str]],
        *,
        system: str | None = None,
        temperature: float = 0.7,
        max_tokens: int = 2048,
    ) -> str:
        """Отправить сообщение и получить текстовый ответ."""

        if not 0 <= temperature <= 2:
            raise ValueError("temperature должна находиться в диапазоне 0..2.")
        if max_tokens < 1:
            raise ValueError("max_tokens должен быть положительным числом.")

        messages = self._normalize_messages(message, system)

        try:
            if self.protocol == "openai":
                return await self._chat_openai(messages, temperature, max_tokens)
            if self.protocol == "gemini":
                return await self._chat_gemini(messages, temperature, max_tokens)
            if self.protocol == "claude":
                return await self._chat_claude(messages, temperature, max_tokens)
        except httpx.TimeoutException as exc:
            raise ProviderError("Истекло время ожидания ответа провайдера.") from exc
        except httpx.RequestError as exc:
            raise ProviderError(f"Не удалось подключиться к провайдеру: {exc}") from exc

        raise ProviderError("Для провайдера не настроен протокол API.")

    @staticmethod
    def _normalize_messages(
        message: str | list[dict[str, str]],
        system: str | None,
    ) -> list[dict[str, str]]:
        if isinstance(message, str):
            if not message.strip():
                raise ValueError("Сообщение не должно быть пустым.")
            messages = [{"role": "user", "content": message}]
        elif isinstance(message, list):
            messages = []
            for item in message:
                if not isinstance(item, dict):
                    raise ValueError("Каждое сообщение должно быть словарём.")
                role = item.get("role")
                content = item.get("content")
                if role not in {"system", "user", "assistant"}:
                    raise ValueError("Допустимые роли: system, user, assistant.")
                if not isinstance(content, str):
                    raise ValueError("Поле content должно быть строкой.")
                messages.append({"role": role, "content": content})
            if not messages:
                raise ValueError("История сообщений не должна быть пустой.")
        else:
            raise ValueError("message должен быть строкой или списком сообщений.")

        if system:
            messages.insert(0, {"role": "system", "content": system})
        return messages

    async def _post(
        self,
        url: str,
        payload: dict[str, Any],
        headers: dict[str, str],
        params: dict[str, str] | None = None,
    ) -> dict[str, Any]:
        response = await self._http.post(
            url, json=payload, headers=headers, params=params
        )

        if response.status_code in (401, 403):
            raise AuthenticationError(
                f"Провайдер отклонил ключ или доступ (HTTP {response.status_code})."
            )
        if response.status_code == 429:
            raise RateLimitError("Провайдер ограничил частоту запросов (HTTP 429).")
        if response.is_error:
            detail = response.text[:1000]
            raise ProviderError(f"Ошибка API HTTP {response.status_code}: {detail}")

        try:
            data = response.json()
        except ValueError as exc:
            raise ProviderError("Провайдер вернул некорректный JSON.") from exc
        if not isinstance(data, dict):
            raise ProviderError("Неожиданный формат ответа API.")
        return data

    async def _chat_openai(
        self,
        messages: list[dict[str, str]],
        temperature: float,
        max_tokens: int,
    ) -> str:
        headers = {"Content-Type": "application/json"}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"

        data = await self._post(
            f"{self.base_url}/chat/completions",
            {
                "model": self.model,
                "messages": messages,
                "temperature": temperature,
                "max_tokens": max_tokens,
            },
            headers,
        )
        try:
            text = data["choices"][0]["message"]["content"]
        except (KeyError, IndexError, TypeError) as exc:
            raise ProviderError("Не удалось прочитать ответ OpenAI-compatible API.") from exc
        if not isinstance(text, str):
            raise ProviderError("Провайдер вернул ответ без текстового содержимого.")
        return text

    async def _chat_gemini(
        self,
        messages: list[dict[str, str]],
        temperature: float,
        max_tokens: int,
    ) -> str:
        system_text = "\n".join(
            item["content"] for item in messages if item["role"] == "system"
        )
        contents = [
            {
                "role": "model" if item["role"] == "assistant" else "user",
                "parts": [{"text": item["content"]}],
            }
            for item in messages
            if item["role"] != "system"
        ]
        payload: dict[str, Any] = {
            "contents": contents,
            "generationConfig": {
                "temperature": temperature,
                "maxOutputTokens": max_tokens,
            },
        }
        if system_text:
            payload["systemInstruction"] = {"parts": [{"text": system_text}]}

        data = await self._post(
            f"{self.base_url}/models/{self.model}:generateContent",
            payload,
            {"Content-Type": "application/json"},
            {"key": self.api_key or ""},
        )
        try:
            parts = data["candidates"][0]["content"]["parts"]
            return "".join(part.get("text", "") for part in parts)
        except (KeyError, IndexError, TypeError, AttributeError) as exc:
            raise ProviderError("Не удалось прочитать ответ Gemini.") from exc

    async def _chat_claude(
        self,
        messages: list[dict[str, str]],
        temperature: float,
        max_tokens: int,
    ) -> str:
        system_text = "\n".join(
            item["content"] for item in messages if item["role"] == "system"
        )
        chat_messages = [
            {"role": item["role"], "content": item["content"]}
            for item in messages
            if item["role"] != "system"
        ]
        payload: dict[str, Any] = {
            "model": self.model,
            "messages": chat_messages,
            "max_tokens": max_tokens,
            "temperature": temperature,
        }
        if system_text:
            payload["system"] = system_text

        data = await self._post(
            f"{self.base_url}/messages",
            payload,
            {
                "Content-Type": "application/json",
                "x-api-key": self.api_key or "",
                "anthropic-version": "2023-06-01",
            },
        )
        try:
            return "".join(
                block["text"]
                for block in data["content"]
                if block.get("type") == "text"
            )
        except (KeyError, TypeError, AttributeError) as exc:
            raise ProviderError("Не удалось прочитать ответ Claude.") from exc

    async def close(self) -> None:
        """Закрыть HTTP-сессию клиента."""
        await self._http.aclose()

    async def __aenter__(self) -> "AIConnect":
        return self

    async def __aexit__(self, exc_type: Any, exc: Any, tb: Any) -> None:
        await self.close()
