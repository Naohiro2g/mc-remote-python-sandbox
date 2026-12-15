import param_mc_remote as param
from mc_remote import Minecraft
from mc_remote.mc_constants import block, world_info
from mc_remote.minecraft import BuildMode

ow = world_info.OVERWORLD


def build_pyramid(mc: Minecraft, x0=0, y0=ow.Y_SEA, z0=0, height=11, block_id=block.GOLD_BLOCK):
    for level in range(height):
        half = height - level - 1
        mc.setBlocks(
            x0 - half, y0 + level, z0 - half,
            x0 + half, y0 + level, z0 + half,
            block_id
        )


if __name__ == "__main__":
    origin = param.BUILD_ORIGIN
    with Minecraft.create(address=param.ADRS_MCR, port=param.PORT_MCR) as mc:
        mc.setBuildOrigin(origin.x, origin.y, origin.z)
        mc.setBuildMode(BuildMode.TRACE, trace_delay=0.5)  # 1段ずつ見えるように

        mc.setBlock(5, ow.Y_SEA + 5, 5, block.PURPLE_WOOL)
        mc.setBlocks(0, ow.Y_SEA - 2, 6, 10, ow.Y_SEA + 4, 9, block.GLASS)
        mc.setBlocks(6, ow.Y_SEA + 5, 5, 9, ow.Y_SEA + 5, -15, block.PINK_WOOL)

        mc.postToChat("ピラミッドを建てるよ")
        build_pyramid(mc, x0=0, y0=ow.Y_SEA + 1, z0=0, height=7)
        build_pyramid(mc, x0=-20, y0=ow.Y_SEA + 1, z0=-20, height=15, block_id=block.GOLD_BLOCK)
        mc.postToChat("できた！")
