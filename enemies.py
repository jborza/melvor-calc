from enum import Enum

from items import Item

class Enemy(Enum):
    CHICKEN = "chicken"
    COW = "cow"

ENEMIES = {
    Enemy.CHICKEN: [
        {"item": Item.FEATHER, "average": 25.5},
        {"item": Item.BONES, "average": 1.0},
        {"item": Item.RAW_CHICKEN, "average": 2.0},
    ],
    Enemy.COW: [
        {"item": Item.COWHIDE, "average": 3.5},
        {"item": Item.BONES, "average": 1.0},
        {"item": Item.RAW_BEEF, "average": 3.0},
    ],
}
