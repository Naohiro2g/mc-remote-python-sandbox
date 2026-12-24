"""描画：世界データを Pyxel Cube で窓に出す。

空気（か半透明のブロック）に面した面だけを、8×8×8 の区切りごと・色ごとに1つの Primitive にまとめる。
変わった区切りだけを作り直す。座標は Minecraft と同じ右手系で y が上なので、符号を変えずに写す。
既定の向きは北向き（カメラは南に立ち、-Z を見る）。
"""

import math
import os
import signal
import time

import pyxel
from pyxel.cube import Camera, Mat4, Node, Primitive, Shading, Vec3

from . import blocks
from .world import CENTER_X, CENTER_Z, CHUNK, CHUNKS, X_MIN, Y_MIN, Y_SEA, Z_MIN

# ワールドサイズ N x N x N の立方体の中で、Minecraft の座標 (X_MIN..X_MIN+N-1, Y_MIN..Y_MIN+N-1, Z_MIN..Z_MIN+N-1) を描画する。
N = 100  # world.py側も変えること。
# 法線と、外から見て反時計回りの4頂点
FACES = (
    ((1, 0, 0), ((1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)), 1),
    ((-1, 0, 0), ((0, 0, 1), (0, 1, 1), (0, 1, 0), (0, 0, 0)), 1),
    ((0, 1, 0), ((0, 1, 1), (1, 1, 1), (1, 1, 0), (0, 1, 0)), 0),
    ((0, -1, 0), ((0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1)), 2),
    ((0, 0, 1), ((1, 0, 1), (1, 1, 1), (0, 1, 1), (0, 0, 1)), 1),
    ((0, 0, -1), ((0, 0, 0), (0, 1, 0), (1, 1, 0), (1, 0, 0)), 1),
)
NN = N * N
FACE_TABLE = tuple(
    (nx, ny, nz, nx * NN + ny * N + nz, quad, (nx, ny, nz) * 2, slot)
    for (nx, ny, nz), quad, slot in FACES
)
# 窓の中の番号 → 描画の座標（原点 (200, 62, 200) を 0 に）
OX, OY, OZ = X_MIN - CENTER_X, Y_MIN - Y_SEA, Z_MIN - CENTER_Z
# FACING = ("N", "W", "S", "E")
FACING = ("N ", "NW", "W ", "SW", "S ", "SE", "E ", "NE")


