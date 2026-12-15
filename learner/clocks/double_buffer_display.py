"""Double-buffer voxel display component (`BufferDisplay`)."""

from mc_remote import Minecraft
from mc_remote.mc_constants import block, world_info

try:
    from .font_5x7 import FONT_HEIGHT, FONT_WIDTH, font_design
except ImportError:
    from font_5x7 import FONT_HEIGHT, FONT_WIDTH, font_design

# display frame
DISP_HEIGHT = FONT_HEIGHT + 4
BLOCK_FRAME = block.GOLD_BLOCK
LETTER_SPACING = 1


class BufferDisplay:
    """Double-buffer display for voxel letters in the Minecraft world."""

    def __init__(
        self,
        mc: Minecraft,
        anchor_position=(0, world_info.Y_SEA + 20, 0),
        block_frame=BLOCK_FRAME,
        num_of_letters=12,
    ):
        self.mc = mc
        self.anchor_position = anchor_position
        self.block_frame = block_frame
        self.num_of_letters = num_of_letters
        self.clear()

    def update(self, message, block_letters=block.GOLD_BLOCK):
        self.render(message, block_letters=block_letters)
        self.flip()

    def render(self, message, block_letters=block.GOLD_BLOCK):
        if message != self.last_message:
            self.last_message = message
            self.offscreen = []
            for letter in message:
                rendition = font_design[letter]
                line_offset = 0
                for line in rendition:
                    if len(self.offscreen) <= line_offset:
                        self.offscreen.append([])
                    dot_offset = 0
                    for dot in line:
                        if dot == "0":
                            self.offscreen[line_offset].append(block_letters)
                        else:
                            self.offscreen[line_offset].append(block.AIR)
                        dot_offset += 1
                    for _blank in range(dot_offset, FONT_WIDTH + LETTER_SPACING):
                        self.offscreen[line_offset].append(block.AIR)
                    line_offset += 1

    def flip(self):
        line_offset = 0
        for line in self.offscreen:
            dot_offset = 0
            for dot in line:
                if self.onscreen[line_offset][dot_offset] != dot:
                    self.onscreen[line_offset][dot_offset] = dot
                    self.mc.setBlock(
                        self.anchor_position[0] + 2 + dot_offset,
                        self.anchor_position[1] - 2 - line_offset,
                        self.anchor_position[2],
                        dot,
                    )
                dot_offset += 1
            line_offset += 1

    def clear(self):
        self.last_message = ""
        self.offscreen = []
        self.onscreen = []
        for _line in range(FONT_HEIGHT):
            self.onscreen.append(
                [block.AIR for _dot in range((FONT_WIDTH + LETTER_SPACING) * self.num_of_letters)]
            )
        x, y, z = self.anchor_position
        x1 = x + (FONT_WIDTH + LETTER_SPACING) * self.num_of_letters + 2
        y1 = y - DISP_HEIGHT + 1
        self.mc.setBlocks(x, y, z, x1, y1, z, self.block_frame)
        self.mc.setBlocks(x + 1, y - 1, z, x1 - 1, y1 + 1, z, block.AIR)

    def delete(self):
        x, y, z = self.anchor_position
        x1 = x + (FONT_WIDTH + LETTER_SPACING) * self.num_of_letters + 2
        y1 = y - DISP_HEIGHT + 1
        self.mc.setBlocks(x, y, z, x1, y1, z, block.AIR)
