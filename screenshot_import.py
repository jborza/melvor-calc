import re
import sys
from pathlib import Path

import pytesseract
from PIL import Image

from items import Item, ITEM_VALUES


def preprocess(img: Image.Image) -> Image.Image:
    img = img.convert("L")
    # Increase contrast with threshold
    threshold = img.point(lambda p: 255 if p > 160 else 0)
    return threshold


def ocr(image_path: str) -> str:
    img = preprocess(Image.open(image_path))
    text = pytesseract.image_to_string(img, config="--oem 3 --psm 6")
    return text.strip()


def to_snake(text: str) -> str:
    name = text.strip().lower()
    name = re.sub(r"[^a-z0-9\s]", "", name)
    return re.sub(r"\s+", "_", name)


def to_enum_key(text: str) -> str:
    name = text.strip().upper()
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


def find_enemy_name(lines: list[str]) -> str | None:
    # Filter lines that look like they contain drops (have numbers)
    non_drop_lines = [l for l in lines if not re.search(r"\d", l)]
    for l in non_drop_lines:
        cleaned = l.strip(": \t-")
        if cleaned and cleaned.lower() not in ("drops", "drop", "", "qty", "chance", "item"):
            return cleaned
    return None


PATTERN_MAP = [
    # 0: Item: min-max (no chance) — try before chance patterns to avoid ambiguity
    (re.compile(r"([A-Za-z][A-Za-z\s]+?)\s*[:]?\s*(\d[\d,]*)\s*[-–]\s*(\d[\d,]*)"),
     ["name", "min", "max"]),
    # 1: Item: min (no chance)
    (re.compile(r"([A-Za-z][A-Za-z\s]+?)\s*[:]?\s*(\d[\d,]*)"),
     ["name", "qty"]),
    # 2: Item: min-max (chance%) — % or parens required for chance
    (re.compile(r"([A-Za-z][A-Za-z\s]+?)\s*[:]?\s*(\d[\d,]*)\s*[-–]\s*(\d[\d,]*)\s+\(?\s*(\d+\.?\d*)\s*%?\s*\)?"),
     ["name", "min", "max", "chance"]),
    # 3: Item: min (chance%) — % required
    (re.compile(r"([A-Za-z][A-Za-z\s]+?)\s*[:]?\s*(\d[\d,]*)\s+\(?\s*(\d+\.?\d*)\s*%?\s*\)?"),
     ["name", "qty", "chance"]),
]


def parse_drop_line(line: str) -> dict | None:
    line = line.strip()
    if not line:
        return None

    for pattern, fields in PATTERN_MAP:
        m = pattern.match(line)
        if not m:
            continue
        groups = m.groups()
        result = {}
        for i, field in enumerate(fields):
            result[field] = groups[i].strip()

        name = result["name"]

        if "min" in result and "max" in result:
            min_v = parse_qty(result["min"])
            max_v = parse_qty(result["max"])
            if not min_v or not max_v:
                continue
            min_qty, max_qty = min_v[0], max_v[1]
        else:
            qty = parse_qty(result["qty"])
            if not qty:
                continue
            min_qty = max_qty = qty[0]

        chance_str = result.get("chance")
        chance = parse_chance(chance_str) if chance_str else 1.0

        return {"item": name, "min": min_qty, "max": max_qty, "chance": min(chance, 1.0)}

    return None


def generate_code(enemy_name: str, drops: list[dict]) -> None:
    print(f"--- Generated from: {enemy_name} ---")
    print()

    # Collect items needing enum entries / value entries
    item_entries = []
    for d in drops:
        ikey = to_enum_key(d["item"])
        ival = to_snake(d["item"])
        exists = ikey in Item.__members__
        if not exists:
            item_entries.append((ikey, ival))
        elif Item[ikey].value != ival:
            item_entries.append((ikey, ival))

    if item_entries:
        print("# Add to Item enum in items.py:")
        for ikey, ival in item_entries:
            print(f"{ikey} = \"{ival}\"")
        print()

    # Item values
    val_entries = []
    for d in drops:
        ikey = to_enum_key(d["item"])
        if ikey not in ITEM_VALUES:
            val_entries.append(ikey)

    if val_entries:
        print("# Add to ITEM_VALUES in items.py:")
        for ikey in val_entries:
            print(f"{Item.__name__}.{ikey}: 0,  # TODO: set gold value")
        print()

    # Enemy enum entry
    ekey = to_enum_key(enemy_name)
    eval_ = to_snake(enemy_name)
    print(f"# Add to Enemy enum in enemies.py:")
    print(f'{ekey} = "{eval_}"')
    print()

    # Enemy drops entry
    print(f"# Add to ENEMIES dict in enemies.py:")
    print(f"{ekey}: [")
    for d in drops:
        ikey = to_enum_key(d["item"])
        print(f"    {{")
        print(f"        \"item\": Item.{ikey},")
        print(f"        \"min\": {d['min']},")
        print(f"        \"max\": {d['max']},")
        print(f"        \"chance\": {d['chance']},")
        print(f"    }},")
    print("],")

    print()
    print("--- end ---")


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
    for line in non_empty:
        d = parse_drop_line(line)
        if d:
            drops.append(d)

    if not drops:
        print(f"Could not parse any drops from text.")
        print(f"Raw OCR text:\n{raw_text}")
        sys.exit(1)

    generate_code(enemy_name, drops)


if __name__ == "__main__":
    main()
