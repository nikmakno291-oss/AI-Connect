from gromat.core import Gromat
from gromat.memory import ConversationMemory
from gromat.settings import GromatSettings


def test_gromat_introduces_itself():
    bot = Gromat(settings=GromatSettings(memory_enabled=False))
    assert "Gromat" in bot.chat("Как тебя зовут?")


def test_gromat_greeting():
    bot = Gromat(settings=GromatSettings(memory_enabled=False))
    assert "Привет" in bot.chat("Привет")


def test_memory_keeps_only_recent_items(tmp_path):
    memory = ConversationMemory(tmp_path / "memory.json", limit=2)
    memory.add("user", "one")
    memory.add("assistant", "two")
    memory.add("user", "three")
    assert [item["content"] for item in memory.items] == ["two", "three"]
