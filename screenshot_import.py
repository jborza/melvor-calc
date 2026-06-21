import json
import re
import sys
from pathlib import Path

import pytesseract
from PIL import Image

from data.constants import ITEM, AVERAGE, DROPS, TTK, LOCATION, COMBAT_LEVEL, HP

DATA_DIR = Path(__file__).parent / "data"
ITEMS_PATH = DATA_DIR / "items.json"
ENEMIES_PATH = DATA_DIR / "enemies.json"


# --- Load/save helpers ---

def load_json(path: Path) -> dict:
    if not path.exists():
        return {}
    with open(path) as f:
        return json.load(f)


def save_json(path: Path, data: dict) -> None:
    with open(path, "w") as f:
        json.dump(data, f, indent=2)
    print(f"  Wrote {path.name}")


def commit_item(name: str) -> None:
    snake = to_snake(name)
    items = load_json(ITEMS_PATH)
    if snake not in items:
        items[snake] = 0
        save_json(ITEMS_PATH, items)
        print(f"  Added item '{snake}' to items.json (value=0)")
    else:
        print(f"  Item '{snake}' already in items.json (value={items[snake]})")


def commit_enemy(name: str, drops: list[dict]) -> None:
    snake = to_snake(name)
    enemies = load_json(ENEMIES_PATH)

    entry = {
        LOCATION: "TODO",
        TTK: 1.0,
        COMBAT_LEVEL: 1,
        HP: 0,
        DROPS: [
            {ITEM: to_snake(d[ITEM]), AVERAGE: d[AVERAGE]}
            for d in drops
        ],
    }

    if snake in enemies:
        print(f"  Enemy '{snake}' exists — skipping (delete from enemies.json to re-add)")
        return

    enemies[snake] = entry
    save_json(ENEMIES_PATH, enemies)
    print(f"  Added enemy '{snake}' to enemies.json")
    print(f"  → Edit 'location', 'ttk', 'combat_level' in data/enemies.json")


# --- Image preprocessing ---

def preprocess(img: Image.Image) -> Image.Image:
    img = img.convert("L")
    return img.point(lambda p: 255 if p > 160 else 0)


def ocr(image_path: str) -> str:
    img = preprocess(Image.open(image_path))
    text = pytesseract.image_to_string(img, config="--oem 3 --psm 6")
    return text.strip()


# --- Text helpers ---

def to_snake(text: str) -> str:
    name = text.strip().lower()
    name = re.sub(r"[^a-z0-9\s]", "", name)
    return re.sub(r"\s+", "_", name)


def to_enum_key(text: str) -> str:
    name = text.strip().upper()
    name = re.sub(r"[^A-Z0-9\s]", "", name)
    return re.sub(r"\s+", "_", name)


def clean_item_name(raw: str) -> str:
    name = raw.strip()
    name = re.sub(r"^[^A-Za-z]+", "", name)
    name = re.sub(r"[^A-Za-z]+$", "", name)
    name = name.strip()
    stripped = re.sub(r"[^A-Za-z]", "", name)
    if len(stripped) <= 4:
        suffix = stripped[-2:] if len(stripped) >= 2 else stripped[-1:]
        if re.match(r"^[GCgc][PpBb]?$", suffix):
            return "GP"
    return name


def parse_qty(qty_text: str) -> tuple[int, int] | None:
    qty_text = qty_text.strip().replace(",", "").replace("O", "0").replace("o", "0")
    m = re.match(r"(\d+)\s*[-–]\s*(\d+)", qty_text)
    if m:
        return int(m.group(1)), int(m.group(2))
    m = re.match(r"(\d+)", qty_text)
    if m:
        v = int(m.group(1))
        return v, v
    return None


def parse_chance(text: str) -> float:
    nums = re.findall(r"(\d+)", text.replace("%", ""))
    if nums:
        v = int(nums[-1])
        return v / 100 if v > 1 else v
    return 1.0


# --- Section tracking ---

SECTION_HEADERS = {
    "always drops": 1.0,
    "possible extra drops": None,
}


def classify_line(line: str) -> str | None:
    lower = line.strip().rstrip(":").lower()
    for name in SECTION_HEADERS:
        if name in lower or lower in name:
            return name
    return None


SKIP_LINES = {"drops", "drop", "qty", "chance", "item", "in order of most common to least common"}


def is_skip_line(line: str) -> bool:
    lower = line.strip().rstrip(":").strip().lower()
    for skip in SKIP_LINES:
        if skip in lower:
            return True
    return False


# --- Drop line parsing ---

def _parse_match(groups: tuple[str, ...], fields: list[str], default_chance: float) -> dict | None:
    result = {}
    for i, field in enumerate(fields):
        result[field] = groups[i].strip()
    name = clean_item_name(result["name"])

    if "min" in result and "max" in result:
        min_v = parse_qty(result["min"])
        max_v = parse_qty(result["max"])
        if not min_v or not max_v:
            return None
        min_qty, max_qty = min_v[0], max_v[1]
    else:
        qty = parse_qty(result["qty"])
        if not qty:
            return None
        min_qty = max_qty = qty[0]

    chance_str = result.get("chance")
    chance = parse_chance(chance_str) if chance_str else default_chance
    average = ((min_qty + max_qty) / 2) * min(chance, 1.0)
    return {ITEM: name, AVERAGE: average}


