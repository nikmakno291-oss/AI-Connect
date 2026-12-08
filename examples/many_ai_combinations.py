"""Пример генерации большого количества команд ИИ."""
from совместные import count_combinations, generate_all_strategies

if __name__ == "__main__":
    print("Семейств ИИ:", 21)
    for size in (2,3,4,5,10):print(f"Команд из {size} ИИ: {count_combinations(size):,}")
    print("\nПримеры стратегий:")
    for team in generate_all_strategies(size=3,limit_per_strategy=3):
        names=" + ".join(member["name"] for member in team["members"])
        print(f"{team['id']} [{team['strategy']}]: {names}")
