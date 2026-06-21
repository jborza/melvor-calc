import math

from data.constants import (
    DROPS, ITEM, AVERAGE, TTK, LOCATION, COMBAT_LEVEL, HP,
    ATTACK_INTERVAL, MIN_DAMAGE, MAX_DAMAGE, RESPAWN_TIME,
)
from data.loader import get_items, get_enemies, get_locations, get_player

ITEMS = get_items()
ENEMIES = get_enemies()
LOCATION_NAMES = get_locations()
PLAYER = get_player()


def chance_to_hit(player_level: float, enemy_level: float) -> float:
    return 100 / (1 + math.exp(0.08 * (enemy_level - player_level)))


def avg_gold_per_kill(enemy: str) -> float:
    total = 0.0
    for drop in ENEMIES[enemy][DROPS]:
        total += drop[AVERAGE] * ITEMS.get(drop[ITEM], 0)
    return total


def estimate_ttk(enemy_name: str) -> float | None:
    enemy = ENEMIES[enemy_name]
    enemy_hp = enemy.get(HP, 0)
    if not enemy_hp:
        return None

    avg_damage = (PLAYER[MIN_DAMAGE] + PLAYER[MAX_DAMAGE]) / 2
    hit_chance = chance_to_hit(PLAYER[COMBAT_LEVEL], enemy[COMBAT_LEVEL]) / 100
    effective_dps = avg_damage / PLAYER[ATTACK_INTERVAL] * hit_chance

    if effective_dps <= 0:
        return None

    return enemy_hp / effective_dps + PLAYER[RESPAWN_TIME]


def get_ttk(enemy_name: str) -> float:
    return estimate_ttk(enemy_name) or ENEMIES[enemy_name][TTK]


def gold_per_minute(enemy: str) -> float:
    return avg_gold_per_kill(enemy) * 60 / get_ttk(enemy)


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
            ttk = get_ttk(enemy_name)
            print(f"  {enemy_name}: {gold_per_minute(enemy_name):.1f} GPM (ttk={ttk:.1f}s)")
    print()