X_ITEM_PATTERNS = [
    (re.compile(r"[Uu]p\s*[Tt]o\s*(\d+)\s*[x×]?\s*(.+)"), ["max", "name"]),
    (re.compile(r"(\d[\d,]*)\s*[x×]\s*(.+)"), ["qty", "name"]),
    (re.compile(r"(\d[\d,]*)\s*[-–]\s*(\d[\d,]*)\s+(.+)"), ["min", "max", "name"]),
]

COLON_PATTERNS = [
    (True, re.compile(r"([A-Za-z][A-Za-z\s]+?)\s*[:]?\s*(\d[\d,]*)\s*[-–]\s*(\d[\d,]*)\s+\(?\s*(\d+\.?\d*)\s*%?\s*\)?"), ["name", "min", "max", "chance"]),
    (True, re.compile(r"([A-Za-z][A-Za-z\s]+?)\s*[:]?\s*(\d[\d,]*)\s+\(?\s*(\d+\.?\d*)\s*%?\s*\)?"), ["name", "qty", "chance"]),
    (False, re.compile(r"([A-Za-z][A-Za-z\s]+?)\s*[:]?\s*(\d[\d,]*)\s*[-–]\s*(\d[\d,]*)"), ["name", "min", "max"]),
    (False, re.compile(r"([A-Za-z][A-Za-z\s]+?)\s*[:]?\s*(\d[\d,]*)"), ["name", "qty"]),
]


def parse_drop_line(line: str, default_chance: float = 1.0) -> dict | None:
    line = line.strip()
    if not line:
        return None

    for pattern, fields in X_ITEM_PATTERNS:
        m = pattern.match(line)
        if not m:
            continue
        groups = m.groups()
        name = clean_item_name(groups[fields.index("name")].strip().rstrip("."))
        name = re.sub(r"^[x×]\s*", "", name)
        if not name:
            continue

        if "min" in fields and "max" in fields:
            min_v = parse_qty(groups[fields.index("min")])
            max_v = parse_qty(groups[fields.index("max")])
            if not min_v or not max_v:
                continue
            min_qty, max_qty = min_v[0], max_v[1]
        elif fields[0] == "max" and fields[1] == "name":
            max_v = parse_qty(groups[0])
            if not max_v:
                continue
            min_qty, max_qty = 0, max_v[1]
        else:
            qty = parse_qty(groups[0])
            if not qty:
                continue
            min_qty = max_qty = qty[0]

        chance = default_chance
        average = ((min_qty + max_qty) / 2) * min(chance, 1.0)
        return {ITEM: name, AVERAGE: average}

    for has_chance, pattern, fields in COLON_PATTERNS:
        if has_chance:
            m = pattern.match(line)
        else:
            m = pattern.fullmatch(line)
        if not m:
            continue
        result = _parse_match(m.groups(), fields, default_chance)
        if result:
            return result

    return None


# --- Enemy name detection ---

def find_enemy_name(lines: list[str]) -> str | None:
    for l in lines:
        cleaned = l.strip(": \t-.")
        if not cleaned:
            continue
        lower = cleaned.lower()
        if lower in SKIP_LINES or any(skip in lower for skip in SKIP_LINES):
            continue
        if classify_line(l):
            continue
        if re.search(r"\d", cleaned):
            continue
        return cleaned
    return None


# --- Main ---

def main():
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <screenshot.png>")
        print(f"       {sys.argv[0]} <screenshot.png> --item")
        sys.exit(1)

    path = sys.argv[1]
    item_mode = "--item" in sys.argv

    if not Path(path).exists():
        print(f"File not found: {path}")
        sys.exit(1)

    raw_text = ocr(path)
    lines = raw_text.splitlines()
    non_empty = [l for l in lines if l.strip()]

    print(f"--- {path} ---")
    print(f"OCR:\n{raw_text}\n")

    if item_mode:
        name = clean_item_name(non_empty[0] if non_empty else "")
        if name:
            commit_item(name)
        else:
            print("Could not identify item name.")
        return

    enemy_name = find_enemy_name(non_empty)
    if not enemy_name:
        print("Could not determine enemy name from text.")
        sys.exit(1)

    drops = []
    current_chance = 1.0

    for line in non_empty:
        stripped = line.strip()

        section = classify_line(stripped)
        if section:
            chance_val = SECTION_HEADERS[section]
            current_chance = chance_val if chance_val is not None else 1.0
            continue

        if is_skip_line(stripped):
            continue

        if stripped.lower() == enemy_name.lower():
            continue

        d = parse_drop_line(stripped, default_chance=current_chance)
        if d:
            drops.append(d)

    if not drops:
        print("Could not parse any drops from text.")
        sys.exit(1)

    # First ensure all drop items exist in items.json
    for d in drops:
        commit_item(d[ITEM])

    commit_enemy(enemy_name, drops)


if __name__ == "__main__":
    main()
