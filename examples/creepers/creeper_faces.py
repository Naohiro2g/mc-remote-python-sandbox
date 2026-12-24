"""クリーパーの表情データ（左目・右目・鼻・口の 4 パーツ構成）。

座標規約:
- 顔面のローカル座標 (u, v) は 0..7（正面から向かって左→右が u、下→上が v）
- left_eye は本人の左目（向かって右、u = 4..7）
- right_eye は本人の右目（向かって左、u = 0..3）
"""

import random
from dataclasses import dataclass
from typing import Literal, get_args

Rect = tuple[int, int, int, int]

EyeStyle = Literal[
    "open",
    "closed",
    "wide",
    "tall",
    "big",
    "left",
    "right",
    "up",
    "up_high",
    "up_left",
    "dot_outer",
    "dot_inner",
    "dot_low",
    "brow_left",
    "brow_right",
]
NoseStyle = Literal["normal", "small", "none"]
MouthStyle = Literal[
    "normal",
    "open",
    "smile",
    "smirk",
    "grin",
    "smirk_short",
    "shocked",
    "flat",
    "flat_left",
    "flat_wide",
]
FaceId = Literal[
    "normal",
    "surprised",
    "smile",
    "wink",
    "big_right_eye",
    "sleepy",
    "look_up_left",
    "wide_eyes",
    "look_left",
    "angry_left",
    "tall_eyes",
    "wink_grin",
    "look_left_surprised",
    "cool_smirk",
    "look_right",
    "shocked",
    "sly_grin",
    "wide_surprised",
    "look_up",
    "tiny_eyes",
    "blank",
    "smug",
    "cool",
    "look_way_up",
    "angry_right",
    "tiny_low",
    "flat",
    "serious",
]

# 本人の右目 = 向かって左 (u = 0..3)
RIGHT_EYES: dict[EyeStyle, list[Rect]] = {
    "open": [(1, 4, 2, 5)],
    "closed": [(1, 4, 2, 4)],
    "wide": [(0, 4, 2, 5)],
    "tall": [(1, 4, 2, 6)],
    "big": [(1, 4, 3, 6)],
    "left": [(0, 4, 1, 5)],
    "right": [(2, 4, 3, 5)],
    "up": [(1, 5, 2, 6)],
    "up_high": [(1, 6, 2, 7)],
    "up_left": [(0, 5, 1, 6)],
    "dot_outer": [(1, 5, 1, 5)],
    "dot_inner": [(2, 5, 2, 5)],
    "dot_low": [(2, 4, 2, 4)],
    "brow_left": [(0, 5, 2, 5), (0, 4, 1, 4)],
    "brow_right": [(0, 5, 2, 5), (1, 4, 2, 4)],
}

# 本人の左目 = 向かって右 (u = 4..7)
LEFT_EYES: dict[EyeStyle, list[Rect]] = {
    "open": [(5, 4, 6, 5)],
    "closed": [(5, 4, 6, 4)],
    "wide": [(5, 4, 7, 5)],
    "tall": [(5, 4, 6, 6)],
    "big": [(4, 4, 6, 6)],
    "left": [(4, 4, 5, 5)],
    "right": [(6, 4, 7, 5)],
    "up": [(5, 5, 6, 6)],
    "up_high": [(5, 6, 6, 7)],
    "up_left": [(4, 5, 5, 6)],
    "dot_outer": [(6, 5, 6, 5)],
    "dot_inner": [(5, 5, 5, 5)],
    "dot_low": [(5, 4, 5, 4)],
    "brow_left": [(4, 5, 6, 5), (4, 4, 5, 4)],
    "brow_right": [(4, 5, 6, 5), (5, 4, 6, 4)],
}

NOSES: dict[NoseStyle, list[Rect]] = {
    "normal": [(3, 2, 4, 3)],
    "small": [(3, 3, 4, 3)],
    "none": [],
}

MOUTHS: dict[MouthStyle, list[Rect]] = {
    "normal": [(2, 0, 2, 2), (5, 0, 5, 2), (3, 1, 4, 1)],
    "open": [(2, 0, 2, 2), (5, 0, 5, 2), (3, 0, 4, 0)],
    "smile": [(1, 0, 1, 2), (6, 0, 6, 2), (2, 0, 5, 0)],
    "smirk": [(1, 0, 6, 0), (6, 1, 6, 1)],
    "grin": [(1, 0, 6, 0), (6, 1, 6, 2)],
    "smirk_short": [(2, 0, 6, 0), (6, 1, 6, 1)],
    "shocked": [(2, 0, 2, 2), (5, 0, 5, 2)],
    "flat": [(2, 0, 5, 0)],
    "flat_left": [(1, 0, 5, 0)],
    "flat_wide": [(1, 0, 6, 0)],
}


