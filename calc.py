from data.loader import get_items, get_enemies, get_locations, get_player
from data.constants import DROPS, ITEM, AVERAGE, TTK, LOCATION, COMBAT_LEVEL

ITEMS = get_items()
ENEMIES = get_enemies()
LOCATION_NAMES = get_locations()
PLAYER = get_player()


def avg_gold_per_kill(enemy: str) -> float:
    total = 0.0
    for drop in ENEMIES[enemy][DROPS]:
        total += drop[AVERAGE] * ITEMS.get(drop[ITEM], 0)
    return total


def gold_per_minute(enemy: str) -> float:
    return avg_gold_per_kill(enemy) * 60 / ENEMIES[enemy][TTK]


if __name__ == "__main__":
    grouped = {}
    for enemy_name, data in ENEMIES.items():
        loc = data[LOCATION]
        grouped.setdefault(loc, []).append(enemy_name)

    for loc in LOCATION_NAMES.values():
        enemies_in_loc = grouped.get(loc, [])
        if not enemies_in_loc:
            continue
        print(f"\n=== {loc} ===")
        for enemy_name in enemies_in_loc:
            ttk = ENEMIES[enemy_name][TTK]
            print(f"  {enemy_name}: {gold_per_minute(enemy_name):.1f} GPM (ttk={ttk}s)")
    print()
