from enum import Enum

from items import Item

LOCATION = "location"
TTK = "ttk"
COMBAT_LEVEL = "combat_level"
DROPS = "drops"
ITEM = "item"
AVERAGE = "average"


class Location(Enum):
    FARM = "Farm"
    GOLBIN_VILLAGE = "Golbin Village"
    GRAVEYARD = "Graveyard"
    SANDY_SHORES = "Sandy Shores"
    WET_FOREST = "Wet Forest"
    BANDIT_HIDEOUT = "Bandit Hideout"
    GIANT_DUNGEON = "Giant Dungeon"
    ICY_HILLS = "Icy Hills"
    CASTLE_OF_KINGS = "Castle of Kings"

class Enemy(Enum):
    PLANT = "plant"
    CHICKEN = "chicken"
    COW = "cow"
    JUNIOR_FARMER = "junior_farmer"
    ADULT_FARMER = "adult_farmer"
    MASTER_FARMER = "master_farmer"
    GOLBIN = "golbin"
    RANGED_GOLBIN = "ranged_golbin"
    SKELETON = "skeleton"
    ZOMBIE = "zombie"
    SEAGULL = "seagull"
    BANDIT_TRAINEE = "bandit_trainee"
    BANDIT = "bandit"
    STEEL_KNIGHT = "steel_knight"
    BLACK_KNIGHT = "black_knight"
     
     
