from enemies import Enemy, Location, ENEMIES, DROPS, ITEM, AVERAGE, TTK, LOCATION
from items import ITEM_VALUES

def avg_gold_per_kill(enemy: Enemy) -> float:
    total = 0.0
    for drop in ENEMIES[enemy][DROPS]:
        value = ITEM_VALUES.get(drop[ITEM], 0)
        total += drop[AVERAGE] * value
    return total

def gold_per_minute(enemy: Enemy) -> float:
    return avg_gold_per_kill(enemy) * 60 / ENEMIES[enemy][TTK]

if __name__ == "__main__":
    for location in Location:
        print(f"\n=== {location.value} ===")
        for enemy, data in ENEMIES.items():
            if data[LOCATION] == location:
                ttk = data[TTK]
                print(f"  {enemy.value}: {gold_per_minute(enemy):.1f} GPM (ttk={ttk}s)")
