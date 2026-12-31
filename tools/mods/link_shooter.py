"""Install リンクシューター and update Trick's natural skill slot."""
import hissatsu_kit as kit
from gamedata import GameData

SKILL = 84
NAME = 'リンクシューター'
PLATES = kit.DATA / 'pic2d/cmd/mbd_c'


def build_plate():
    def glyph(source, start, end):
        pixels = kit.cut_glyph(PLATES / f'mbd_c{source:08d}.png', {9, 12}, start, end)
        return {xy: 12 for xy in pixels}

    letters = [glyph(56, 9, 17), glyph(123, 54, 63), glyph(65, 9, 17),
               glyph(53, 9, 17), glyph(53, 17, 23), glyph(53, 24, 31),
               glyph(123, 37, 45), glyph(53, 24, 31)]
    plate = PLATES / f'mbd_c{SKILL:08d}.png'
    kit.plate_png(plate, PLATES / 'mbd_c00000077.png', letters, [1] * 7)
    manifest = PLATES / 'meson.build'
    text = manifest.read_text()
    if plate.name not in text:
        anchor = "    'mbd_c00000083.png',\n"
        assert anchor in text
        manifest.write_text(text.replace(anchor, anchor + f"    '{plate.name}',\n"))


def install():
    game = GameData()
    commands = game.load_commands()
    entry = commands[SKILL]
    if entry['name'] != NAME and (entry['name'] or entry['category'] or entry['actCode']):
        raise ValueError(f'command {SKILL} is occupied')
    entry.update(name=NAME, category=9, power=120, description='チェイン加算・連携シュート+20%')
    game.save_commands(commands)
    players = game.load_players()
    for player in players:
        if player['unitNo'] in (460, 3958):
            assert player['learn2Command'] in (62, SKILL) and player['learn2Level'] == 36
            player['learn2Command'] = SKILL
    game.save_players(players)
    build_plate()


if __name__ == '__main__':
    install()
