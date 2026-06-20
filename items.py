from enum import Enum

class Item(Enum):
    FEATHER = "feather"
    BONES = "bones"
    RAW_CHICKEN = "raw_chicken"
    COWHIDE = "cowhide"
    RAW_BEEF = "raw_beef"
    WATER_RUNE = "water_rune"
    BODY_RUNE = "body_rune"
    RAW_SHRIMP = "raw_shrimp"
    RAW_SARDINE = "raw_sardine"
    GP = "gp"
    POTATO = "potato"

ITEM_VALUES = {
    Item.FEATHER: 15,
    Item.BONES: 5,
    Item.RAW_CHICKEN: 5,
    Item.COWHIDE: 30,
    Item.RAW_BEEF: 5,
    Item.WATER_RUNE: 4,
    Item.BODY_RUNE: 3,
    Item.RAW_SHRIMP: 2,
    Item.RAW_SARDINE: 3,
    Item.GP: 1,
    Item.POTATO: 0,  # TODO: set gold value
}