class WorldView(Node):
    def __init__(self, world, face_colors, spin=0.0):
        super().__init__()
        self.spin = spin  # 展示用：毎フレーム回す角度
        self.world = world
        self.face_colors = face_colors
        self.chunks = {}  # key -> [(col, alpha, Primitive)]
        self.seen = [0] * CHUNKS ** 3  # 作り直したときの区切りの版
        self.shading = Shading(pyxel.colors)
        self.shading.direction = Vec3(0.45, -1.0, -0.3)
        self.camera = Camera()
        self.camera.clear_color = 12
        self.reset_view(yaw=15.0)
        # variant 番号 → (block_id, alpha or None)
        self.info = [(bid, blocks.TRANSPARENT.get(bid)) for bid, _ in blocks.VARIANTS]
        self.opaque = [bid != "minecraft:air" and blocks.TRANSPARENT.get(bid) is None for bid, _ in blocks.VARIANTS]
        self.v_meta = [(bid, alpha, face_colors.get(bid, (0, 0, 0))) for bid, alpha in self.info]
        self.yaw, self.pitch, self.dist = 0.0, 0.0, 0.0  # reset_view で上書き
        self._mx, self._my = None, None
        self.reset_view(yaw=15.0)

    def reset_view(self, yaw=0.0):  # R:リセットビュー
        self.yaw, self.pitch, self.dist = yaw, 30.0, (N * 1.25)

    @property
    def facing(self):
        return FACING[int(((self.yaw % 360) + 0) // 45) % 8]

    # --- 作り直し -----------------------------------------------------------
    def rebuild_changed(self, budget_ms=30):
        """版の変わった区切りだけ作り直す。読む途中で書かれても、版がまた上がるので次の回で追いつく。"""
        start = time.perf_counter()
        versions = self.world.versions
        pending = {}
        for key in range(CHUNKS ** 3):
            v = versions[key]
            if v == self.seen[key]:
                continue
            self.seen[key] = v  # 先に版を読んでから作る
            groups = self._build_chunk(key)
            pending[key] = [
                (col, alpha, Primitive(Primitive.MODE_TRIANGLES, p, i, n))
                for (col, alpha), (p, i, n) in groups.items()
            ]
            if (time.perf_counter() - start) * 1000 > budget_ms:
                break
        if pending:
            self.chunks.update(pending)

    def _build_chunk(self, key):
        cells = self.world.cells
        opaque = self.opaque
        info = self.info
        v_meta = self.v_meta
        groups = {}
        cx, cy, cz = key // (CHUNKS * CHUNKS), key // CHUNKS % CHUNKS, key % CHUNKS
        x0, x1 = cx * CHUNK, min((cx + 1) * CHUNK, N)
        y0, y1 = cy * CHUNK, min((cy + 1) * CHUNK, N)
        z0, z1 = cz * CHUNK, min((cz + 1) * CHUNK, N)
        air = blocks.AIR
        last = N - 1
        for lx in range(x0, x1):
            px = lx + OX
            base_x = lx * NN
            has_px = lx < last
            has_nx = lx > 0
            for ly in range(y0, y1):
                py = ly + OY
                base_xy = base_x + ly * N
                has_py = ly < last
                has_ny = ly > 0
                for lz in range(z0, z1):
                    idx = base_xy + lz
                    v = cells[idx]
                    if v == air:
                        continue
                    # 6 方向がすべて範囲内かつ不透明なら完全に埋もれているのでスキップ
                    if (has_px and has_nx and has_py and has_ny and 0 < lz < last
                            and opaque[cells[idx + NN]] and opaque[cells[idx - NN]]
                            and opaque[cells[idx + N]] and opaque[cells[idx - N]]
                            and opaque[cells[idx + 1]] and opaque[cells[idx - 1]]):
                        continue
                    pz = lz + OZ
                    bid, alpha, vcols = v_meta[v]
                    for nx, ny, nz, off, quad, norm2, slot in FACE_TABLE:
                        if not ((nx > 0 and not has_px) or (nx < 0 and not has_nx)
                                or (ny > 0 and not has_py) or (ny < 0 and not has_ny)
                                or (nz > 0 and lz == last) or (nz < 0 and lz == 0)):
                            nv = cells[idx + off]
                            if nv != air and (opaque[nv] or info[nv][0] == bid):
                                continue  # 隣が不透明か、同じ半透明のブロック
                        col = vcols[slot]
                        g = groups.get((col, alpha))
                        if g is None:
                            g = ([], [], [])
                            groups[(col, alpha)] = g
                        p, i, nn = g
                        base = len(p) // 3
                        q0, q1, q2, q3 = quad
                        p.extend((
                            px + q0[0], py + q0[1], pz + q0[2],
                            px + q1[0], py + q1[1], pz + q1[2],
                            px + q2[0], py + q2[1], pz + q2[2],
                            px + q3[0], py + q3[1], pz + q3[2],
                        ))
                        i.extend((base, base + 1, base + 2, base, base + 2, base + 3))
                        nn.extend(norm2)  # 法線は三角形ごと
        return groups

    # --- 毎フレーム ----------------------------------------------------------
    def on_update(self):
        self.yaw += self.spin
        if pyxel.btnp(pyxel.KEY_F):
            if pyxel.width == 200:
                pyxel.resize(400, 400)
            elif pyxel.width == 400:
                pyxel.resize(800, 800)
            elif pyxel.width == 800:
                pyxel.resize(200, 200)
        if pyxel.btn(pyxel.KEY_LEFT):
            self.yaw -= 1.0
        if pyxel.btn(pyxel.KEY_RIGHT):
            self.yaw += 1.0
        if pyxel.btn(pyxel.KEY_UP):
            self.pitch = min(88.0, self.pitch + 0.5)
        if pyxel.btn(pyxel.KEY_DOWN):
            self.pitch = max(-5.0, self.pitch - 0.5)
        if pyxel.btn(pyxel.MOUSE_BUTTON_LEFT) and self._mx is not None and self._my is not None:
            self.yaw -= pyxel.mouse_x - self._mx
            self.pitch = max(-5.0, min(88.0, self.pitch + (pyxel.mouse_y - self._my)))
        self._mx, self._my = pyxel.mouse_x, pyxel.mouse_y
        self.dist = max(10.0, min(240.0, self.dist - pyxel.mouse_wheel * 4
                                  - (pyxel.btn(pyxel.KEY_Z) - pyxel.btn(pyxel.KEY_X)) * 0.5))
        for k, yaw in ((pyxel.KEY_R, 0), (pyxel.KEY_1, 0), (pyxel.KEY_2, 270), (pyxel.KEY_3, 180), (pyxel.KEY_4, 90)):
            if pyxel.btnp(k):
                self.reset_view(yaw)
        self.rebuild_changed()
        y, p = math.radians(self.yaw), math.radians(self.pitch)
        virtual_origin_y = 10
        target = Vec3(0.0, virtual_origin_y, 0.0)
        eye = Vec3(math.sin(y) * math.cos(p) * self.dist,
                   -1.0 + math.sin(p) * self.dist,
                   math.cos(y) * math.cos(p) * self.dist)
        assert self.camera is not None
        self.camera.transform = Mat4.look_at(eye, target)

    def on_draw(self):
        later = []
        for parts in self.chunks.values():
            for col, alpha, prim in parts:
                if alpha is None:
                    self.prim(Mat4.IDENTITY, prim, col)
                else:
                    later.append((col, alpha, prim))
        for col, alpha, prim in later:  # 半透明は後でディザ
            self.dither(alpha)
            self.prim(Mat4.IDENTITY, prim, col)
        self.dither(1.0)


def _find_font(size=10):
    bundled = os.path.join(os.path.dirname(__file__), "..", "assets", "fonts", "PixelMplus10-Regular.ttf")
    bundled = os.path.abspath(bundled)
    if os.path.exists(bundled):
        return pyxel.Font(bundled, size)
    path = os.path.join(os.path.dirname(pyxel.__file__), "examples", "assets", "umplus_j10r.bdf")
    return pyxel.Font(path) if os.path.exists(path) else None


def _find_font2(size=12):
    bundled = os.path.join(os.path.dirname(__file__), "..", "assets", "fonts", "PixelMplus12-Regular.ttf")
    bundled = os.path.abspath(bundled)
    if os.path.exists(bundled):
        return pyxel.Font(bundled, size)
    path = os.path.join(os.path.dirname(pyxel.__file__), "examples", "assets", "umplus_j12r.bdf")
    return pyxel.Font(path) if os.path.exists(path) else None


class App:
    def __init__(self, world, address, chat_conn, spin=0.0, frame_capture=0.0):
        pyxel.init(
            800,
            800,
            title="mc-remote Python Sandbox",
            fps=30,
            quit_key=pyxel.KEY_NONE,  # escキーで終了しないようにする
            display_scale=1,
            capture_scale=1,
        )
        signal.signal(signal.SIGINT, signal.SIG_DFL)  # 背面ウィンドウ時でも Ctrl-C でフレーム待ちせず即終了させる
        face_colors = blocks.install_palette(pyxel)
        self.world, self.address, self.chat_conn = world, address, chat_conn
        self.chat = []
        self.view = WorldView(world, face_colors, spin)
        self.control_text = "Arrows:turn wheel/Z-X:zoom R:north F:screen size"
        self.header_fonts = {}
        self.chat_fonts = {}
        for width in (200, 400, 800):
            scale = width // 200
            if scale == 1:
                scale = 2
            header_font = _find_font(5 * scale)
            chat_font = _find_font2(6 * scale)
            self.header_fonts[width] = header_font
            self.chat_fonts[width] = chat_font
        # 文字ちょうどの大きさの画像に描き、draw() で整数倍に拡大して帯の中央に置く
        self.control_image = pyxel.Image(len(self.control_text) * pyxel.FONT_WIDTH, pyxel.FONT_HEIGHT)
        self.control_image.text(0, 1, self.control_text, pyxel.COLOR_GREEN)
        self.frames_dir = None
        self.quit_after = max(0.0, frame_capture)
        if frame_capture > 0:
            self.frames_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "FRAMES"))
            os.makedirs(self.frames_dir, exist_ok=True)
            for name in os.listdir(self.frames_dir):
                path = os.path.join(self.frames_dir, name)
                if os.path.isfile(path):
                    os.unlink(path)
        self.started = time.time()
        pyxel.mouse(True)
        pyxel.run(self.update, self.draw)

    def update(self):
        if pyxel.btnp(pyxel.KEY_ESCAPE):
            pass
        if pyxel.btnp(pyxel.KEY_Q) or (self.quit_after and time.time() - self.started > self.quit_after):
            if self.quit_after:
                print(f"frames {pyxel.frame_count} in {time.time() - self.started:.1f}s", flush=True)
            pyxel.quit()
        self.view.update()

    def draw(self):
        self.view.draw(0, 0, pyxel.width, pyxel.height)
        if self.chat_conn is not None:
            try:
                for _ in range(32):
                    if not self.chat_conn.poll():
                        break
                    self.chat = (self.chat + [self.chat_conn.recv()])[-6:]
            except (EOFError, OSError):
                self.chat_conn = None
        chat = self.chat
        # header
        scale = pyxel.width // 200
        if scale == 1:
            scale = 2
        header_height = 7 * scale
        pyxel.rect(0, 0, pyxel.width, header_height, pyxel.COLOR_BLACK)
        header = f"{self.address}   >> facing {self.view.facing} <<  [mc-remote.com] Python Sandbox / Pyxel App"
        pyxel.text(3 * scale, scale, header, pyxel.COLOR_WHITE, self.header_fonts[pyxel.width])
        # chat lines
        chat_line_height = 8 * scale
        footer_height = 7 * (pyxel.width / 200)
        if footer_height == 0:
            footer_height = 12
        y = pyxel.height - footer_height - chat_line_height * len(chat)
        for line in chat:  # ドロップシャドウの謎の微調整　変えないこと
            pyxel.text(8 + scale * 0.5, y + scale * 0.3, line, pyxel.COLOR_BLACK, self.chat_fonts[pyxel.width])
            pyxel.text(7 + scale * 0.4, y, line, pyxel.COLOR_WHITE, self.chat_fonts[pyxel.width])
            y += chat_line_height
        # controls: グレー帯を固定表示し、テキストだけ透明背景で重ねる
        pyxel.rect(0, pyxel.height - footer_height, pyxel.width, footer_height, pyxel.COLOR_GRAY)
        w, h = self.control_image.width, self.control_image.height
        s = max(1, pyxel.width // 200)
        dx = (pyxel.width - w * s) / 2  # 拡大後の左上（中央寄せ）
        dy = pyxel.height - footer_height + (footer_height - h * s) / 2
        # blt の scale はコピー元矩形の中心基準なので、拡大前の左上に換算して渡す
        pyxel.blt(
            dx + w * (s - 1) / 2,
            dy + h * (s - 1) / 2,
            self.control_image,
            0,
            0,
            w,
            h,
            colkey=pyxel.COLOR_BLACK,
            scale=s,
        )
        if self.frames_dir and pyxel.frame_count % 6 == 0:
            pyxel.screen.save(os.path.join(self.frames_dir, f"f{pyxel.frame_count:05d}.png"), 1)
