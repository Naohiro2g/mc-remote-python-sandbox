from typing import Literal, get_args

from mc_remote.mc_constants import block
from mc_remote.vec3 import Vec3

ObjectName = Literal[
    "cessna",
    "Football",
    "head",
    "RaspberryPi",
    "shuttle2",
    "shuttle1",
    "skyscraper",
    "traffic_cone",
]

OBJECTS_CONFIG: dict[ObjectName, dict] = {
    "cessna": {
        "COORDSSCALE": 2,
        "STARTCOORD": Vec3(-75, 25 + 50, -60),
        "CLEARAREA1": Vec3(-30, 15 + 50, -30),
        "CLEARAREA2": Vec3(-100, 65 + 50, -90),
        "DEFAULTBLOCK": [block.SEA_LANTERN, None],
        "MATERIALS": {
            "Default_Material": [block.WHITE_WOOL, 0],
            "red": [block.RED_WOOL, 0],
            "black": [block.BLACK_WOOL, 0],
            "yellow": [block.YELLOW_WOOL, 0],
            "white": [block.WHITE_WOOL, 0],
            "dkgrey": [block.GRAY_WOOL, 8],
            "glass": [block.GLASS, 5]
        },
        "SWAPYZ": False,
        "OBJ_FILE": "cessna.obj"
    },
    "Football": {
        "COORDSSCALE": 0.5,
        "STARTCOORD": Vec3(0, 0, 0),
        "CLEARAREA1": Vec3(-30, -20, -30),
        "CLEARAREA2": Vec3(30, 20, 30),
        "DEFAULTBLOCK": [block.SEA_LANTERN, None],
        "MATERIALS": {
            "Default_Material": [block.WHITE_WOOL, 0],
            "01___Default": [block.GOLD_BLOCK, 0],
            "02___Default": [block.SEA_LANTERN, 0],
            "glass": [block.GLASS, 5]
        },
        "SWAPYZ": False,
        "OBJ_FILE": "Football.obj"
    },
    "head": {
        "COORDSSCALE": 3,
        "STARTCOORD": Vec3(0, 5, 0),
        "CLEARAREA1": Vec3(-30, 5, -30),
        "CLEARAREA2": Vec3(30, 100, 30),
        "DEFAULTBLOCK": [block.WHITE_WOOL, None],
        "MATERIALS": {
            # "initialShadingGroup": [block.GLOWSTONE, 0]
            # "initialShadingGroup": [block.SEA_LANTERN, 0]
            "initialShadingGroup": [block.HONEY_BLOCK, 0]
        },
        "SWAPYZ": False,
        "OBJ_FILE": "head.obj"
    },
    "RaspberryPi": {
        "COORDSSCALE": 2000,
        "STARTCOORD": Vec3(0, 0, 0),
        "CLEARAREA1": Vec3(-50, 0, -150),
        "CLEARAREA2": Vec3(220, 40, 50),
        "DEFAULTBLOCK": [block.GRASS_BLOCK, None],
        "MATERIALS": {
            "Default_Material": [block.WHITE_WOOL, 0],
            "Material1": [block.LIME_WOOL, 0],
            "Goldenrod": [block.YELLOW_WOOL, 0],
            "0136_Charcoal": [block.GRAY_WOOL, 0],
            "Gray61": [block.GRAY_WOOL, 0],
            "Charcoal": [block.GRAY_WOOL, 0],
            "Color_002": [block.LIGHT_GRAY_WOOL, 0],
            "Color_008": [block.YELLOW_WOOL, 0],
            "Plastic_Green": [block.LIME_WOOL, 0],
            "MB_Pastic_White": [block.WHITE_WOOL, 0],
            "IO_Shiny": [block.IRON_BLOCK, 0],
            "Material4": [block.GRASS_BLOCK, 0],
            "Gainsboro3": [block.LIME_WOOL, 0],
            "CorrogateShiny1": [block.IRON_BLOCK, 0],
            "Gold": [block.GOLD_BLOCK, 0],
            "0129_WhiteSmoke": [block.WHITE_WOOL, 0],
            "Color_005": [block.WHITE_WOOL, 0],
            "USB_IO": [block.BLUE_WOOL, 0],
            "_Metal": [block.IRON_BLOCK, 0],
            "0132_LightGray": [block.LIGHT_GRAY_WOOL, 0]
        },
        "SWAPYZ": False,
        "OBJ_FILE": "RaspberryPi.obj"
    },
    "shuttle2": {
        "COORDSSCALE": 2,
        "STARTCOORD": Vec3(0, 63, 0),
        "CLEARAREA1": Vec3(-60, 63, -60),
        "CLEARAREA2": Vec3(60, 63, 60),
        "DEFAULTBLOCK": [block.SEA_LANTERN, None],
        "MATERIALS": {
            "Default_Material": [block.WHITE_WOOL, 0],
            "black": [block.BLACK_WOOL, 0],
            "red": [block.RED_WOOL, 0],
            "yellow": [block.YELLOW_WOOL, 0],
            "green": [block.GREEN_WOOL, 0],
            "blue": [block.BLUE_WOOL, 0],
            "brown": [block.BROWN_WOOL, 0],
            "lightgrey": [block.LIGHT_GRAY_WOOL, 0],
            "grey": [block.GRAY_WOOL, 0],
            "orange": [block.ORANGE_WOOL, 0]
        },
        "SWAPYZ": False,
        "OBJ_FILE": "shuttle2.obj"
    },
    "shuttle1": {
        "COORDSSCALE": 10,
        "STARTCOORD": Vec3(0, 0, 90),
        "CLEARAREA1": Vec3(-70, -20, 90),
        "CLEARAREA2": Vec3(70, 20, 120),
        "DEFAULTBLOCK": [block.SEA_LANTERN, None],
        "MATERIALS": {
            "glass": [block.GLASS, None],
            "bone": [block.WHITE_WOOL, 0],
            "fldkdkgrey": [block.GRAY_WOOL, 7],
            "redbrick": [block.RED_WOOL, 14],
            "black": [block.BLACK_WOOL, 15],
            "brass": [block.ORANGE_WOOL, 1],
            "dkdkgrey": [block.GRAY_WOOL, 7]
        },
        "SWAPYZ": True,
        "OBJ_FILE": "shuttle1.obj"
    },
    "skyscraper": {
        "COORDSSCALE": 1.4,
        "STARTCOORD": Vec3(0, 10, 15),
        "CLEARAREA1": Vec3(-30, -3, -15),
        "CLEARAREA2": Vec3(30, 65, 35),
        "DEFAULTBLOCK": [block.IRON_BLOCK, None],
        "MATERIALS": {
            "glass": [block.GLASS, None],
            "bone": [block.WHITE_WOOL, 0],
            "bluteal": [block.GREEN_WOOL, 7],
            "blutan": [block.GRAY_WOOL, 7],
            "tan": [block.YELLOW_WOOL, 14],
            "black": [block.BLACK_WOOL, 15],
            "brass": [block.GOLD_BLOCK, 1],
            "ltbrown": [block.ORANGE_WOOL, 1],
            "brown": [block.BROWN_WOOL, 7]
        },
        "SWAPYZ": False,
        "OBJ_FILE": "skyscraper.obj"
    },
    "traffic_cone": {
        "COORDSSCALE": 5,
        "STARTCOORD": Vec3(0, 0, 0),
        "CLEARAREA1": Vec3(-40, 0, -40),
        "CLEARAREA2": Vec3(40, 100, 40),
        "DEFAULTBLOCK": [block.SEA_LANTERN, None],
        "MATERIALS": {
            "Default_Material": [block.WHITE_WOOL, 0],
            "orange": [block.ORANGE_WOOL, 0],
            "white": [block.WHITE_WOOL, 5]
        },
        "SWAPYZ": False,
        "OBJ_FILE": "traffic_cone.obj"
    },
}

# ObjectName と OBJECTS_CONFIG のキーの食い違いを import 時に検出する
assert set(get_args(ObjectName)) == set(OBJECTS_CONFIG), "ObjectName と OBJECTS_CONFIG のキーが一致していません"