@dataclass(frozen=True)
class Face:
    """左目・右目・鼻・口の 4 パーツからなるクリーパーの表情。"""

    left_eye: EyeStyle = "open"
    right_eye: EyeStyle = "open"
    nose: NoseStyle = "normal"
    mouth: MouthStyle = "normal"

    def __post_init__(self) -> None:
        if self.left_eye not in LEFT_EYES:
            raise ValueError(f"Unknown left_eye: {self.left_eye!r}")
        if self.right_eye not in RIGHT_EYES:
            raise ValueError(f"Unknown right_eye: {self.right_eye!r}")
        if self.nose not in NOSES:
            raise ValueError(f"Unknown nose: {self.nose!r}")
        if self.mouth not in MOUTHS:
            raise ValueError(f"Unknown mouth: {self.mouth!r}")

    def rects(self) -> list[Rect]:
        return [
            *LEFT_EYES[self.left_eye],
            *RIGHT_EYES[self.right_eye],
            *NOSES[self.nose],
            *MOUTHS[self.mouth],
        ]


FACES: dict[FaceId, Face] = {
    "normal": Face(),
    "surprised": Face(mouth="open"),
    "smile": Face(mouth="smile"),
    "wink": Face(left_eye="closed", mouth="smirk"),
    "big_right_eye": Face(right_eye="big", mouth="flat_left"),
    "sleepy": Face(left_eye="closed", right_eye="closed", mouth="flat_wide"),
    "look_up_left": Face(left_eye="up_left", right_eye="up_left", mouth="flat"),
    "wide_eyes": Face(left_eye="wide", right_eye="wide"),
    "look_left": Face(left_eye="left", right_eye="left"),
    "angry_left": Face(left_eye="brow_left", right_eye="brow_left", mouth="open"),
    "tall_eyes": Face(left_eye="tall", right_eye="tall", mouth="flat"),
    "wink_grin": Face(left_eye="closed", mouth="grin"),
    "look_left_surprised": Face(left_eye="left", right_eye="left", mouth="open"),
    "cool_smirk": Face(left_eye="wide", right_eye="wide", mouth="smirk_short"),
    "look_right": Face(left_eye="right", right_eye="right"),
    "shocked": Face(mouth="shocked"),
    "sly_grin": Face(right_eye="tall", mouth="grin"),
    "wide_surprised": Face(left_eye="wide", right_eye="wide", mouth="open"),
    "look_up": Face(left_eye="up", right_eye="up"),
    "tiny_eyes": Face(left_eye="dot_outer", right_eye="dot_outer"),
    "blank": Face(left_eye="dot_inner", right_eye="dot_inner", mouth="flat"),
    "smug": Face(left_eye="closed", right_eye="closed", mouth="smirk"),
    "cool": Face(left_eye="wide", right_eye="wide", mouth="flat_wide"),
    "look_way_up": Face(left_eye="up_high", right_eye="up_high"),
    "angry_right": Face(left_eye="brow_right", right_eye="brow_right", mouth="open"),
    "tiny_low": Face(left_eye="dot_low", right_eye="dot_low", mouth="flat"),
    "flat": Face(mouth="flat_wide"),
    "serious": Face(left_eye="wide", right_eye="wide", mouth="flat"),
}


def resolve_face(face: Face | FaceId) -> Face:
    if isinstance(face, Face):
        return face
    if face in FACES:
        return FACES[face]
    raise ValueError(f"Unknown face: {face!r}")


def random_face_id() -> FaceId:
    """定義済みのプリセット表情 ID からランダムに 1 つ返す。"""
    return random.choice(tuple(FACES))


assert set(get_args(EyeStyle)) == set(LEFT_EYES) == set(RIGHT_EYES)
assert set(get_args(NoseStyle)) == set(NOSES)
assert set(get_args(MouthStyle)) == set(MOUTHS)
assert set(get_args(FaceId)) == set(FACES)
