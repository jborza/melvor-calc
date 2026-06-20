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
        TTK: 1.0,
        DROPS: [
            {ITEM: Item.FEATHER, AVERAGE: 25.5},
            {ITEM: Item.BONES, AVERAGE: 1.0},
            {ITEM: Item.RAW_CHICKEN, AVERAGE: 2.0},
        ],
    },
    Enemy.COW: {
        LOCATION: Location.FARM,
        TTK: 1.0,
        DROPS: [
            {ITEM: Item.COWHIDE, AVERAGE: 3.5},
            {ITEM: Item.BONES, AVERAGE: 1.0},
            {ITEM: Item.RAW_BEEF, AVERAGE: 3.0},
        ],
    },
    Enemy.PLANT: {
        LOCATION: Location.FARM,
        TTK: 1.0,
        DROPS: [
            {ITEM: Item.GP, AVERAGE: 3.0},
            {ITEM: Item.POTATO, AVERAGE: 3.0},
        ],
    },
}
