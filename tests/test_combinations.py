"""Тесты генератора команд реальных семейств ИИ."""
from совместные import AI_FAMILIES, count_combinations, generate_combinations


def test_real_ai_family_catalog_and_pair_count():
    assert len(AI_FAMILIES) == 21
    assert count_combinations(2) == 210
    assert count_combinations(3) == 1330


def test_generator_creates_unique_teams():
    teams = list(generate_combinations(size=2, limit=10))
    assert len(teams) == 10
    assert len({team["id"] for team in teams}) == 10
    assert all(len(team["members"]) == 2 for team in teams)


def test_ordered_combinations_are_distinct():
    teams = list(generate_combinations(size=2, ordered=True, limit=5))
    assert len(teams) == 5
    assert teams[0]["members"][0]["id"] != teams[0]["members"][1]["id"]


def test_unknown_strategy_is_rejected():
    import pytest
    with pytest.raises(ValueError, match="Неизвестная стратегия"):
        list(generate_combinations(strategy="magic"))
