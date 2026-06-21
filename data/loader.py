import json
from pathlib import Path

DATA = Path(__file__).parent


def load_json(filename: str) -> dict | list:
    with open(DATA / filename) as f:
        return json.load(f)


def get_items() -> dict[str, int]:
    return load_json("items.json")


def get_enemies() -> dict:
    return load_json("enemies.json")


def get_locations() -> dict[str, str]:
    return load_json("locations.json")


def get_player() -> dict:
    return load_json("player.json")
