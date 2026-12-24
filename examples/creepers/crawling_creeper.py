"""Pyxel ウィンドウで 1 体の Creeper を操作し、顔プレビューと状態を表示するデモ。

操作:
- W / ↑: 1 ブロック前進
- S / ↓: 1 ブロック後退
- A / ←: 左へ 90 度回転
- D / →: 右へ 90 度回転
- F: 表情をランダムに変更
- C: 体色・目色(WOOL)をランダムに変更
- 終了: ウィンドウを閉じる、またはターミナルで Ctrl-C（ESC は無効）
"""

import signal
import socket
from typing import Any

import param_mc_remote as param
import pyxel
from creeper import Creeper, random_wool
from creeper_faces import FACES, Face, random_face_id
from mc_constants import block, world_info
from mc_remote import Minecraft
from mc_remote.block_value import BlockId
from mc_remote.minecraft import BuildMode

BlockLike = BlockId[Any] | str

WIN_W, WIN_H = 260, 150
PREVIEW_X, PREVIEW_Y = 12, 20
PREVIEW_CELL = 13  # 8 * 13 = 104px

# mini_sandbox/blocks.py と揃えた 24bit 表示色
_BLOCK_RGB: dict[BlockLike, int] = {
    block.WHITE_WOOL: 0xE9ECEC,
    block.ORANGE_WOOL: 0xF07613,
    block.MAGENTA_WOOL: 0xBD44B3,
    block.LIGHT_BLUE_WOOL: 0x3AAFD9,
    block.YELLOW_WOOL: 0xF8C627,
    block.LIME_WOOL: 0x70B919,
    block.PINK_WOOL: 0xED8DAC,
    block.GRAY_WOOL: 0x3E4447,
    block.LIGHT_GRAY_WOOL: 0x8E8E86,
    block.CYAN_WOOL: 0x158991,
    block.PURPLE_WOOL: 0x792AAC,
    block.BLUE_WOOL: 0x35399D,
    block.BROWN_WOOL: 0x724728,
    block.GREEN_WOOL: 0x546D1B,
    block.RED_WOOL: 0xA12722,
    block.BLACK_WOOL: 0x141519,
    block.GOLD_BLOCK: 0xF5D33A,
}

_FACING_ARROW = {
    "north": "^",
    "east": ">",
    "south": "v",
    "west": "<",
}


def _install_block_palette(pyxel_mod) -> dict[BlockLike, int]:
    """Pyxel 標準 16 色 (0..15) を残し、16 番以降にブロック色を追加して対応表を返す。"""
    base = list(pyxel_mod.colors)
    mapping: dict[BlockLike, int] = {}
    extended = list(base)
    for bid, rgb in _BLOCK_RGB.items():
        mapping[bid] = len(extended)
        extended.append(rgb)
    pyxel_mod.colors.from_list(extended)
    return mapping


def _short_block_name(block_id: BlockLike) -> str:
    """'minecraft:green_wool' のような ID から短い表示名を取り出す。"""
    return str(block_id).removeprefix("minecraft:")


def _face_preview_rects(
    face: Face, x0: int, y0: int, cell: int
) -> list[tuple[int, int, int, int]]:
    """Face の矩形群を Pyxel 描画用の (rx, ry, rw, rh) リストへ変換する。"""
    result: list[tuple[int, int, int, int]] = []
    for u1, v1, u2, v2 in face.rects():
        u_lo, u_hi = min(u1, u2), max(u1, u2)
        v_lo, v_hi = min(v1, v2), max(v1, v2)
        rx = x0 + u_lo * cell
        ry = y0 + (7 - v_hi) * cell
        rw = (u_hi - u_lo + 1) * cell
        rh = (v_hi - v_lo + 1) * cell
        result.append((rx, ry, rw, rh))
    return result


