#!/usr/bin/env python3
"""Install かんぺきのだいしょう in the command table and skill list."""

import hissatsu_kit as kit
from gamedata import GameData

SKILL = 83
SKILL_BOOK = 873
NAME = "かんぺきのだいしょう"
PLATES = kit.DATA / "pic2d/cmd/mbd_c"


def glyph(source, left, right, trim=()):
    ink = kit.cut_glyph(PLATES / f"mbd_c{source:08d}.png", {9, 12}, left, right)
    return {xy: 12 for xy in kit.narrow_glyph(ink, trim)}


def build_plate():
    pe = glyph(82, 9, 17, (2, 4))
    for y, row in enumerate(("###", "#.#", "###"), 2):
        for x, pixel in enumerate(row, 5):
            if pixel == "#":
                pe[x, y] = 12
    letters = [
        glyph(129, 9, 19, (2, 4, 8)), glyph(77, 18, 25, (6,)), pe,
        glyph(139, 27, 34, (2,)), glyph(78, 26, 33, (1,)),
        glyph(432, 9, 17, (2,)), glyph(432, 18, 24, (5,)),
        glyph(77, 27, 34, (3, 5)), glyph(61, 19, 25, (3,)), glyph(61, 27, 34, (2, 3)),
    ]
    gaps = [1] * (len(letters) - 1)
    assert kit.lay_out(letters, gaps, 9)[1] <= 78
    plate = PLATES / f"mbd_c{SKILL:08d}.png"
    kit.plate_png(plate, PLATES / "mbd_c00000077.png", letters, gaps)
    meson = PLATES / "meson.build"
    text = meson.read_text()
    if plate.name not in text:
        anchor = "    'mbd_c00000082.png',\n"
        meson.write_text(text.replace(anchor, anchor + f"    '{plate.name}',\n"))


def install():
    game = GameData()
    commands = game.load_commands()
    entry = commands[SKILL]
    if entry["name"] != NAME and (entry["name"] or entry["category"] or entry["actCode"]):
        raise ValueError(f"command {SKILL} is occupied")
    entry.update(name=NAME, category=9, power=115, description="対決と技の威力15%増 GP消費30%増")
    game.save_commands(commands)
    build_plate()


if __name__ == "__main__":
    install()