ENEMIES = {
    Enemy.PLANT: {
        LOCATION: Location.FARM,
        TTK: 7,
        COMBAT_LEVEL: 1,
        DROPS: [
            {ITEM: Item.GP, AVERAGE: 2.5},
            {ITEM: Item.POTATO, AVERAGE: 3.0},
        ],
    },
    Enemy.CHICKEN: {
        LOCATION: Location.FARM,
        TTK: 7,
        COMBAT_LEVEL: 1,
        DROPS: [
            {ITEM: Item.FEATHER, AVERAGE: 36}, #0-90
            {ITEM: Item.BONES, AVERAGE: 1},
            {ITEM: Item.RAW_CHICKEN, AVERAGE: 0.66}, 
            {ITEM: Item.GP, AVERAGE: 2.5},
        ],
    },
    Enemy.COW: {
        LOCATION: Location.FARM,
        TTK: 12.0,
        COMBAT_LEVEL: 2,
        DROPS: [
            {ITEM: Item.LEATHER, AVERAGE: 2},
            {ITEM: Item.BONES, AVERAGE: 1},
            {ITEM: Item.RAW_BEEF, AVERAGE: 2.2},
            {ITEM: Item.GP, AVERAGE: 2.5},
        ],
    },
    Enemy.JUNIOR_FARMER: {
        LOCATION: Location.FARM,  
        TTK: 14,
        COMBAT_LEVEL: 4,
        DROPS: [
            {ITEM: Item.GP, AVERAGE: 3.0},
            {ITEM: Item.BONES, AVERAGE: 1},
            {ITEM: Item.POTATO_SEEDS, AVERAGE: 6/8.0},
            {ITEM: Item.GARUM_SEEDS, AVERAGE: 3/8.0},
            {ITEM: Item.ONION_SEEDS, AVERAGE: 5/8.0},
            {ITEM: Item.CABBAGE_SEEDS, AVERAGE: 2/8.0},
            {ITEM: Item.TOMATO_SEEDS, AVERAGE: 1/8.0},
        ],
    },
    Enemy.ADULT_FARMER: {
        LOCATION: Location.FARM, 
        TTK: 14.0,
        COMBAT_LEVEL: 8,
        DROPS: [
            {ITEM: Item.GP, AVERAGE: 3.0},
            {ITEM: Item.BONES, AVERAGE: 1},
            {ITEM: Item.ONION_SEEDS, AVERAGE: 2.5},
            {ITEM: Item.CABBAGE_SEEDS, AVERAGE: 2.5},
            {ITEM: Item.TOMATO_SEEDS, AVERAGE: 2.5},
            {ITEM: Item.SOURWEED_SEEDS, AVERAGE: 1.0},
            {ITEM: Item.MANTALYME_SEEDS, AVERAGE: 1.0},
            {ITEM: Item.SWEETCORN_SEEDS, AVERAGE: 2.5},
            {ITEM: Item.STRAWBERRY_SEEDS, AVERAGE: 2.5},
            {ITEM: Item.WATERMELON_SEEDS, AVERAGE: 2.5},
            {ITEM: Item.COMPOST, AVERAGE: 2.5},
            {ITEM: Item.OAK_TREE_SEEDS, AVERAGE: 2.5},
            {ITEM: Item.SNAPE_GRASS_SEEDS, AVERAGE: 2.5},
        ],
    },
    Enemy.MASTER_FARMER: {
        LOCATION: Location.FARM, 
        TTK: 24.0,
        COMBAT_LEVEL: 15,
        DROPS: [
            {ITEM: Item.GP, AVERAGE: 3.0},
            {ITEM: Item.BONES, AVERAGE: 1.0},
            {ITEM: Item.TOMATO_SEEDS, AVERAGE: 4.0},
            {ITEM: Item.SWEETCORN_SEEDS, AVERAGE: 4.0},
            {ITEM: Item.OAK_TREE_SEEDS, AVERAGE: 4.0},
            {ITEM: Item.LEMONTYLE_SEEDS, AVERAGE: 1.0},
            {ITEM: Item.STRAWBERRY_SEEDS, AVERAGE: 4.0},
            {ITEM: Item.OXILYME_SEEDS, AVERAGE: 1.0},
            {ITEM: Item.WILLOW_TREE_SEEDS, AVERAGE: 4.0},
            {ITEM: Item.WATERMELON_SEEDS, AVERAGE: 4.0},
            {ITEM: Item.COMPOST, AVERAGE: 4.0},
            {ITEM: Item.MAPLE_TREE_SEEDS, AVERAGE: 4.0},
            {ITEM: Item.SNAPE_GRASS_SEEDS, AVERAGE: 4.0},
            {ITEM: Item.YEW_TREE_SEEDS, AVERAGE: 4.0},
            {ITEM: Item.MAGIC_TREE_SEEDS, AVERAGE: 4.0},
            {ITEM: Item.BOBS_RAKE, AVERAGE: 0.5},
        ],
    },
    Enemy.GOLBIN: {
        LOCATION: Location.GOLBIN_VILLAGE,
        TTK: 10,
        COMBAT_LEVEL: 3,
        DROPS: [
            {ITEM: Item.GP, AVERAGE: 6.0},
            {ITEM: Item.BONES, AVERAGE: 1},
            {ITEM: Item.WATER_RUNE, AVERAGE: 1.0},
            {ITEM: Item.BODY_RUNE, AVERAGE: 1/2.0},
            {ITEM: Item.RAW_SHRIMP, AVERAGE: 1.5},
            {ITEM: Item.GARUM_SEEDS, AVERAGE: 0.5},
            {ITEM: Item.BRONZE_SHIELD, AVERAGE: 0.1},
            {ITEM: Item.BRONZE_BATTLEAXE, AVERAGE: 0.1},
        ],
    },
    Enemy.RANGED_GOLBIN: {
        LOCATION: Location.GOLBIN_VILLAGE,
        TTK: (19+16+17.2+17+13+17+22+14)/8.0,
        COMBAT_LEVEL: 4,
        DROPS: [
            {ITEM: Item.GP, AVERAGE: 6.0},
            {ITEM: Item.BONES, AVERAGE: 1},
            {ITEM: Item.BRONZE_ARROWS, AVERAGE: 2.0},
            {ITEM: Item.RAW_SHRIMP, AVERAGE: 0.6},
            {ITEM: Item.GARUM_SEEDS, AVERAGE: 0.1},
            {ITEM: Item.NORMAL_SHORTBOW, AVERAGE: 0.6},
            {ITEM: Item.SLINGSHOT, AVERAGE: 0.4},
            {ITEM: Item.OAK_SHORTBOW, AVERAGE: 0.05},
        ],
    },
    Enemy.SKELETON: {
        LOCATION: Location.GRAVEYARD, 
        TTK: 14.0,
        COMBAT_LEVEL: 10,
        DROPS: [
            {ITEM: Item.GP, AVERAGE: 5.5},
            {ITEM: Item.BONES, AVERAGE: 0.5},
            {ITEM: Item.HEADLESS_ARROWS, AVERAGE: 2.5},
        ],
    },
    Enemy.SEAGULL: {
        LOCATION: Location.SANDY_SHORES, 
        TTK: 10.0,
        COMBAT_LEVEL: 1,
        DROPS: [
            {ITEM: Item.GP, AVERAGE: 3.0},
            {ITEM: Item.BONES, AVERAGE: 1.0},
            {ITEM: Item.FEATHER, AVERAGE: 27.5},
        ],
    },
    Enemy.BANDIT_TRAINEE: {
        LOCATION: Location.BANDIT_HIDEOUT, 
        TTK: 35,
        COMBAT_LEVEL: 21,
        DROPS: [
            {ITEM: Item.GP, AVERAGE: 15.5},
            {ITEM: Item.BONES, AVERAGE: 1.0},
            {ITEM: Item.BRONZE_ARROWS, AVERAGE: 5.0},
            {ITEM: Item.IRON_ARROWS, AVERAGE: 5.0},
            {ITEM: Item.STEEL_ARROWS, AVERAGE: 5.0},
            {ITEM: Item.LEMONTYLE_SEEDS, AVERAGE: 2.5},
        ],
    },
    Enemy.BANDIT: {
        LOCATION: Location.BANDIT_HIDEOUT, 
        TTK: 30.0,
        COMBAT_LEVEL: 40,
        DROPS: [
            {ITEM: Item.GP, AVERAGE: 15.5},
            {ITEM: Item.BONES, AVERAGE: 1.0},
            {ITEM: Item.STEEL_ARROWS, AVERAGE: 7.5},
            {ITEM: Item.MITHRIL_ARROWS, AVERAGE: 7.5},
            {ITEM: Item.ADAMANT_ARROWS, AVERAGE: 7.5},
            {ITEM: Item.OXILYME_SEEDS, AVERAGE: 2.5},
            {ITEM: Item.AMULET_OF_RANGED, AVERAGE: 0.5},
        ],
    },
    Enemy.STEEL_KNIGHT: {
        LOCATION: Location.CASTLE_OF_KINGS, 
        TTK: 1.0,
        COMBAT_LEVEL: 100,
        DROPS: [
            {ITEM: Item.GP, AVERAGE: 5.5},
            {ITEM: Item.BONES, AVERAGE: 1.0},
            {ITEM: Item.STEEL_BOOTS, AVERAGE: 0.1},
            {ITEM: Item.STEEL_HELMET, AVERAGE: 0.1},
            {ITEM: Item.STEEL_SHIELD, AVERAGE: 0.1},
            {ITEM: Item.STEEL_SWORD, AVERAGE: 0.1},
            {ITEM: Item.STEEL_SCIMITAR, AVERAGE: 0.1},
            {ITEM: Item.STEEL_PLATELEGS, AVERAGE: 0.1},
            {ITEM: Item.STEEL_PLATEBODY, AVERAGE: 0.1},
        ],
    },
     Enemy.BLACK_KNIGHT: {
        LOCATION: Location.CASTLE_OF_KINGS, 
        TTK: 30.0,
        COMBAT_LEVEL: 142,
        DROPS: [
            {ITEM: Item.GP, AVERAGE: 30.0},
            {ITEM: Item.BONES, AVERAGE: 1.0},
            {ITEM: Item.BLACK_BOOTS, AVERAGE: 0.1},
            {ITEM: Item.BLACK_HELMET, AVERAGE: 0.1},
            {ITEM: Item.BLACK_DAGGER, AVERAGE: 0.1},
            {ITEM: Item.BLACK_SHIELD, AVERAGE: 0.1},
            {ITEM: Item.BLACK_SWORD, AVERAGE: 0.1},
            {ITEM: Item.BLACK_BATTLEAXE, AVERAGE: 0.1},
            {ITEM: Item.BLACK_2H_SWORD, AVERAGE: 0.1},
            {ITEM: Item.BLACK_SCIMITAR, AVERAGE: 0.1},
            {ITEM: Item.BLACK_PLATELEGS, AVERAGE: 0.1},
            {ITEM: Item.BLACK_PLATEBODY, AVERAGE: 0.1},
        ],
    },
    Enemy.ZOMBIE: {
        LOCATION: Location.GRAVEYARD, 
        TTK: 30.0,  
        DROPS: [
            {ITEM: Item.GP, AVERAGE: 50.0},
            {ITEM: Item.BONES, AVERAGE: 1.0},
            {ITEM: Item.GARUM_SEEDS, AVERAGE: 1.5},
            {ITEM: Item.IRON_PLATEBODY, AVERAGE: 0.1},
            {ITEM: Item.IRON_BOOTS, AVERAGE: 0.1},
            {ITEM: Item.STEEL_PLATEBODY, AVERAGE: 0.1},
            {ITEM: Item.STEEL_BOOTS, AVERAGE: 0.1},
        ],
    },
}
