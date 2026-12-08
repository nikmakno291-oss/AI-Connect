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



def test_catalog_has_more_than_fifty_entries():
    from ai_connect import PROVIDER_CATALOG, list_providers, list_models

    assert len(PROVIDER_CATALOG) >= 50
    assert any(item["integration"] == "planned" for item in list_providers())
    assert "gpt-4.1-mini" in list_models("openai")


@pytest.mark.asyncio
async def test_custom_local_openai_compatible_endpoint():
    async with AIConnect(
        "lm_studio",
        base_url="http://localhost:1234/v1",
        model="local-model",
    ) as client:
        assert client.protocol == "openai"
        assert client.model == "local-model"
        assert client.base_url == "http://localhost:1234/v1"


def test_custom_endpoint_requires_url_and_model():
    with pytest.raises(ValueError, match="base_url и model"):
        AIConnect("lm_studio")
