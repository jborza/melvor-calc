from enum import Enum

from items import Item

LOCATION = "location"
TTK = "ttk"
DROPS = "drops"
ITEM = "item"
AVERAGE = "average"


class Location(Enum):
    FARM = "farm"
    GOLBIN_VILLAGE = "golbin_village"
    GRAVEYARD = "graveyard"

class Enemy(Enum):
    CHICKEN = "chicken"
    COW = "cow"
    PLANT = "plant"
    GOLBIN = "golbin"
    RANGED_GOLBIN = "ranged_golbin"
    JUNIOR_FARMER = "junior_farmer"
    
ENEMIES = {
    Enemy.CHICKEN: {
        LOCATION: Location.FARM,
        TTK: 7,
        DROPS: [
            {ITEM: Item.FEATHER, AVERAGE: 36}, #0-90
            {ITEM: Item.BONES, AVERAGE: 0.5},
            {ITEM: Item.RAW_CHICKEN, AVERAGE: 0.66}, 
            {ITEM: Item.GP, AVERAGE: 2.5},
        ],
    },
    Enemy.COW: {
        LOCATION: Location.FARM,
        TTK: 12.0,
        DROPS: [
            {ITEM: Item.LEATHER, AVERAGE: 2},
            {ITEM: Item.BONES, AVERAGE: 0.5},
            {ITEM: Item.RAW_BEEF, AVERAGE: 2.2},
            {ITEM: Item.GP, AVERAGE: 2.5},
        ],
    },
    Enemy.PLANT: {
        LOCATION: Location.FARM,
        TTK: 7,
        DROPS: [
            {ITEM: Item.GP, AVERAGE: 2.5},
            {ITEM: Item.POTATO, AVERAGE: 3.0},
        ],
    },
    Enemy.GOLBIN: {
        LOCATION: Location.GOLBIN_VILLAGE,
        TTK: 10,
        DROPS: [
            {ITEM: Item.GP, AVERAGE: 6.0},
            {ITEM: Item.BONES, AVERAGE: 0.5},
            {ITEM: Item.WATER_RUNE, AVERAGE: 1.0},
            {ITEM: Item.BODY_RUNE, AVERAGE: 1/2.0},
            {ITEM: Item.RAW_SHRIMP, AVERAGE: 1.5},
            {ITEM: Item.GARUM_SEEDS, AVERAGE: 0.5},
            {ITEM: Item.BRONZE_SHIELD, AVERAGE: 0.1},
            {ITEM: Item.BRONZE_BATTLEAXE, AVERAGE: 0.1},
        ],
    },
      Enemy.JUNIOR_FARMER: {
        LOCATION: Location.FARM,  
        TTK: 14,
        DROPS: [
            {ITEM: Item.GP, AVERAGE: 3.0},
            {ITEM: Item.BONES, AVERAGE: 0.5},
            {ITEM: Item.POTATO_SEEDS, AVERAGE: 6/8.0},
            {ITEM: Item.GARUM_SEEDS, AVERAGE: 3/8.0},
            {ITEM: Item.ONION_SEEDS, AVERAGE: 5/8.0},
            {ITEM: Item.CABBAGE_SEEDS, AVERAGE: 2/8.0},
            {ITEM: Item.TOMATO_SEEDS, AVERAGE: 1/8.0},
        ],
    },
      Enemy.RANGED_GOLBIN: {
        LOCATION: Location.GOLBIN_VILLAGE,
        TTK: (19+16+17.2+17+13+17+22+14)/8.0,
        DROPS: [
            {ITEM: Item.GP, AVERAGE: 6.0},
            {ITEM: Item.BONES, AVERAGE: 0.5},
            {ITEM: Item.BRONZE_ARROWS, AVERAGE: 2.0},
            {ITEM: Item.RAW_SHRIMP, AVERAGE: 0.6},
            {ITEM: Item.GARUM_SEEDS, AVERAGE: 0.1},
            {ITEM: Item.NORMAL_SHORTBOW, AVERAGE: 0.6},
            {ITEM: Item.SLINGSHOT, AVERAGE: 0.4},
            {ITEM: Item.OAK_SHORTBOW, AVERAGE: 0.1},
        ],
    },
}
