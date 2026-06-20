import re
import sys
from pathlib import Path

import pytesseract
from PIL import Image

from items import Item, ITEM_VALUES
from enemies import ITEM, AVERAGE, LOCATION, TTK, DROPS


# --- Image preprocessing ---

def preprocess(img: Image.Image) -> Image.Image:
    img = img.convert("L")
    threshold = img.point(lambda p: 255 if p > 160 else 0)
    return threshold


def ocr(image_path: str) -> str:
    img = preprocess(Image.open(image_path))
    text = pytesseract.image_to_string(img, config="--oem 3 --psm 6")
    return text.strip()


# --- Text helpers ---

def clean_item_name(raw: str) -> str:
    """Strip icon artifacts and OCR junk from an item name."""
    name = raw.strip()
    name = re.sub(r"^[^A-Za-z]+", "", name)
    name = re.sub(r"[^A-Za-z]+$", "", name)
    name = name.strip()
    # Normalize GP — icon artifacts often precede "GP" text
    stripped = re.sub(r"[^A-Za-z]", "", name)
    if len(stripped) <= 4:
        # Check last 1-2 chars match GP pattern: G/C + P/B (case-insensitive)
        suffix = stripped[-2:] if len(stripped) >= 2 else stripped[-1:]
        if re.match(r"^[GCgc][PpBb]?$", suffix):
            return "GP"
    return name


def to_snake(text: str) -> str:
    name = clean_item_name(text).strip().lower()
    name = re.sub(r"[^a-z0-9\s]", "", name)
    return re.sub(r"\s+", "_", name)


def to_enum_key(text: str) -> str:
    name = clean_item_name(text).strip().upper()
    name = re.sub(r"[^A-Z0-9\s]", "", name)
    return re.sub(r"\s+", "_", name)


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
    """Return section name if line is a section header, else None."""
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


# --- Drop line patterns ---

def _parse_match(groups: tuple[str, ...], fields: list[str]) -> dict | None:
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
    chance = parse_chance(chance_str) if chance_str else 1.0
    average = ((min_qty + max_qty) / 2) * min(chance, 1.0)
    return {ITEM: name, AVERAGE: average}


# These patterns include the item name (so they match the standard colon format)
STANDARD_PATTERNS = [
    # 0: skip colon with qty always drops 1-5 (no item name — ends with number)
    # Not used for item drops per se; handled by new patterns below
]

# Patterns for the "x Item" format and friends
X_ITEM_PATTERNS = [
    # "Up to N x Item"
    (re.compile(r"[Uu]p\s*[Tt]o\s*(\d+)\s*[x×]?\s*(.+)"),
     ["max", "name"]),
    # "N x Item"
    (re.compile(r"(\d[\d,]*)\s*[x×]\s*(.+)"),
     ["qty", "name"]),
    # "N-M Item" (range with trailing name, e.g. "1-5 GP")
    (re.compile(r"(\d[\d,]*)\s*[-–]\s*(\d[\d,]*)\s+(.+)"),
     ["min", "max", "name"]),
]

# Standard colon or space-separated patterns
COLON_PATTERNS = [
    # Item: min-max (chance%)
    (True, re.compile(r"([A-Za-z][A-Za-z\s]+?)\s*[:]?\s*(\d[\d,]*)\s*[-–]\s*(\d[\d,]*)\s+\(?\s*(\d+\.?\d*)\s*%?\s*\)?"),
     ["name", "min", "max", "chance"]),
    # Item: qty (chance%)
    (True, re.compile(r"([A-Za-z][A-Za-z\s]+?)\s*[:]?\s*(\d[\d,]*)\s+\(?\s*(\d+\.?\d*)\s*%?\s*\)?"),
     ["name", "qty", "chance"]),
    # Item: min-max (no chance, full line)
    (False, re.compile(r"([A-Za-z][A-Za-z\s]+?)\s*[:]?\s*(\d[\d,]*)\s*[-–]\s*(\d[\d,]*)"),
     ["name", "min", "max"]),
    # Item: qty (no chance, full line)
    (False, re.compile(r"([A-Za-z][A-Za-z\s]+?)\s*[:]?\s*(\d[\d,]*)"),
     ["name", "qty"]),
]