class CrawlingCreeperApp:
    """Pyxel ウィンドウから Creeper を操作するコントローラーアプリ。"""

    def __init__(self, mc: Minecraft, creeper: Creeper) -> None:
        self.mc = mc
        self.creeper = creeper
        self.face_name = next(
            (fid for fid, fobj in FACES.items() if fobj == creeper.face), "custom"
        )
        self.palette: dict[BlockLike, int] = {}

    def _color_index(self, block_id: BlockLike) -> int:
        return self.palette.get(block_id, pyxel.COLOR_GREEN)

    def run(self) -> None:
        pyxel.init(
            WIN_W,
            WIN_H,
            title="Crawling Creeper",
            fps=30,
            quit_key=pyxel.KEY_NONE,
            display_scale=2,
        )
        signal.signal(signal.SIGINT, signal.SIG_DFL)  # 背面ウィンドウ時でも Ctrl-C で即終了
        self.palette = _install_block_palette(pyxel)
        pyxel.run(self.update, self.draw)

    def update(self) -> None:
        changed = False
        if pyxel.btnp(pyxel.KEY_W, hold=6, repeat=2) or pyxel.btnp(pyxel.KEY_UP, hold=6, repeat=2):
            self.creeper.move_forward(1)
            changed = True
        elif pyxel.btnp(pyxel.KEY_S, hold=6, repeat=2) or pyxel.btnp(pyxel.KEY_DOWN, hold=6, repeat=2):
            self.creeper.move_backward(1)
            changed = True
        elif pyxel.btnp(pyxel.KEY_A, hold=10, repeat=6) or pyxel.btnp(pyxel.KEY_LEFT, hold=10, repeat=6):
            self.creeper.turn_left()
            changed = True
        elif pyxel.btnp(pyxel.KEY_D, hold=10, repeat=6) or pyxel.btnp(pyxel.KEY_RIGHT, hold=10, repeat=6):
            self.creeper.turn_right()
            changed = True
        elif pyxel.btnp(pyxel.KEY_F):
            face_id = random_face_id()
            self.creeper.change_face(face_id)
            self.face_name = face_id
            changed = True
        elif pyxel.btnp(pyxel.KEY_C):
            new_body = random_wool(exclude=self.creeper.block_id)
            new_eye = random_wool(exclude=new_body)
            self.creeper.change_color(new_body, new_eye)
            changed = True

        if changed:
            self.mc.flush()

    def draw(self) -> None:
        c = self.creeper
        pyxel.cls(1)

        # ヘッダー帯
        pyxel.rect(0, 0, WIN_W, 12, 0)
        pyxel.text(6, 3, "Crawling Creeper Controller", 7)

        # 左側: 顔プレビュー (8x8 * PREVIEW_CELL)
        size = PREVIEW_CELL * 8
        body_col = self._color_index(c.block_id)
        eye_col = self._color_index(c.block_eye_id)
        pyxel.rectb(PREVIEW_X - 1, PREVIEW_Y - 1, size + 2, size + 2, 7)
        pyxel.rect(PREVIEW_X, PREVIEW_Y, size, size, body_col)
        for rx, ry, rw, rh in _face_preview_rects(c.face, PREVIEW_X, PREVIEW_Y, PREVIEW_CELL):
            pyxel.rect(rx, ry, rw, rh, eye_col)

        # 右側: プロパティ表示
        tx = PREVIEW_X + size + 12
        arrow = _FACING_ARROW.get(c.facing, "?")
        pyxel.text(tx, 20, f"POS    : ({c.x}, {c.y}, {c.z})", 7)
        pyxel.text(tx, 31, f"FACING : {c.facing} {arrow}", 7)
        pyxel.text(tx, 43, f"FACE   : {self.face_name}", 11)
        pyxel.text(tx, 54, f"  L-EYE: {c.face.left_eye}", 6)
        pyxel.text(tx, 63, f"  R-EYE: {c.face.right_eye}", 6)
        pyxel.text(tx, 72, f"  NOSE : {c.face.nose}", 6)
        pyxel.text(tx, 81, f"  MOUTH: {c.face.mouth}", 6)

        pyxel.text(tx, 95, "BODY:", 7)
        pyxel.rect(tx + 24, 95, 8, 6, body_col)
        pyxel.rectb(tx + 24, 95, 8, 6, 7)
        pyxel.text(tx + 35, 95, _short_block_name(c.block_id), 7)

        pyxel.text(tx, 106, "EYE :", 7)
        pyxel.rect(tx + 24, 106, 8, 6, eye_col)
        pyxel.rectb(tx + 24, 106, 8, 6, 7)
        pyxel.text(tx + 35, 106, _short_block_name(c.block_eye_id), 7)

        # フッター帯
        pyxel.rect(0, WIN_H - 18, WIN_W, 18, 0)
        hint = "W/S:Move  A/D:Turn  F:Face  C:Color"
        hx = (WIN_W - len(hint) * pyxel.FONT_WIDTH) // 2
        pyxel.text(hx, WIN_H - 12, hint, 10)


def main() -> None:
    ow = world_info.OVERWORLD
    origin = param.BUILD_ORIGIN

    mc = Minecraft.create(address=param.ADRS_MCR, port=param.PORT_MCR)
    # Nagle + Delayed ACK の約 40ms 遅延を防ぎ、描画飛び出しを抑える
    sock = getattr(mc.conn, "socket", None)
    if sock is not None:
        sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
    mc.setBuildMode(mode=BuildMode.FAST)
    mc.setBuildOrigin(origin.x, origin.y, origin.z)
    mc.postToChat("Crawling Creeper (Pyxel)!")

    creeper = Creeper(mc, x=0, y=ow.Y_GROUND, z=0, block_id=block.GREEN_WOOL)
    creeper.draw()
    mc.flush()

    app = CrawlingCreeperApp(mc, creeper)
    app.run()


if __name__ == "__main__":
    main()
