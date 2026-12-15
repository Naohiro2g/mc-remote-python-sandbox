import param_mc_remote as param

from mc_remote import Minecraft
from mc_remote.mc_constants import block, dimension, world_info

ow = world_info.OVERWORLD


def run_hello2(mc: Minecraft, ground: int = ow.Y_SEA) -> None:
    mc.postToChat("Hello, Minecraft from Python!")
    mc.setBlock(5, ground + 5, 5, block.GOLD_BLOCK)
    print(mc.getBlock(5, ground + 5, 5))


if __name__ == "__main__":
    origin = param.BUILD_ORIGIN
    with Minecraft.create(address=param.ADRS_MCR, port=param.PORT_MCR) as mc:
        mc.setDimension(dimension.OVERWORLD)
        mc.setBuildOrigin(origin.x, origin.y, origin.z)
        run_hello2(mc, ow.Y_SEA)