def parse_drop_line(line: str, default_chance: float | None = 1.0) -> dict | None:
    line = line.strip()
    if not line:
        return None

    # Try "x Item" formats
    for pattern, fields in X_ITEM_PATTERNS:
        m = pattern.match(line)
        if not m:
            continue
        groups = m.groups()
        name = clean_item_name(groups[fields.index("name")].strip().rstrip("."))
        # Normalize: if name has leading "x " or "× ", strip it (in case OCR glues them)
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
            # "Up to N x Item" -> min=0, max=N
            max_v = parse_qty(groups[0])
            if not max_v:
                continue
            min_qty, max_qty = 0, max_v[1]
        else:
            qty = parse_qty(groups[0])
            if not qty:
                continue
            min_qty = max_qty = qty[0]

        chance = default_chance if default_chance is not None else 1.0
        average = ((min_qty + max_qty) / 2) * min(chance, 1.0)
    return {ITEM: name, AVERAGE: average}

    # Try colon/space-separated patterns
    for has_chance, pattern, fields in COLON_PATTERNS:
        if has_chance:
            m = pattern.match(line)
        else:
            m = pattern.fullmatch(line)
        if not m:
            continue
        result = _parse_match(m.groups(), fields)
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
        if lower in SKIP_LINES:
            continue
        if any(skip in lower for skip in SKIP_LINES):
            continue
        if classify_line(l):
            continue
        # Must be a line without numbers (enemy name shouldn't have digits)
        if re.search(r"\d", cleaned):
            continue
        return cleaned
    return None


# --- Code generation ---

def generate_code(enemy_name: str, drops: list[dict]) -> None:
    print(f"--- Generated from: {enemy_name} ---")
    print()

    item_entries = []
    for d in drops:
        ikey = to_enum_key(d[ITEM])
        ival = to_snake(d[ITEM])
        exists = ikey in Item.__members__
        if not exists:
            item_entries.append((ikey, ival))
        elif Item[ikey].value != ival:
            item_entries.append((ikey, ival))

    if item_entries:
        print("# Add to Item enum in items.py:")
        for ikey, ival in item_entries:
            print(f"    {ikey} = \"{ival}\"")
    else:
        print("# (all items already in Item enum)")
    print()

    val_entries = []
    for d in drops:
        ikey = to_enum_key(d[ITEM])
        if ikey in Item.__members__:
            if Item[ikey] not in ITEM_VALUES:
                val_entries.append(ikey)
        else:
            val_entries.append(ikey)

    if val_entries:
        print("# Add to ITEM_VALUES in items.py:")
        for ikey in val_entries:
            print(f"    Item.{ikey}: 0,  # TODO: set gold value")
    else:
        print("# (all items already have values in ITEM_VALUES)")
    print()

    ekey = to_enum_key(enemy_name)
    eval_ = to_snake(enemy_name)
    print(f"# Add to Enemy enum in enemies.py:")
    print(f"    {ekey} = \"{eval_}\"")
    print()

    print(f"# Add to ENEMIES dict in enemies.py:")
    print(f"    Enemy.{ekey}: {{")
    print(f"        LOCATION: ...,  # TODO: e.g. Location.FARM")
    print(f"        TTK: 1.0,  # TODO: seconds per kill")
    print(f"        DROPS: [")
    for d in drops:
        ikey = to_enum_key(d[ITEM])
        print(f"            {{ITEM: Item.{ikey}, AVERAGE: {d[AVERAGE]}}},")
    print(f"        ],")
    print(f"    }},")

    print()
    print("--- end ---")


# --- Main ---

def main():
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <screenshot.png>")
        sys.exit(1)

    path = sys.argv[1]
    if not Path(path).exists():
        print(f"File not found: {path}")
        sys.exit(1)

    raw_text = ocr(path)
    lines = raw_text.splitlines()
    non_empty = [l for l in lines if l.strip()]

    enemy_name = find_enemy_name(non_empty)
    if not enemy_name:
        print("Could not determine enemy name from text.")
        print(f"Raw OCR text:\n{raw_text}")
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
        print(f"Could not parse any drops from text.")
        print(f"Raw OCR text:\n{raw_text}")
        sys.exit(1)

    generate_code(enemy_name, drops)


if __name__ == "__main__":
    main()
