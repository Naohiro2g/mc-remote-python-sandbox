# Digital date-clock display in the Minecraft world
# YYYY-MM-DD / HH:MM:SS

import datetime
import time

from mc_constants import block, dimension, world_info
from mc_remote import Minecraft
from mc_remote.minecraft import BuildMode

ow = world_info.OVERWORLD

try:
    from .double_buffer_display import BufferDisplay
except ImportError:
    from double_buffer_display import BufferDisplay


def run_digital_clock(
    mc: Minecraft, X0, Y0, Z0, *,
    duration: float | None = None,
) -> None:

    num_date = len(datetime.datetime.now().strftime("%Y-%m-%d"))
    display1 = BufferDisplay(
        mc,
        anchor_position=(X0, Y0, Z0),
        block_frame=block.GOLD_BLOCK,
        num_of_letters=num_date,
    )

    num_time = len(time.strftime("%H:%M:%S"))
    display2 = BufferDisplay(
        mc,
        anchor_position=(X0 + 6, Y0 - 12, Z0),
        block_frame=block.IRON_BLOCK,
        num_of_letters=num_time,
    )

    display1.update(datetime.datetime.now().strftime("%Y-%m-%d"), block_letters=block.IRON_BLOCK)

    deadline = None if duration is None else time.monotonic() + duration
    while True:
        display2.update(time.strftime("%H:%M:%S"), block_letters=block.SEA_LANTERN)
        if deadline is not None and time.monotonic() >= deadline:
            break
        time.sleep(0.1)


def main() -> None:
    import param_mc_remote as param

    X0 = -50
    Z0 = -50
    Y0 = ow.Y_SEA + 40

    origin = param.BUILD_ORIGIN
    with Minecraft.create(address=param.ADRS_MCR, port=param.PORT_MCR) as mc:
        mc.setDimension(dimension.OVERWORLD)
        mc.setBuildOrigin(origin.x, origin.y, origin.z)
        mc.setBuildMode(mode=BuildMode.FAST)
        # run_digital_clock(mc, X0=X0, Y0=Y0, Z0=Z0, duration=120)  # works for only 120 seconds
        run_digital_clock(mc, X0=X0, Y0=Y0, Z0=Z0)


if __name__ == "__main__":
    main()
