from enemies import Enemy, ENEMIES
from items import ITEM_VALUES

def avg_gold_per_kill(enemy: Enemy) -> float:
    drops = ENEMIES[enemy]
    total = 0.0
    for drop in drops:
        value = ITEM_VALUES.get(drop["item"], 0)
        total += drop["average"] * value
    return total

def gold_per_minute(enemy: Enemy, kill_time_seconds: float) -> float:
    gpk = avg_gold_per_kill(enemy)
    kills_per_min = 60 / kill_time_seconds
    return gpk * kills_per_min

if __name__ == "__main__":
    for enemy in Enemy:
        print(f"{enemy.value}: {gold_per_minute(enemy, 1.0):.1f} GPM (at 1s/kill)")
