from enum import Enum

class Item(Enum):
    FEATHER = "feather"
    BONES = "bones"
    RAW_CHICKEN = "raw_chicken"
    LEATHER = "leather"
    RAW_BEEF = "raw_beef"
    WATER_RUNE = "water_rune"
    BODY_RUNE = "body_rune"
    RAW_SHRIMP = "raw_shrimp"
    RAW_SARDINE = "raw_sardine"
    POTATOES = "potatoes"
    GP = "gp"
    POTATO = "potato"
    GARUM_SEEDS = "garum_seeds"
    BRONZE_SHIELD = "bronze_shield"
    BRONZE_BATTLEAXE = "bronze_battleaxe"
    POTATO_SEEDS = "potato_seeds"
    ONION_SEEDS = "onion_seeds"
    CABBAGE_SEEDS = "cabbage_seeds"
    TOMATO_SEEDS = "tomato_seeds"

ITEM_VALUES = {
    Item.FEATHER: 2,
    Item.BONES: 5,
    Item.RAW_CHICKEN: 1,
    Item.LEATHER: 50,
    Item.RAW_BEEF: 5,
    Item.WATER_RUNE: 4,
    Item.BODY_RUNE: 3,
    Item.RAW_SHRIMP: 2,
    Item.RAW_SARDINE: 3,
    Item.GP: 1,
    Item.POTATO: 1, 
    Item.GARUM_SEEDS: 1,  # TODO: set gold value
    Item.BRONZE_SHIELD: 1,  
    Item.BRONZE_BATTLEAXE: 2,
    Item.POTATO_SEEDS: 5/8.0,
    Item.ONION_SEEDS: 1,
    Item.CABBAGE_SEEDS: 1,
    Item.TOMATO_SEEDS: 1,
}
