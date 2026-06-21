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
    BRONZE_ARROWS = "bronze_arrows"
    NORMAL_SHORTBOW = "normal_shortbow"
    SLINGSHOT = "slingshot"
    OAK_SHORTBOW = "oak_shortbow"
    SOURWEED_SEEDS = "sourweed_seeds"
    MANTALYME_SEEDS = "mantalyme_seeds"
    SWEETCORN_SEEDS = "sweetcorn_seeds"
    STRAWBERRY_SEEDS = "strawberry_seeds"
    WATERMELON_SEEDS = "watermelon_seeds"
    COMPOST = "compost"
    OAK_TREE_SEEDS = "oak_tree_seeds"
    SNAPE_GRASS_SEEDS = "snape_grass_seeds"
    HEADLESS_ARROWS = "headless_arrows"
    LEMONTYLE_SEEDS = "lemontyle_seeds"
    OXILYME_SEEDS = "oxilyme_seeds"
    WILLOW_TREE_SEEDS = "willow_tree_seeds"
    MAPLE_TREE_SEEDS = "maple_tree_seeds"
    YEW_TREE_SEEDS = "yew_tree_seeds"
    MAGIC_TREE_SEEDS = "magic_tree_seeds"
    BOBS_RAKE = "bobs_rake"
    IRON_ARROWS = "iron_arrows"
    STEEL_ARROWS = "steel_arrows"
    BEEF = "beef"
    STEEL_BOOTS = "steel_boots"
    STEEL_HELMET = "steel_helmet"
    STEEL_SHIELD = "steel_shield"
    STEEL_SWORD = "steel_sword"
    STEEL_SCIMITAR = "steel_scimitar"
    STEEL_PLATELEGS = "steel_platelegs"
    STEEL_PLATEBODY = "steel_platebody"
    BLACK_BOOTS = "black_boots"
    BLACK_HELMET = "black_helmet"
    BLACK_DAGGER = "black_dagger"
    BLACK_SHIELD = "black_shield"
    BLACK_SWORD = "black_sword"
    BLACK_BATTLEAXE = "black_battleaxe"
    BLACK_2H_SWORD = "black_2h_sword"
    BLACK_SCIMITAR = "black_scimitar"
    BLACK_PLATELEGS = "black_platelegs"
    BLACK_PLATEBODY = "black_platebody"
    MITHRIL_ARROWS = "mithril_arrows"
    ADAMANT_ARROWS = "adamant_arrows"
    AMULET_OF_RANGED = "amulet_of_ranged"
    RUBY = "ruby"
    IRON_PLATELEGS = "iron_platelegs"
    IRON_PLATEBODY = "iron_platebody"
    IRON_BOOTS = "iron_boots"

ITEM_VALUES = {
    Item.FEATHER: 2,
    Item.BONES: 5,
    Item.RAW_CHICKEN: 1,
    Item.LEATHER: 50,
    Item.RAW_BEEF: 5,
    Item.WATER_RUNE: 4,
    Item.BODY_RUNE: 4,
    Item.RAW_SHRIMP: 2,
    Item.RAW_SARDINE: 3,
    Item.GP: 1,
    Item.POTATO: 1, 
    Item.GARUM_SEEDS: 3,
    Item.BRONZE_SHIELD: 1,  
    Item.BRONZE_BATTLEAXE: 2,
    Item.POTATO_SEEDS: 1,
    Item.ONION_SEEDS: 5,
    Item.CABBAGE_SEEDS: 10,
    Item.TOMATO_SEEDS: 20,
    Item.BRONZE_ARROWS: 1, 
    Item.NORMAL_SHORTBOW: 5,
    Item.SLINGSHOT: 15,
    Item.OAK_SHORTBOW: 0,  # TODO: set gold value
    Item.SOURWEED_SEEDS: 1,
    Item.MANTALYME_SEEDS: 2,
    Item.SWEETCORN_SEEDS: 3,
    Item.STRAWBERRY_SEEDS: 4,
    Item.WATERMELON_SEEDS: 5,
    Item.COMPOST: 1,
    Item.OAK_TREE_SEEDS: 10,
    Item.SOURWEED_SEEDS: 0,  
    Item.MANTALYME_SEEDS: 0,  
    Item.SWEETCORN_SEEDS: 30,  
    Item.STRAWBERRY_SEEDS: 0,  
    Item.WATERMELON_SEEDS: 0,  
    Item.COMPOST: 0,  
    Item.OAK_TREE_SEEDS: 0,  
    Item.SNAPE_GRASS_SEEDS: 0,  
    Item.HEADLESS_ARROWS: 1,  
    Item.LEMONTYLE_SEEDS: 0,  
    Item.OXILYME_SEEDS: 0,  
    Item.WILLOW_TREE_SEEDS: 0,  
    Item.MAPLE_TREE_SEEDS: 0,  
    Item.YEW_TREE_SEEDS: 0,  
    Item.MAGIC_TREE_SEEDS: 0,  
    Item.BOBS_RAKE: 0,  
    Item.IRON_ARROWS: 0,  
    Item.STEEL_ARROWS: 0,  
    Item.BEEF: 5,
    Item.STEEL_BOOTS: 10,  
    Item.STEEL_HELMET: 18,  
    Item.STEEL_SHIELD: 23,  
    Item.STEEL_SWORD: 10,  
    Item.STEEL_SCIMITAR: 10,  
    Item.STEEL_PLATELEGS: 25,  
    Item.STEEL_PLATEBODY: 10, 
    Item.BLACK_BOOTS: 18,  
    Item.BLACK_HELMET: 18,  
    Item.BLACK_DAGGER: 18,  
    Item.BLACK_SHIELD: 18,  
    Item.BLACK_SWORD: 18,  
    Item.BLACK_BATTLEAXE: 18,  
    Item.BLACK_2H_SWORD: 18,  
    Item.BLACK_SCIMITAR: 18,  
    Item.BLACK_PLATELEGS: 18,  
    Item.BLACK_PLATEBODY: 18,  
    Item.MITHRIL_ARROWS: 0,  
    Item.ADAMANT_ARROWS: 0,  
    Item.AMULET_OF_RANGED: 0, 
    Item.RUBY: 555, 
    Item.IRON_PLATELEGS: 21,
    Item.IRON_PLATEBODY: 21,
    Item.IRON_BOOTS: 13,
}
