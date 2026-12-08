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



def test_runner_rejects_unknown_strategy():
    import asyncio
    import pytest
    from совместные import run_team

    team = {"id": "test", "strategy": "parallel", "members": [{"id": "x", "name": "Unknown", "route": "unknown"}]}
    with pytest.raises(ValueError, match="Неизвестная стратегия"):
        asyncio.run(run_team(team, "hello", strategy="invalid"))
