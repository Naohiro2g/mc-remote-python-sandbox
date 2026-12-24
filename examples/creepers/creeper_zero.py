"""シンプルなクリーパー描画サンプル（クラス不使用・関数とデータのみ）。

Scratch / Rust と並列で学ぶための最小構成:
- 表情 face_id は 5 種: "normal", "smile", "grin", "wink", "wow"
- 向き facing は 4 方向: "north", "east", "south", "west"
- 表情データは顔デザイン座標 (u, v) の 4 数値 (u1, v1, u2, v2) の可変長リスト
  - u: 0..7（顔を正面から見て 左 -> 右）
  - v: 0..7（下 -> 上）
"""

from typing import Literal

from mc_constants import block, world_info
from mc_remote import Minecraft
from mc_remote.minecraft import BuildMode

ow = world_info.OVERWORLD

FaceId = Literal["normal", "smile", "grin", "wink", "wow"]
Facing = Literal["north", "east", "south", "west"]
Rect = tuple[int, int, int, int]

# 表情ごとの顔パーツ一覧（パーツ数は固定ではない）
FACES: dict[FaceId, list[Rect]] = {
    "normal": [
        (1, 4, 2, 5),  # 右目（向かって左）
        (5, 4, 6, 5),  # 左目（向かって右）
        (3, 1, 4, 3),  # 鼻・口の中央
        (2, 0, 2, 2),  # 口の左端
        (5, 0, 5, 2),  # 口の右端
    ],
    "smile": [
        (1, 4, 2, 5),
        (5, 4, 6, 5),
        (3, 2, 4, 3),
        (1, 0, 1, 2),
        (6, 0, 6, 2),
        (2, 0, 5, 0),
    ],
    "grin": [
        (1, 4, 2, 5),
        (5, 4, 6, 5),
        (3, 2, 4, 3),
        (1, 0, 6, 0),
        (6, 1, 6, 2),
    ],
    "wink": [
        (1, 4, 2, 5),
        (5, 4, 6, 4),  # 本人の左目（向かって右）を閉じる
        (3, 2, 4, 3),
        (1, 0, 6, 0),
        (6, 1, 6, 1),
    ],
    "wow": [
        (1, 4, 2, 5),
        (5, 4, 6, 5),
        (3, 2, 4, 3),
        (2, 0, 2, 2),
        (5, 0, 5, 2),
        (3, 0, 4, 0),
    ],
}


def face_to_world(
    x: int, y: int, z: int, u: int, v: int, facing: Facing
) -> tuple[int, int, int]:
    """顔デザイン座標 (u, v) を向き facing に応じたワールド座標へ変換する。"""
    if facing == "north":  # -Z 向き
        return x - u, y + v, z
    if facing == "south":  # +Z 向き
        return x - 7 + u, y + v, z + 7
    if facing == "east":  # +X 向き
        return x, y + v, z + 7 - u
    if facing == "west":  # -X 向き
        return x - 7, y + v, z + u
    raise ValueError(f"Unknown facing: {facing!r}")


def draw_creeper(
    mc,
    x: int = 0,
    y: int = ow.Y_GROUND,
    z: int = 0,
    block_id=block.GREEN_WOOL,
    block_eye_id=block.BLACK_WOOL,
    face_id: FaceId = "normal",
    facing: Facing = "north",
) -> None:
    """8x8x8 のクリーパーを (x..x-7, y..y+7, z..z+7) に描画する。"""
    if face_id not in FACES:
        raise ValueError(f"Unknown face_id: {face_id!r}")
    if facing not in ("north", "east", "south", "west"):
        raise ValueError(f"Unknown facing: {facing!r}")

    mc.setBlocks(x, y, z, x - 7, y + 7, z + 7, block_id)
    for u1, v1, u2, v2 in FACES[face_id]:
        x1, y1, z1 = face_to_world(x, y, z, u1, v1, facing)
        x2, y2, z2 = face_to_world(x, y, z, u2, v2, facing)
        mc.setBlocks(x1, y1, z1, x2, y2, z2, block_eye_id)


def clear_creeper(mc, x: int = 0, y: int = 63, z: int = 0) -> None:
    """8x8x8 の範囲を空気で消去する。"""
    mc.setBlocks(x, y, z, x - 7, y + 7, z + 7, block.AIR)


if __name__ == "__main__":
    import param_mc_remote as param

    ow = world_info.OVERWORLD
    origin = param.BUILD_ORIGIN
    face_ids: tuple[FaceId, ...] = ("normal", "smile", "grin", "wink", "wow")
    facings: tuple[Facing, ...] = ("north", "east", "south", "west")

    with Minecraft.create(address=param.ADRS_MCR, port=param.PORT_MCR) as mc:
        mc.setBuildMode(mode=BuildMode.FAST)
        mc.setBuildOrigin(origin.x, origin.y, origin.z)
        mc.postToChat("creeper_zero.py")

        mc.setBlocks(-30, ow.Y_GROUND, -20, 30, ow.Y_GROUND + 10, 12, block.AIR)

        # 5 種類の表情を横一列に並べる
        for i, fid in enumerate(face_ids):
            draw_creeper(mc, x=(i - 2) * 10, y=ow.Y_GROUND, z=0, face_id=fid, facing="south")

        # 4 方向の向きを縦一列に並べる
        for i, dir_name in enumerate(facings):
            draw_creeper(
                mc,
                x=0,
                y=ow.Y_GROUND + i * 10,
                z=-16,
                block_id=block.YELLOW_WOOL,
                face_id="normal",
                facing=dir_name,
            )

        mc.flush()
