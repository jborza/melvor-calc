# melvor-calc

Gold-per-minute calculator for Melvor Idle enemies.

## Data structure

Enemies live in `enemies.py`. Each entry has a location, time-to-kill (ttk), and drops:

```python
ENEMIES = {
    Enemy.CHICKEN: {
        LOCATION: Location.FARM,
        TTK: 1.0,
        DROPS: [
            {ITEM: Item.FEATHER, AVERAGE: 25.5},
        ],
    },
}
```

`average` is the mean quantity per kill (accounts for both quantity range and drop chance).

Items and their gold values are in `items.py`.

## Usage

```
python calc.py
```

Iterates all enemies and prints GPM grouped by location.

## Adding enemies by hand

1. Add any new items to `Item` enum and `ITEM_VALUES` in `items.py`
2. Add enemy to `Enemy` enum and its drops to `ENEMIES` in `enemies.py`

## Adding enemies from screenshots — `screenshot_import.py`

Requires [Tesseract OCR](https://github.com/tesseract-ocr/tesseract) and `pytesseract`.

```
python screenshot_import.py path/to/screenshot.png
```

The tool OCRs the image, parses drop lines, and prints generated Python code to paste into `items.py` and `enemies.py`.

### Parsed formats

| Format | Example |
|---|---|
| `Item: min-max (chance%)` | `Feather: 1-90 (100%)` |
| `N x Item` | `1 x Bones` |
| `Up to N x Item` | `Up to 6 x Leather` |
| `N-M GP` (range with trailing name) | `1-5 GP` |

Section headers like `Always Drops:` and `Possible Extra Drops:` are recognized. Icon artifacts from OCR are automatically cleaned from item names.
