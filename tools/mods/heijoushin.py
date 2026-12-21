#!/usr/bin/env python3
"""Install へいじょうしん without replacing any player's learned moves."""

import hissatsu_kit as kit

from gamedata import GameData

SKILL = 82
NAME = "へいじょうしん"
PLATES = kit.DATA / "pic2d/cmd/mbd_c"
DRIBBLE, BLOCK, SHOOT, CATCH = 5, 6, 7, 8
SCENARIOS = {
    DRIBBLE: (1, 2, 11, 25, 26),
    BLOCK: (3, 12, 27, 28),
    SHOOT: (4, 5, 6, 9, 32),
    CATCH: (7, 8, 10),
}
SHOT_FLAGS = {28: 2, 32: 4}


def build_plate():
    glyphs = []
    for source, left, right in ((478, 70, 78), (58, 21, 29), (106, 9, 16),
                                (61, 19, 25), (61, 27, 34), (77, 27, 34), (77, 36, 43)):
        pixels = kit.cut_glyph(PLATES / f"mbd_c{source:08d}.png", {9, 12}, left, right)
        glyphs.append({xy: 12 for xy in pixels})
    plate = PLATES / f"mbd_c{SKILL:08d}.png"
    kit.plate_png(plate, PLATES / "mbd_c00000077.png", glyphs, [2] * 6)
    meson = PLATES / "meson.build"
    text = meson.read_text()
    if plate.name not in text:
        anchor = "    'mbd_c00000081.png',\n"
        meson.write_text(text.replace(anchor, anchor + f"    '{plate.name}',\n"))


def install():
    game = GameData()
    commands = game.load_commands()
    entry = commands[SKILL]
    if entry["name"] != NAME and (entry["name"] or entry["category"] or entry["actCode"]):
        raise ValueError(f"command {SKILL} is occupied")
    entry.update(name=NAME, category=9, power=120,
                 description="技のＴＰ不足でガード２０％ＵＰ")
    rows = game.doc("unitcalc.json")["entries"]
    for category, indices in SCENARIOS.items():
        for index in indices:
            weights = rows[index]["weights"]
            tags = [category, SHOT_FLAGS.get(index, 0)]
            if weights[14:] not in ([0, 0], tags):
                raise ValueError(f"unitcalc row {index} already uses the scenario fields")
            weights[14:] = tags
    game.save_commands(commands)
    game.save_simple("unitcalc.json", rows)
    build_plate()


if __name__ == "__main__":
    install()
