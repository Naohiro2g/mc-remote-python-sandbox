import param_mc_remote as param

from mc_remote import Minecraft


def run_hello(mc: Minecraft) -> None:
    mc.postToChat("Hello, Minecraft from Python!")
    mc.setBlock(5, 62 + 5, 5, "sea_lantern")


if __name__ == "__main__":
    origin = param.BUILD_ORIGIN
    with Minecraft.create(address=param.ADRS_MCR, port=param.PORT_MCR) as mc:
        mc.setBuildOrigin(origin.x, origin.y, origin.z)
        run_hello(mc)
