from enum import Enum

from items import Item

LOCATION = "location"
TTK = "ttk"
DROPS = "drops"
ITEM = "item"
AVERAGE = "average"


class Location(Enum):
    FARM = "farm"

class Enemy(Enum):
    CHICKEN = "chicken"
    COW = "cow"
    PLANT = "plant"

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
}
