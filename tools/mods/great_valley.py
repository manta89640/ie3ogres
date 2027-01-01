"""Install the saved Great Valley kit and squad, or sync mini-sprite palettes with --sprites."""
import copy
import shutil
import struct
import sys
import zlib
from pathlib import Path

from story_archive import ROOT
from gamedata import GameData, ieutil, table
from great_v import FORMATION, install as install_formation

DATA = ROOT / 'files/data_iz'
TEAM = 668
WEAR = 561
SPRITE_SET = 2
TOWN_SET = 4
JACKET = 609
SALEM, BARUTEMI = 686, 954
UNITS = (3754, 3784, 485, 2570, 504, 358, 3749, 3802, 3713, 460, 3844,
         3898, 3769, 3798, 3741, 3909, SALEM, BARUTEMI)
YOROI = UNITS[2]
MEIJI = UNITS[11]
EVENT_LEVEL = 100
GARRISON, TWIN_RAION, RAIOU_INFERNO = 473, 486, 487
LEARN = (
    (82, 1, 469, 14, 234, 27, 493, 43),
    (122, 1, 211, 10, 495, 25, 137, 41),
    (482, 1, 466, 13, 488, 30, GARRISON, EVENT_LEVEL),
    (68, 1, 128, 1, 479, 15, 355, 37),
    (59, 1, 499, 9, 484, 33, 115, 46),
    (105, 1, 485, 18, 266, 30, 212, 42),
    (76, 1, 481, 17, 139, 28, 244, 40),
    (468, 1, 477, 19, TWIN_RAION, EVENT_LEVEL, RAIOU_INFERNO, EVENT_LEVEL),
    (66, 1, 217, 1, 470, 17, 365, 40),
    (480, 1, 483, 8, 84, 36, 496, 50),
    (494, 1, 250, 20, 281, 35, 467, 46),
    (61, 1, 478, 1, 337, 26, 458, 52),
    (489, 1, 368, 28, 322, 37, 53, 52),
    (63, 1, 151, 17, 490, 33, 306, 52),
    (433, 1, 235, 20, 52, 31, 491, 52),
    (146, 1, 70, 31, 61, 40, 492, 52),
    (278, 1, 83, 1, 475, 30, 60, 51),
    (187, 1, 83, 1, 474, 30, 51, 47),
)
RAION_MANUAL = 877
MANUALS = {RAION_MANUAL: 468}
FULL_WIDTH_DIGITS = str.maketrans('0123456789', '０１２３４５６７８９')
RETIRED_MANUALS = {857: GARRISON, 858: TWIN_RAION, 859: RAIOU_INFERNO}
MANUAL_ICONS = {7: 0xa3d, 8: 0xa3e, 5: 0xa3f, 6: 0xa40, 9: 0xa41}
ROSTER_SLOTS = tuple(range(1, 17))
MID_HIGH, HIGH, TOP = 410, 435, 455
START_PERCENT = {MID_HIGH: 30, HIGH: 34, TOP: 38}
STATS = ('shoot', 'dribble', 'defense', 'pass', 'speed', 'guts', 'luck')
# Position, element, tier, GP, (TP at Lv1, TP at Lv99), Kick, Body, Guard, Control, Speed, Guts, Stamina at Lv99.
PROFILES = (
    ('GK', '火', HIGH, 133, (79, 121), 60, 53, 82, 56, 52, 76, 56),
    ('DF', '林', MID_HIGH, 124, (69, 105), 44, 60, 72, 58, 68, 58, 50),
    ('DF', '山', HIGH, 135, (76, 116), 65, 55, 81, 51, 50, 72, 61),
    ('DF', '風', MID_HIGH, 126, (68, 102), 43, 64, 70, 57, 71, 55, 50),
    ('MF', '風', HIGH, 131, (78, 119), 67, 75, 45, 68, 78, 51, 51),
    ('MF', '林', MID_HIGH, 128, (68, 104), 56, 70, 43, 64, 76, 52, 49),
    ('MF', '山', HIGH, 135, (79, 120), 62, 68, 67, 73, 56, 55, 54),
    ('MF', '風', HIGH, 133, (77, 117), 73, 72, 45, 70, 71, 56, 48),
    ('FW', '林', HIGH, 134, (76, 116), 77, 62, 60, 55, 65, 63, 53),
    ('FW', '火', HIGH, 130, (81, 123), 83, 60, 57, 60, 55, 68, 52),
    ('FW', '山', HIGH, 132, (80, 121), 81, 65, 43, 67, 61, 68, 50),
    ('DF', '林', TOP, 145, (89, 135), 70, 67, 80, 64, 56, 63, 55),
    ('FW', '風', TOP, 144, (85, 129), 82, 74, 57, 63, 78, 55, 46),
    ('FW', '山', HIGH, 140, (88, 134), 79, 62, 42, 69, 65, 67, 51),
    ('DF', '林', TOP, 148, (84, 127), 62, 53, 84, 53, 76, 74, 53),
    ('FW', '火', TOP, 141, (91, 138), 91, 66, 40, 65, 63, 75, 55),
    ('FW', '林', TOP, 150, (85, 128), 80, 68, 52, 70, 69, 60, 56),
    ('GK', '林', TOP, 148, (86, 131), 56, 55, 82, 62, 61, 78, 61),
)


