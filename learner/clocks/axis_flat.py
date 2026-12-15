from time import sleep

from mc_remote import Minecraft
from mc_remote.mc_constants import block, dimension, world_info
from mc_remote.minecraft import BuildMode

ow = world_info.OVERWORLD

# axis parameters
AXIS_WIDTH = 40  # x, z: -40 .. 0 .. 40
AXIS_TOP = 155
AXIS_Y_V_ORG = ow.Y_SEA + 34  # y of virtual origin
AXIS_BOTTOM = ow.Y_SEA + 1

AXIS_BLOCK_X = block.DIAMOND_BLOCK
AXIS_BLOCK_Y = block.SEA_LANTERN
AXIS_BLOCK_Z = block.GOLD_BLOCK
AXIS_BLOCK_TOP = block.DIAMOND_BLOCK


def draw_XYZ_axis(mc: Minecraft, wait: float = 0.5) -> None:
    mc.postToChat("Drawing x-axis from negative to positive region")
    for x in range(-AXIS_WIDTH, AXIS_WIDTH + 1):
        block_type = AXIS_BLOCK_X if x >= 0 else (block.AIR if x % 2 == 0 else AXIS_BLOCK_X)
        mc.setBlock(x, AXIS_Y_V_ORG, 0, block_type)
        sleep(wait)

    mc.postToChat("Drawing y-axis from bottom to top")
    for y in range(AXIS_BOTTOM, AXIS_TOP):
        block_type = AXIS_BLOCK_Y if y >= AXIS_Y_V_ORG else (block.AIR if y % 2 == 0 else AXIS_BLOCK_Y)
        mc.setBlock(0, y, 0, block_type)
        sleep(wait)
    mc.setBlock(0, AXIS_TOP, 0, AXIS_BLOCK_TOP)

    mc.postToChat("Drawing z-axis from negative to positive region")
    for z in range(-AXIS_WIDTH, AXIS_WIDTH + 1):
        block_type = AXIS_BLOCK_Z if z >= 0 else (block.AIR if z % 2 == 0 else AXIS_BLOCK_Z)
        mc.setBlock(0, AXIS_Y_V_ORG, z, block_type)
        sleep(wait)


def clear_XYZ_axis(mc: Minecraft, wait: float = 0.5) -> None:
    mc.postToChat("Clearing x-axis from negative to positive region")
    for x in range(-AXIS_WIDTH, AXIS_WIDTH + 1):
        mc.setBlock(x, AXIS_Y_V_ORG, 0, block.AIR)
        sleep(wait)

    mc.postToChat("Clearing y-axis from bottom to top")
    for y in range(AXIS_BOTTOM, AXIS_TOP + 1):
        mc.setBlock(0, y, 0, block.AIR)
        sleep(wait)

    mc.postToChat("Clearing z-axis from negative to positive region")
    for z in range(-AXIS_WIDTH, AXIS_WIDTH + 1):
        mc.setBlock(0, AXIS_Y_V_ORG, z, block.AIR)
        sleep(wait)


def reset_minecraft_world(mc: Minecraft, ground: int = ow.Y_SEA, width: int = 48) -> None:
    for y in range(ground - 5 , AXIS_TOP + 1):
        mc.setBlocks(-width, y, -width, width - 1, y, width - 1, block.AIR)
        sleep(0.1)
    mc.setBlocks(-width, ground, -width, width - 1, ground, width - 1, block.GRASS_BLOCK)
    mc.setBlocks(-width, ground - 2, -width, width - 1, ground - 1, width - 1, block.DIRT)
    mc.setBlocks(-width, ground - 5, -width, width - 1, ground - 3, width - 1, block.STONE)
    sleep(1)


def main() -> None:
    import param_mc_remote as param

    origin = param.BUILD_ORIGIN
    with Minecraft.create(address=param.ADRS_MCR, port=param.PORT_MCR) as mc:
        mc.setDimension(dimension.OVERWORLD)
        mc.setBuildOrigin(origin.x, origin.y, origin.z)
        mc.setBuildMode(BuildMode.FAST)
        mc.postToChat("axis_flat.py")

        reset_minecraft_world(mc, ground=ow.Y_SEA, width=50)
        # clear_XYZ_axis(mc, wait=0)
        draw_XYZ_axis(mc, wait=0.125)


if __name__ == "__main__":
    main()
