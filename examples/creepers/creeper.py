import random
from time import sleep
from typing import Literal

import param_mc_remote as param
from creeper_faces import FACES, Face, FaceId, random_face_id, resolve_face
from mc_constants import block, world_info
from mc_remote import Minecraft
from mc_remote.minecraft import BuildMode

ow = world_info.OVERWORLD
origin = param.BUILD_ORIGIN


WOOL_BLOCKS = (
    block.WHITE_WOOL,
    block.ORANGE_WOOL,
    block.MAGENTA_WOOL,
    block.LIGHT_BLUE_WOOL,
    block.YELLOW_WOOL,
    block.LIME_WOOL,
    block.PINK_WOOL,
    block.GRAY_WOOL,
    block.LIGHT_GRAY_WOOL,
    block.CYAN_WOOL,
    block.PURPLE_WOOL,
    block.BLUE_WOOL,
    block.BROWN_WOOL,
    block.GREEN_WOOL,
    block.RED_WOOL,
    block.BLACK_WOOL,
)


def random_wool(exclude=None):
    """全 16 色の WOOL ブロックからランダムに 1 つ返す（exclude 指定時はその色を除く）。"""
    candidates = WOOL_BLOCKS if exclude is None else [b for b in WOOL_BLOCKS if b != exclude]
    return random.choice(candidates)


Facing = Literal["north", "east", "south", "west"]
_FACINGS: tuple[Facing, ...] = ("north", "east", "south", "west")
_FORWARD_DELTA: dict[Facing, tuple[int, int]] = {
    "north": (0, -1),
    "east": (1, 0),
    "south": (0, 1),
    "west": (-1, 0),
}


def _face_pos(x: int, y: int, z: int, u: int, v: int, facing: Facing) -> tuple[int, int, int]:
    """顔面のローカル座標 (u, v) を向きに応じたワールド座標へ変換する。"""
    if facing == "north":
        return x - u, y + v, z
    if facing == "south":
        return x - 7 + u, y + v, z + 7
    if facing == "east":
        return x, y + v, z + 7 - u
    if facing == "west":
        return x - 7, y + v, z + u
    raise ValueError(f"Unknown facing: {facing!r}")


class Creeper:
    """8x8x8 のクリーパー。__init__ では描画せず、draw() で描画する。"""

    def __init__(
        self,
        mc,
        x: int = 0,
        y: int = ow.Y_GROUND,
        z: int = 0,
        block_id=block.GOLD_BLOCK,
        block_eye_id=block.BLACK_WOOL,
        face: Face | FaceId = "normal",
        facing: Facing = "north",
    ):
        if facing not in _FACINGS:
            raise ValueError(f"Unknown facing: {facing!r}")
        self.mc = mc
        self.x = x
        self.y = y
        self.z = z
        self.block_id = block_id
        self.block_eye_id = block_eye_id
        self.face = resolve_face(face)
        self.facing: Facing = facing
        self._drawn = False

    def draw(self) -> None:
        """現在位置・向き・表情で描画する。"""
        face_rects = [
            (*_face_pos(self.x, self.y, self.z, u1, v1, self.facing),
             *_face_pos(self.x, self.y, self.z, u2, v2, self.facing))
            for u1, v1, u2, v2 in self.face.rects()
        ]
        self.mc.setBlocks(self.x, self.y, self.z, self.x - 7, self.y + 7, self.z + 7, self.block_id)
        for x1, y1, z1, x2, y2, z2 in face_rects:
            self.mc.setBlocks(x1, y1, z1, x2, y2, z2, self.block_eye_id)
        self._drawn = True

    def clear(self) -> None:
        """現在位置の 8x8x8 を空気で消去する。"""
        self.mc.setBlocks(self.x, self.y, self.z, self.x - 7, self.y + 7, self.z + 7, block.AIR)
        self._drawn = False

    def move_forward(self, steps: int = 1) -> None:
        """向いている方向へ steps ブロック移動する。"""
        was_drawn = self._drawn
        if was_drawn:
            self.clear()
        dx, dz = _FORWARD_DELTA[self.facing]
        self.x += dx * steps
        self.z += dz * steps
        if was_drawn:
            self.draw()

    def move_backward(self, steps: int = 1) -> None:
        """向いている方向と逆へ steps ブロック移動する。"""
        self.move_forward(-steps)

    def turn_right(self) -> None:
        """時計回りに 90 度回転する。"""
        idx = _FACINGS.index(self.facing)
        self.facing = _FACINGS[(idx + 1) % 4]
        if self._drawn:
            self.draw()

    def turn_left(self) -> None:
        """反時計回りに 90 度回転する。"""
        idx = _FACINGS.index(self.facing)
        self.facing = _FACINGS[(idx - 1) % 4]
        if self._drawn:
            self.draw()

    def change_face(self, face: Face | FaceId) -> None:
        """表情を変更する。"""
        self.face = resolve_face(face)
        if self._drawn:
            self.draw()

    def change_color(self, block_id=None, block_eye_id=None) -> None:
        """体色・目色を変更する。（None の項目はそのまま維持、つまり省略すると維持。）"""
        if block_id is not None:
            self.block_id = block_id
        if block_eye_id is not None:
            self.block_eye_id = block_eye_id
        if self._drawn:
            self.draw()


print("creeper module loaded")

if __name__ == "__main__":
    ow = world_info.OVERWORLD
    origin = param.BUILD_ORIGIN

    with Minecraft.create(address=param.ADRS_MCR, port=param.PORT_MCR) as mc:
        mc.setBuildMode(mode=BuildMode.FAST)
        mc.setBuildOrigin(origin.x, origin.y, origin.z)

        mc.postToChat("Creepers!")

        # mc.setBlocks(-50, ow.Y_GROUND, 0, 49, ow.Y_GROUND + 20, 10, block.AIR)
        # mc.flush()

        c1 = Creeper(mc, y=ow.Y_GROUND + 10, facing="south", face=random_face_id())
        c1.draw()

        creepers = [
            Creeper(
                mc,
                x=(i - 4) * 10,
                y=ow.Y_GROUND,
                block_id=random_wool(exclude=block.BLACK_WOOL),
                face=random_face_id(),
                facing="south",
            )
            for i in range(9)
        ]

        for c in creepers:
            c.draw()
            new_body = random_wool()
            new_eye = random_wool(exclude=new_body)
            c.change_color(new_body, new_eye)
            sleep(0.125)
            # mc.flush()

        for i in range(80):
            creepers[7].move_forward(1)
            if (i + 1) % 10 == 0:
                creepers[1].change_face(random_face_id())
                creepers[3].change_color(random_wool())
                creepers[7].turn_right()
            sleep(0.05)