def register_png(source, directory, name):
    target = directory / name
    shutil.copyfile(source, target)
    manifest = directory / 'meson.build'
    lines = manifest.read_text().splitlines(True)
    entry = f"    '{name}',\n"
    if entry not in lines:
        end = lines.index(')\n')
        index = next((i for i in range(1, end) if entry < lines[i]), end)
        lines.insert(index, entry)
        manifest.write_text(''.join(lines))


def colors(values):
    return b''.join(struct.pack('<H', sum((v >> 3) << (5 * i) for i, v in enumerate(rgb)))
                    for rgb in map(bytes.fromhex, values.split()))


def fit_chest(texture, keeper):
    data = bytearray(texture)

    def remap(start, stride, columns, rows):
        for y, src_y in enumerate(rows):
            for x, src_x in enumerate(columns):
                old = src_y * stride + src_x
                new = y * stride + x
                color = (texture[start+old//2] >> (4*(old%2))) & 15
                offset = start + new//2
                shift = 4*(new%2)
                data[offset] = (data[offset] & ~(15<<shift)) | (color<<shift)

    # The badge quad uses only the first ten texels across. Keep a clear strip above it.
    badge = (0,0,0,0,1,2,4,5,7,8,9,10,11,12,13,14) if keeper else (0,0,0,0,0,1,2,4,5,7,8,9,11,12,13,14)
    remap(424+8448, 16, range(10), badge)
    columns = (0,1,2,4,5,6,7,8) if keeper else (0,1,2,4,5,7,8,9,9)
    rows = (0,1,2,4,5,6,7,9,10,11,12,13) if keeper else (0,1,2,4,6,9,10,12,12,12,12,13)
    remap(424+9088, 64, columns, rows)
    if not keeper:
        remap(424+9088+7*32, 64, (0,), (4,))
    return bytes(data)


def away_texture(home, keeper):
    data = bytearray(home)
    assert len(data) == 11240 and data[392:397] == b'uni00'

    def palette(index, values, start=0):
        address = 11048 + index * 32 + start * 2
        packed = colors(values)
        data[address:address + len(packed)] = packed

    palette(0, '102931 184239 ' + '184239 ' * 13, 1)
    if keeper:
        palette(3, '252a41 303956 3c496a 4d5e7e 637997 8196ad e8b964 f2e8c8')
        palette(4, '252a41 303956 3c496a 465576 506281 617797 7087a5 8196ad 94abc0')
    else:
        palette(1, '082b29 0b312e 0e3734 103d38 10443b 104a40 115044 135647 '
                   '155c4c 17624f 196953 1c6e57 1f755c 237c60 278366 2a896a')
        palette(3, '898e80 9fa496 b4b9ac cacabc dfdccd f1eada 19755f dba657')
        palette(4, '80887c 90978b a1a799 b4b7aa c5c6b7 d4d3c4 e2ddcf eee6d5 f6eede '
                   '102029 183139 293941 314a52 104841 19755f deaa52')
    return data


def sprite_palette(code):
    from nitro import nsbtx

    data = (DATA / f'model/char/ptb/ptb{code:06}.nsbtx').read_bytes()
    kit = nsbtx.read_tex0(data, nsbtx.find_tex0(data))

    def palette(name):
        offset = kit['palData'] + kit['palettes'][name + '_pl']
        return struct.unpack_from('<16H', data, offset)

    shirt = palette('uni00')
    shorts = palette('pants00')
    socks = palette('socks00')
    if code in (6401, 6403):
        return (0x1cc4, 0x3927, socks[3], socks[7], shirt[0], shorts[2], shorts[10],
                shirt[4], shirt[8], shirt[12], shirt[0])
    if code % 100 in (1, 3):
        boots = (0x1cc4, 0x3927)
        return (*boots, socks[3], socks[5], shirt[0], shorts[9], shorts[14],
                shirt[10], shirt[15], shirt[4], shirt[0])

    gloves = palette('uni01')
    if code == 6404:
        return (socks[6], gloves[0], shirt[11], gloves[6], gloves[7], shorts[3],
                shorts[14], shirt[12], shirt[15], shirt[2], shirt[8])
    return (socks[6], gloves[0], shirt[7], gloves[6], gloves[7], shorts[3],
            shorts[14], shirt[1], shirt[4], shirt[10], shirt[15])


def sync_sprite_palettes(codes=range(5101, 5105)):
    path = DATA / 'spr/char'
    header = path / 'ppb.pkh'
    payload = path / 'ppb.pkb'
    records = {row[0]: row for row in struct.iter_unpack('<4I', header.read_bytes())}
    original = payload.read_bytes()
    data = bytearray(original)
    for code in codes:
        key = zlib.crc32(f'ppb{code:04}.plt'.encode())
        if key not in records:
            template = zlib.crc32(f'ppb{code % 100:04}.plt'.encode())
            offset = records[template][1]
            records[key] = (key, len(data), 32, 0)
            data.extend(original[offset:offset + 32])
        _, offset, size, _ = records[key]
        assert size == 32
        struct.pack_into('<11H', data, offset + 4, *sprite_palette(code))
    if data != original:
        payload.write_bytes(data)
    if len(data) != len(original):
        header.write_bytes(b''.join(struct.pack('<4I', *records[key]) for key in sorted(records)))


def install_kit(game, assets):
    ptb = DATA / 'model/char/ptb'
    manifest = ptb / 'pack.json'
    header = DATA / 'face2d/ppu.pkh'
    payload = DATA / 'face2d/ppu.pkb'
    index = bytearray(header.read_bytes())
    count, = struct.unpack_from('<H', index, 22)
    keys = struct.unpack_from(f'<{count}I', index, 48)
    palettes = dict(zip(keys, struct.iter_unpack('32s', payload.read_bytes()), strict=True))
    wear = game.doc('wearset.json')['entries']
    assert len(wear) == WEAR or (len(wear) >= WEAR + 4 and wear[WEAR]['teamNo'] == 51)
    new_wear = []
    for number, role in enumerate(('Field', 'Keeper'), 1):
        for path in sorted((assets / 'Portraits' / role).glob('*.png')):
            register_png(path, DATA / 'face2d/fab', f'fab51{number:02d}{path.name}')
        png = (assets / 'Portraits' / role / '0000.png').read_bytes()
        start = png.index(b'PLTE') + 4
        home = colors(png[start:start+48].hex(' ', 3))
        away = ('101e2c 1c3042 2b435a 40596f 252a41 587286 3c496a 506281 7087a5 94abc0 e8b964'
                if number == 2 else '394945 72847a 9fa496 cacabc e2ddcf 103830 104841 196153 238d6c deaa52 f6eede')
        texture = (assets / 'Textures' / role / f'Great-Valley-{role}.nsbtx').read_bytes()
        texture = fit_chest(texture, number == 2)
        for variant in (number, number + 2):
            key = 5100 + variant
            path = ptb / f'ptb{key:06}.nsbtx'
            path.write_bytes(texture if variant < 3 else away_texture(texture, number == 2))
            palettes[key] = (home if variant < 3 else home[:2] + colors(away) + home[24:],)
            contents = manifest.read_text()
            if path.name not in contents:
                before = '        {"code": 9901,'
                assert before in contents
                manifest.write_text(contents.replace(before, '        {"code": %d, "file": "%s"},\n' % (key,path.name) + before))
    for variant in range(1, 5):
        new_wear.append(dict(wear[variant], teamNo=51, palette=5100+variant, param6=5100+variant,
                             param4=1 if variant % 2 else 24, param5=TOWN_SET))
    sync_sprite_palettes()
    wear[WEAR:WEAR+4] = new_wear
    game.save_simple('wearset.json', wear)
    body = b''.join(palettes[key][0] for key in sorted(palettes))
    head = index[:48] + struct.pack(f'<{len(palettes)}I', *sorted(palettes))
    head.extend(bytes(-len(head) % 32))
    struct.pack_into('<H', head, 16, len(head))
    struct.pack_into('<H', head, 22, len(palettes))
    payload.write_bytes(body)
    header.write_bytes(head)
    register_png(assets / 'Emblems/po_e.png', DATA / 'pic2d/team/po_e', f'po_e{TEAM:08}.png')
    from shroud_kit import sync_valley_badges
    sync_valley_badges()


def squad(game):
    install_formation(game)
    players = game.load_players()
    by_id = {p['unitNo']: p for p in players}
    for n, (unit, moves, profile) in enumerate(zip(UNITS, LEARN, PROFILES, strict=True), 1):
        player = by_id[unit]
        position, element, tier, gp, tp, *stats = profile
        assert sum(stats) == tier
        player['defaultWearNo'] = JACKET
        player['position'] = ('GK', 'DF', 'MF', 'FW').index(position) + 1
        player['element'] = '風林火山'.index(element) + 1
        player['statTotalCap'] = tier if unit in (SALEM, BARUTEMI) else tier + 20
        player['tpLv1'], player['tpLv99'] = tp
        player['tpCurve'] = 1
        for key, value in zip(('gp', *STATS), (gp, *stats), strict=True):
            percent = 50 if key == 'gp' else START_PERCENT[tier]
            player[key+'Lv1'] = (value * percent + 50) // 100
            player[key+'Lv99'] = value
            player[key+'Curve'] = 1
        if unit == MEIJI:
            player['defenseLv1'], player['luckLv1'] = 27, 24
        if n == 14:
            player['shootLv1'] = 33
        if unit in (SALEM, BARUTEMI):
            player['nickname'] = 'サーレム' if unit == SALEM else 'バルテミ'
        for j in range(4):
            player[f'learn{j}Command'], player[f'learn{j}Level'] = moves[j*2:j*2+2]
            player[f'learn{j}Grade'] = 0
    game.save_players(players)
    teams = game.load_teams()
    base = copy.deepcopy(teams[1])
    base.update(code=TEAM, teamNo=TEAM, name='グレイトヴァリー', wearNo=WEAR,
                teamNameNoNext=0, captainUnitNo=YOROI, fmtNormal=FORMATION)
    for number, member in enumerate(base['members'], 1):
        member.update(unitNo=UNITS[number-1] if number<=18 else 0,
                      rosterSlot=ROSTER_SLOTS[number-1] if number<=16 else 0, uniformNo=number if number<=18 else 0,
                      levelOffset=0, aiCmdMode=0)
    by_team = {team['code']: team for team in teams}
    assert TEAM not in by_team or by_team[TEAM]['name'] == base['name']
    by_team[TEAM] = base
    game.save_teams(list(by_team.values()))


def items(game, manuals=None, kits=None):
    commands = game.load_commands()
    doc = game.doc('item.json')
    schema = table.parse_schema(doc['schema'])
    descriptions = game.doc('item.str.json')
    if manuals is None and kits is None:
        manuals = MANUALS
        kits = {968: ('グレイトヴァリー', WEAR)}
    manuals = manuals or {}
    kits = kits or {}
    if RAION_MANUAL in manuals:
        for item, command in RETIRED_MANUALS.items():
            raw = bytearray()
            table.encode_record(schema, doc['entries'][item], raw)
            record = ieutil.decrypt_dat(raw, 44)
            assert not any(record[:42]) or struct.unpack_from('<BH', record, 29) == (15, command)
            empty = bytes(42) + record[42:]
            doc['entries'][item] = table.decode_record(schema, ieutil.encrypt_dat(empty, 44), 0)
            descriptions['entries'][item]['text'] = ''
    for item in (*manuals, *kits):
        cmd = manuals.get(item)
        raw = bytearray()
        table.encode_record(schema, doc['entries'][item], raw)
        record = bytearray(ieutil.decrypt_dat(raw, 44))
        name = commands[cmd]['name'] if cmd else kits[item][0] + 'ウェア'
        assert not record[29] or record.startswith(name.encode('cp932'))
        record[:29] = name.encode('cp932').ljust(29, b'\0')
        record[29:42] = bytes(13)
        if cmd:
            info = commands[cmd]
            skill = info['category'] == 9
            struct.pack_into('<BHHH', record, 29, 15, cmd, 0 if skill else 10000, MANUAL_ICONS[info['category']])
            if skill:
                desc = info['description']
            elif cmd == 449:
                desc = f"ＴＰ{info['tpCost']}\nシャドウかビヨンド必須".translate(FULL_WIDTH_DIGITS)
            elif cmd in (496, 510):
                desc = f"風　ＴＰ{info['tpCost']}\n火・林・山各１人".translate(FULL_WIDTH_DIGITS)
            else:
                element = '　風林火山'[info['element']]
                desc = f"{element}　ＴＰ{info['tpCost']}　{info['partnerCount'] + 1}人の秘伝書".translate(FULL_WIDTH_DIGITS)
        else:
            record[29] = 21
            struct.pack_into('<H',record,34,0x835)
            struct.pack_into('<H',record,38,kits[item][1])
            desc = kits[item][0] + 'のウェア。'
        slot = descriptions['entries'][item]
        assert slot['slot'] == int.from_bytes(record[42:], 'little') and len(desc.encode('cp932')) < 32
        slot['text'] = desc
        doc['entries'][item] = table.decode_record(schema, ieutil.encrypt_dat(bytes(record),44),0)
    game.write('item.json',doc)
    game.write('item.str.json',descriptions)


if __name__ == '__main__':
    if sys.argv[1:] == ['--sprites']:
        sync_sprite_palettes()
        sys.exit(0)
    game = GameData()
    import gv_jacket
    install_kit(game, Path(sys.argv[1]))
    gv_jacket.install()
    squad(game)
    items(game)
