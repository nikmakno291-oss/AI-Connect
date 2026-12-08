"""Движок динамических комбинаций реальных ИИ-моделей."""
from .combination_engine import AI_FAMILIES, generate_combinations, count_combinations
from .team_runner import run_team
__all__ = ["AI_FAMILIES", "generate_combinations", "count_combinations", "run_team"]
