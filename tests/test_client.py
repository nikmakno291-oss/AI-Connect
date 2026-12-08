"""Базовые тесты AI Connect."""

import pytest

from ai_connect import AIConnect, AuthenticationError


def test_unknown_provider_is_rejected():
    with pytest.raises(ValueError, match="Неизвестный провайдер"):
        AIConnect("unknown", api_key="test")


def test_api_key_is_required():
    with pytest.raises(AuthenticationError):
        AIConnect("deepseek")


@pytest.mark.asyncio
async def test_provider_defaults():
    async with AIConnect("ollama") as client:
        assert client.provider == "ollama"
        assert client.model == "llama3.2"


@pytest.mark.asyncio
async def test_message_validation():
    async with AIConnect("ollama") as client:
        with pytest.raises(ValueError, match="пустым"):
            await client.chat("   ")

        with pytest.raises(ValueError, match="Допустимые роли"):
            await client.chat([{"role": "developer", "content": "test"}])


@pytest.mark.asyncio
async def test_temperature_validation():
    async with AIConnect("ollama") as client:
        with pytest.raises(ValueError, match="temperature"):
            await client.chat("hello", temperature=3)
